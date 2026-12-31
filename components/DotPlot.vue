<script setup lang="ts">
// Dot plots of the backup slides. Numbers: plot_data.json, written by anim/plot_data.py
import data from '../plot_data.json'
type Mark = { name: string, c: string, shape?: 'ring' | 'diamond' | 'small' }
const props = defineProps<{ kind: 'components' | 'svg' | 'errors' | 'molLadder' | 'arrowLadder' | 'models' | 'canon' | 'features' }>()
const PROP = ['Claude Opus 5.5', 'GPT-6 Astra']
const variants = (d: Record<'Claude' | 'Gpt', { name: string, v: number[] }[]>) => {
  const im: Mark = { name: 'image prompting, 6 variants', c: '#2D7D8B', shape: 'small' }, svg: Mark = { name: 'SVG drawn by GPT-6 Astra', c: '#A34C3F', shape: 'diamond' }
  return { panels: [{ title: PROP[0], rows: d.Claude }, { title: PROP[1], rows: d.Gpt }], marks: [im, im, im, im, im, im, svg], legend: [im, svg], min: 0.5, max: 1, step: 0.1, axis: 'F1' }
}
const spec: Record<string, { panels: { title?: string, rows: { name: string, v: number[] }[] }[], marks: Mark[], legend: Mark[], max: number, min: number, step: number, axis: string }> = {
  components: (() => {
    const marks: Mark[] = [{ name: PROP[0], c: '#A34C3F' }, { name: PROP[1], c: '#2D7D8B' }, { name: 'Qwen 3.8 27B', c: '#CF9186', shape: 'ring' }, { name: 'Gemma 4 31B', c: '#26292E', shape: 'ring' }]
    return { panels: [{ rows: data.components }], marks, legend: marks, min: 0, max: 1, step: 0.2, axis: 'F1' }
  })(),
  svg: variants(data.svg),
  molLadder: variants(data.molLadder),
  arrowLadder: variants(data.arrowLadder),
  models: (() => {
    const marks: Mark[] = [{ name: PROP[0], c: '#A34C3F' }, { name: PROP[1], c: '#2D7D8B' }]
    return { panels: [{ rows: data.models }], marks, legend: marks, min: 0.5, max: 1, step: 0.1, axis: 'F1' }
  })(),
  canon: (() => {
    const marks: Mark[] = [{ name: 'strict', c: '#465A64', shape: 'ring' }, { name: 'canonical', c: '#2D7D8B' }]
    return { panels: [{ rows: data.canon }], marks, legend: marks, min: 0.4, max: 1, step: 0.1, axis: 'F1' }
  })(),
  features: { panels: [{ rows: data.features }], marks: [{ name: '', c: '#2D7D8B' }], legend: [], min: 0, max: 22, step: 2, axis: 'reactions' },
  errors: (() => {
    const marks: Mark[] = [{ name: 'missed (in the key, not in the answer)', c: '#8F6110' }, { name: 'invented (in the answer, not in the key)', c: '#A34C3F', shape: 'ring' }]
    return { panels: [{ title: PROP[0], rows: data.errors.Claude }, { title: PROP[1], rows: data.errors.Gpt }], marks, legend: marks, min: 0, max: 0.4, step: 0.1, axis: 'share of all items' }
  })(),
}
const s = spec[props.kind], n = s.panels.length, L = 262, GAP = 76, W = (1130 - L - GAP * (n - 1)) / n
const x = (p: number, v: number) => L + p * (W + GAP) + (v - s.min) / (s.max - s.min) * W
const rows = s.panels[0].rows.length, PITCH = Math.min(62, 390 / rows)
const y = (r: number) => 64 + r * PITCH, B = y(rows - 1) + 30 // bottom of the grid
const ticks = Array.from({ length: Math.round((s.max - s.min) / s.step) + 1 }, (_, i) => s.min + i * s.step)
const fmt = (t: number) => props.kind === 'features' ? String(t) : props.kind === 'errors' ? `${Math.round(t * 100)}%` : t.toFixed(1)
</script>

<template>
  <div v-if="s.legend.length" class="lg"><span v-for="m in s.legend" :key="m.name"><svg width="24" height="24" viewBox="-12 -12 24 24">
    <path v-if="m.shape === 'diamond'" d="M0-11 11 0 0 11-11 0z" :fill="m.c" />
    <circle v-else :r="m.shape === 'small' ? 6 : 8" :fill="m.shape === 'ring' ? '#fff' : m.c" :stroke="m.c" :stroke-width="m.shape === 'small' ? 0 : 3" :opacity="m.shape === 'small' ? .6 : 1" /></svg>{{ m.name }}</span></div>
  <svg class="dp" :viewBox="`0 0 1152 ${B + 62}`">
    <g v-for="(p, i) in s.panels" :key="i">
      <text v-if="p.title" :x="x(i, s.min)" y="22" class="ti">{{ p.title }}</text>
      <g v-for="t in ticks" :key="t"><line :x1="x(i, t)" :x2="x(i, t)" y1="40" :y2="B" stroke="#E6EAEC" /><text :x="x(i, t)" :y="B + 25" class="tk">{{ fmt(t) }}</text></g>
      <text :x="x(i, (s.min + s.max) / 2)" :y="B + 54" class="tk">{{ s.axis }}</text>
      <g v-for="(r, j) in p.rows" :key="r.name">
        <text v-if="!i" :x="L - 22" :y="y(j) + 9" class="nm">{{ r.name }}</text>
        <line :x1="x(i, Math.min(...r.v))" :x2="x(i, Math.max(...r.v))" :y1="y(j)" :y2="y(j)" stroke="#8FA0A8" stroke-width="2" />
        <g v-for="(v, k) in r.v" :key="k" :transform="`translate(${x(i, v)} ${y(j)})`">
          <path v-if="s.marks[k].shape === 'diamond'" d="M0-12 12 0 0 12-12 0z" :fill="s.marks[k].c" stroke="#fff" stroke-width="1.5" />
          <circle v-else-if="s.marks[k].shape === 'small'" r="6.5" :fill="s.marks[k].c" opacity=".6" />
          <circle v-else r="8.5" :fill="s.marks[k].shape === 'ring' ? '#fff' : s.marks[k].c" :stroke="s.marks[k].c" stroke-width="3" />
        </g>
      </g>
    </g>
  </svg>
</template>

<style scoped>
.lg { display: flex; gap: 38px; font-size: 25px; margin: 4px 0 14px; }
.lg span { display: flex; align-items: center; gap: 8px; }
.dp { width: 100%; }
text { font-family: 'CMU', sans-serif; fill: var(--text); }
.nm { font-size: 26px; text-anchor: end; } .tk { font-size: 22px; text-anchor: middle; fill: var(--slate); } .ti { font-size: 26px; font-weight: 700; }
</style>
