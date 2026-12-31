<script setup lang="ts">
// Heatmap of the thesis, turned on its side: which features occur in which of the 22 reactions.
// Numbers: plot_data.json, written by anim/plot_data.py. The slide title sits in the empty top left corner.
import data from '../plot_data.json'
const { cols: features, rows: reactions } = data.features
const L = 296, TOP = 166, P = 26, S = 23, GAP = 9 // left and top edge, pitch, square, gap between groups
const groups = [{ n: 'Mechanism', a: 0, b: 7 }, { n: 'Structure', a: 7, b: 14 }, { n: 'Abstraction', a: 14, b: 18 }]
const x = (i: number) => L + i * P
const y = (j: number) => TOP + j * P + GAP * groups.filter(g => g.a > 0 && j >= g.a).length
const max = features.map((_, j) => Math.max(...reactions.map(r => r.v[j])))
const total = features.map((_, j) => reactions.filter(r => r.v[j]).length)
const ramp = [[238, 212, 205], [163, 76, 63], [84, 30, 24]] // one hue, light to dark, through --rust
const fill = (v: number, j: number) => {
  if (!v) return '#F4F1EE'
  const s = v / max[j], k = s < .5 ? 0 : 1, t = s * 2 - k
  return `rgb(${ramp[k].map((a, i) => Math.round(a + (ramp[k + 1][i] - a) * t)).join()})`
}
const T = x(reactions.length) + 30 // column of totals
</script>

<template>
  <svg class="fm" viewBox="0 0 1152 660">
    <text v-for="(r, i) in reactions" :key="r.name" :transform="`translate(${x(i) + 17},${TOP - 8}) rotate(-56)`">{{ r.name }}</text>
    <text class="b" :transform="`translate(${T + 6},${TOP - 8}) rotate(-56)`">Reactions with it</text>
    <g v-for="(f, j) in features" :key="f">
      <text :x="L - 12" :y="y(j) + 19" text-anchor="end">{{ f }}</text>
      <rect v-for="(r, i) in reactions" :key="i" :x="x(i)" :y="y(j)" :width="S" :height="S" rx="4" :fill="fill(r.v[j], j)"><title>{{ r.name }}, {{ f }}: {{ r.v[j] }}</title></rect>
      <text class="b" :x="T" :y="y(j) + 19" text-anchor="middle">{{ total[j] }}</text>
    </g>
    <g v-for="g in groups" :key="g.n">
      <line :x1="T + 34" :x2="T + 34" :y1="y(g.a) + 1" :y2="y(g.b - 1) + S - 1" stroke="#C9D1D5" stroke-width="3" stroke-linecap="round" />
      <text class="g" :x="T + 48" :y="(y(g.a) + y(g.b - 1) + S) / 2 + 8">{{ g.n }}</text>
    </g>
  </svg>
</template>

<style scoped>
.fm { position: absolute; left: 64px; top: 22px; width: 1152px; }
text { font-family: 'CMU', sans-serif; font-size: 22px; fill: var(--text); }
.b { font-weight: 700; }
.g { font-size: 24px; fill: var(--slate); }
</style>
