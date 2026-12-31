<script setup lang="ts">
// Heatmap of the thesis: how often each feature occurs in each of the 22 reactions.
// Numbers: plot_data.json, written by anim/plot_data.py. The slide title sits in the empty top left corner.
import data from '../plot_data.json'
const { cols, rows } = data.features
const L = 262, TOP = 150, CW = 44, RH = 21, GAP = 10
const groups = [7, 14] // Mechanism | Structure | Abstraction, as in the thesis
const x = (j: number) => L + j * CW + GAP * groups.filter(g => j >= g).length
const max = cols.map((_, j) => Math.max(...rows.map(r => r.v[j])))
const total = cols.map((_, j) => rows.filter(r => r.v[j]).length)
const ramp = [[240, 220, 214], [163, 76, 63], [38, 41, 46]] // one hue, light to dark: --rust to --text
const share = (v: number, j: number) => v / max[j]
const fill = (s: number) => {
  const k = s < .5 ? 0 : 1, t = s * 2 - k
  return `rgb(${ramp[k].map((a, i) => Math.round(a + (ramp[k + 1][i] - a) * t)).join()})`
}
</script>

<template>
  <svg class="fm" viewBox="0 0 1152 640">
    <text v-for="(c, j) in cols" :key="c" :transform="`translate(${x(j) + CW / 2 + 4},${TOP - 8}) rotate(-52)`">{{ c }}</text>
    <g v-for="(r, i) in rows" :key="r.name">
      <text :x="L - 10" :y="TOP + i * RH + 17" text-anchor="end">{{ r.name }}</text>
      <template v-for="(v, j) in r.v" :key="j">
        <rect :x="x(j)" :y="TOP + i * RH" :width="CW - 2" :height="RH - 2" :fill="v ? fill(share(v, j)) : '#F7F5F3'"><title>{{ r.name }}, {{ cols[j] }}: {{ v }}</title></rect>
      </template>
    </g>
    <text class="tot" :x="L - 10" :y="TOP + rows.length * RH + 20" text-anchor="end">Reactions with it</text>
    <text v-for="(t, j) in total" :key="j" class="tot" :x="x(j) + CW / 2 - 1" :y="TOP + rows.length * RH + 20" text-anchor="middle">{{ t }}</text>
  </svg>
</template>

<style scoped>
.fm { position: absolute; left: 64px; top: 32px; width: 1152px; }
text { font-family: 'CMU', sans-serif; font-size: 22px; fill: var(--text); }
.tot { font-weight: 700; }
</style>
