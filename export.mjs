// One PDF page per click, from the built deck.
// npm run build, npm run serve, then: npm run export
// (slidev's own export fails here: Chrome cannot print this many videos at once)
import { chromium } from 'playwright-chromium'
import fs from 'node:fs'
const base = 'http://localhost:3132', W = 1280, H = 720
const b = await chromium.launch({ channel: 'chrome' })
const total = +(process.argv[2] ?? 45), pages = {}
const queue = Array.from({ length: total }, (_, i) => i + 1)
await Promise.all([1, 2, 3, 4].map(async () => {
  const p = await (await b.newContext({ viewport: { width: W, height: H }, deviceScaleFactor: 1.5 })).newPage()
  for (let n; (n = queue.shift());) {
    pages[n] = []
    for (let c = 0, max = 0; c <= max; c++) {
      await p.goto(`${base}/${n}?clicks=${c}`)
      const s = p.locator(`.slidev-page-active[data-slidev-no="${n}"]`)
      await s.locator('.slidev-layout').waitFor()
      await p.waitForFunction(() => { const v = document.querySelector('.slidev-page-active video'); return !v || (v.src && v.readyState > 1) }) // the clip loads late on a busy machine
      await p.waitForTimeout(700)
      max = +(await s.getAttribute('data-slidev-clicks-total'))
      const cue = await s.evaluate(e => e.querySelector('video')?.src.match(/(\w+)\.mp4/)?.[1])
      if (cue) { // put the video exactly on its cue
        const t = JSON.parse(fs.readFileSync(`cues/${cue}.json`))
        await s.locator('video').evaluate((v, t) => new Promise(r => { v.pause(); v.onseeked = () => setTimeout(r, 80); v.currentTime = t + 0.01 }), t[Math.min(c, t.length - 1)])
      }
      pages[n].push((await p.screenshot({ type: 'jpeg', quality: 90 })).toString('base64'))
    }
  }
}))
const imgs = Object.keys(pages).sort((a, b) => a - b).flatMap(n => pages[n])
const p = await b.newPage()
await p.setContent(`<style>@page{size:${W}px ${H}px;margin:0}body{margin:0}img{display:block;width:${W}px;height:${H}px;break-after:page}img:last-child{break-after:auto}</style>` + imgs.map(i => `<img src="data:image/jpeg;base64,${i}">`).join(''))
await p.pdf({ path: 'defense.pdf', width: `${W}px`, height: `${H}px`, printBackground: true })
console.log(`defense.pdf: ${imgs.length} pages`)
await b.close()
