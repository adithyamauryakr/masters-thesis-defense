// Checks the built deck:  npm run build, npm run serve, then: node check.mjs
// Screenshots each slide at its last click into shots/, reports overflow and
// errors, and plays every animation to confirm it stops at its cues.
import { chromium } from 'playwright-chromium'
import fs from 'node:fs'
const base = `http://localhost:${process.argv[2] ?? 3132}`, out = 'shots'
fs.mkdirSync(out, { recursive: true })
const b = await chromium.launch({ channel: 'chrome' })
const errs = new Set(), reels = [], A = '.slidev-page-active'
const open = async () => {
  const p = await (await b.newContext({ viewport: { width: 1280, height: 720 } })).newPage() // own context: Slidev syncs tabs
  p.setDefaultTimeout(15000)
  p.setDefaultNavigationTimeout(60000) // a laptop on battery can serve pages slowly
  p.on('pageerror', e => errs.add(e.message))
  p.on('console', m => m.type() === 'error' && errs.add(m.text()))
  p.on('console', m => m.text().includes('stalled') && console.log('  recovered:', m.text()))
  p.on('response', r => r.status() >= 400 && errs.add(`${r.status()} ${r.url()}`))
  return p
}
const go = async (p, n, c) => {
  await p.goto(`${base}/${n}?clicks=${c}`)
  await p.waitForSelector(`${A}[data-slidev-no="${n}"] .slidev-layout`)
}
const total = process.argv[3] ?? 46
const queue = Array.from({ length: +total }, (_, i) => i + 1)
const shoot = async () => {
  const p = await open()
  for (let n; (n = queue.shift());) {
    await go(p, n, 99); await p.waitForTimeout(1200)
    const r = await p.evaluate(A => {
      const s = document.querySelector(A)
      return {
        clicks: +s.dataset.slidevClicksTotal, src: s.querySelector('video')?.src,
        over: [...s.querySelectorAll('*')].filter(e => { const r = e.getBoundingClientRect(); return r.width && r.height && !e.closest('svg') && (r.right > 1281 || r.bottom > 721 || r.left < -1 || r.top < -1) }).map(e => `${e.tagName}.${e.className}`.slice(0, 50)).slice(0, 3),
      }
    }, A)
    await p.screenshot({ path: `${out}/${String(n).padStart(2, '0')}.png` })
    if (r.src) reels.push({ n, clicks: r.clicks, name: r.src.match(/(\w+)\.mp4/)[1] })
    if (r.over.length) console.log(`slide ${n}: overflow`, r.over)
  }
}
await Promise.all([1, 2, 3, 4].map(shoot))
reels.sort((a, b) => b.clicks - a.clicks)
const play = async ({ n, clicks, name }) => {
  const cues = JSON.parse(fs.readFileSync(`cues/${name}.json`)), p = await open(), got = []
  await go(p, n, 0)
  if (process.env.SLOW) await (await p.context().newCDPSession(p)).send('Emulation.setCPUThrottlingRate', { rate: +process.env.SLOW }) // slow laptop
  for (let c = 0; c < cues.length; c++) {
    if (c) await p.keyboard.press('ArrowRight')
    await p.waitForTimeout(500)
    await p.waitForFunction(A => { const v = document.querySelector(`${A} video`); return v.src && v.readyState > 1 && v.paused && !v.seeking }, A, { polling: 100 }).catch(async () => {
      console.log(`slide ${n} ${name} click ${c}: STUCK`, await p.evaluate(A => { const v = document.querySelector(`${A} video`); return [v.currentTime, v.paused, v.seeking, v.readyState, document.visibilityState] }, A))
    })
    await p.waitForTimeout(150)
    got.push(await p.evaluate(A => document.querySelector(`${A} video`).currentTime, A))
  }
  const ok = got.every((t, i) => Math.abs(t - cues[i]) < 0.28) && clicks >= cues.length - 1
  console.log(`slide ${n} ${name}: clicks ${clicks}, ${ok ? 'stops at every cue' : `BAD ${got} vs ${cues}`}`)
  await p.context().close()
}
// JOBS=1 on a slow laptop or on battery. Three at a time: nine clips at once starve the video decoder, which never happens in a talk
await Promise.all(Array.from({ length: +(process.env.JOBS ?? 3) }, async () => { for (let r; (r = reels.shift());) await play(r) }))
console.log(`${total} slides checked:`, errs.size ? [...errs] : 'no errors')
await b.close()
