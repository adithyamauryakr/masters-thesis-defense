// Step 1 of `npm run pptx`: photographs every click of the built deck into .pptx-build/
import { chromium } from 'playwright-chromium'
import fs from 'node:fs'
const base = 'http://localhost:3132', out = '.pptx-build', FPS = 40
fs.rmSync(out, { recursive: true, force: true }); fs.mkdirSync(out)
const b = await chromium.launch({ channel: 'chrome' })
const total = +(process.argv[2] ?? 45), states = {}
const queue = Array.from({ length: total }, (_, i) => i + 1)
const open = async scale => (await b.newContext({ viewport: { width: 1280, height: 720 }, deviceScaleFactor: scale })).newPage()
const go = async (p, n, c) => {
  await p.goto(`${base}/${n}?clicks=${c}`)
  await p.waitForSelector(`.slidev-page-active[data-slidev-no="${n}"] .slidev-layout`)
  await p.waitForFunction(() => { const v = document.querySelector('.slidev-page-active video'); return !v || (v.src && v.readyState > 1) }) // the clip loads late on a busy machine
  await p.waitForTimeout(700)
}
await Promise.all([1, 2, 3, 4].map(async () => {
  const p = await open(1.5)
  for (let n; (n = queue.shift());) {
    states[n] = []
    for (let c = 0, max = 0; c <= max; c++) {
      await go(p, n, c)
      const s = p.locator(`.slidev-page-active[data-slidev-no="${n}"]`)
      max = +(await s.getAttribute('data-slidev-clicks-total'))
      const info = await s.evaluate(e => ({
        clip: e.querySelector('video')?.src.match(/(\w+)\.mp4/)?.[1] ?? null,
        bars: !!e.querySelector('.bars, .ladder'),
        title: e.querySelector('h1')?.innerText.trim() ?? '',
      }))
      if (!info.clip && await s.locator('video').count()) throw new Error(`slide ${n} click ${c}: clip not loaded`)
      const file = `${out}/${n}-${c}.png`
      if (info.clip) { // the slide without its video, to lay over the clip
        await p.addStyleTag({ content: 'video{visibility:hidden!important}' })
        await p.screenshot({ path: `${out}/${n}-${c}-overlay.png` })
      }
      else await p.screenshot({ path: file })
      let frames = 0
      if (info.bars && c > 0) { // growing bars: replay the click, stepping time by hand
        await go(p, n, c - 1)
        const ms = await p.evaluate(async () => {
          window.dispatchEvent(new KeyboardEvent('keydown', { key: 'ArrowRight', code: 'ArrowRight', bubbles: true }))
          window.dispatchEvent(new KeyboardEvent('keyup', { key: 'ArrowRight', code: 'ArrowRight', bubbles: true }))
          for (let i = 0; i < 60 && !document.getAnimations().length; i++) await new Promise(requestAnimationFrame)
          window.__a = document.getAnimations(); window.__a.forEach(a => { a.pause(); a.currentTime = 0 })
          return Math.max(0, ...window.__a.map(a => a.effect.getComputedTiming().endTime))
        })
        if (!ms) throw new Error(`slide ${n} click ${c}: no bar animation found`)
        for (let t = 0; t <= ms + 1000 / FPS; t += 1000 / FPS) {
          await p.evaluate(t => window.__a.forEach(a => { a.currentTime = Math.min(t, a.effect.getComputedTiming().endTime - 0.01) }), t)
          await p.screenshot({ path: `${out}/${n}-${c}-f${String(frames++).padStart(3, '0')}.png` })
        }
      }
      states[n].push({ ...info, frames })
    }
  }
}))
fs.writeFileSync(`${out}/states.json`, JSON.stringify({ fps: FPS, states }))
console.log(Object.values(states).flat().length, 'pages captured')
await b.close()
