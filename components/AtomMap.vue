<script setup lang="ts">
// Which atom is which? The three ways of the thesis (methods chapter, scoring), first one that works wins.
import { useSlideContext } from '@slidev/client'
const { $clicks } = useSlideContext()
type Atom = [string, number, number, number, string?] // element, x, y, colour = partner, "-" = charged, "lost" = charge misread
type Bond = [number, number, number, boolean?] // atoms, order, wrong
const pal = ['#8F6110', '#7562A8', '#4F8F5F', '#A34C3F']
const cols: { t: string, k: string, d: string, c: string, key: [Atom[], Bond[]], ans: [Atom[], Bond[]] }[] = [
  { t: '1. Exact match', k: 'graph isomorphism', c: 'teal', d: 'Only the drawing differs',
    key: [[['C', 50, 75, 0], ['C', 120, 35, 1], ['C', 190, 75, 2], ['O', 260, 35, 3]], [[0, 1, 1], [1, 2, 1], [2, 3, 1]]],
    ans: [[['C', 210, 100, 0], ['C', 210, 25, 1], ['C', 135, 25, 2], ['O', 80, 75, 3]], [[0, 1, 1], [1, 2, 1], [2, 3, 1]]] },
  { t: '2. Same skeleton', k: 'isomorphism of the skeleton', c: 'gold', d: 'Negative charge was lost',
    key: [[['C', 85, 95, 0], ['C', 155, 65, 1], ['O', 225, 95, 2, '-'], ['O', 155, 0, 3]], [[0, 1, 1], [1, 2, 1], [1, 3, 2]]],
    ans: [[['C', 85, 95, 0], ['C', 155, 65, 1], ['O', 225, 95, 2, 'lost'], ['O', 155, 0, 3]], [[0, 1, 1], [1, 2, 1], [1, 3, 2]]] },
  { t: '3. Cheapest edits', k: 'graph edit distance', c: 'rust', d: 'OH on the wrong carbon',
    key: [[['C', 50, 75, 0], ['C', 120, 35, 1], ['C', 190, 75, 2], ['O', 260, 35, 3]], [[0, 1, 1], [1, 2, 1], [2, 3, 1]]],
    ans: [[['C', 85, 95, 0], ['C', 155, 65, 1], ['C', 225, 95, 2], ['O', 155, 0, 3]], [[0, 1, 1], [1, 2, 1], [1, 3, 1, true]]] },
]
</script>

<template>
  <div class="am">
    <div v-for="(c, i) in cols" :key="c.t" class="box" :style="{ opacity: $clicks >= i ? 1 : 0 }">
      <b :class="c.c">{{ c.t }}</b>
      <p class="k">{{ c.k }}</p>
      <template v-for="(m, s) in [c.key, c.ans]" :key="s">
        <p class="who">{{ s ? 'model’s answer' : 'answer key' }}</p>
        <svg viewBox="0 -24 310 146">
          <template v-for="(b, j) in m[1]" :key="j">
            <line v-for="o in (b[2] === 2 ? [-5, 5] : [0])" :key="o" :x1="m[0][b[0]][1] + o" :y1="m[0][b[0]][2]" :x2="m[0][b[1]][1] + o" :y2="m[0][b[1]][2]"
                  :style="{ stroke: b[3] ? '#A34C3F' : '#465A64', strokeWidth: b[3] ? '7px' : '4px', strokeDasharray: b[3] ? '3 8' : 'none', strokeLinecap: 'round' }" />
          </template>
          <g v-for="(a, j) in m[0]" :key="'a' + j">
            <circle :cx="a[1]" :cy="a[2]" r="21" style="fill:#fff" />
            <circle :cx="a[1]" :cy="a[2]" r="21" :style="{ fill: pal[a[3]], fillOpacity: .38, stroke: pal[a[3]], strokeWidth: '3px' }" />
            <text :x="a[1]" :y="a[2] + 8">{{ a[0] }}</text>
            <line v-if="a[4] === '-'" :x1="a[1] + 24" :x2="a[1] + 38" :y1="a[2] - 20" :y2="a[2] - 20" style="stroke:#26292E; stroke-width:3.5px" />
            <circle v-if="a[4] === 'lost'" :cx="a[1] + 31" :cy="a[2] - 20" r="11" style="fill:none; stroke:#A34C3F; stroke-width:4px; stroke-dasharray:1 6; stroke-linecap:round" />
          </g>
        </svg>
      </template>
      <p class="d">{{ c.d }}</p>
    </div>
  </div>
</template>

<style scoped>
.am { display: grid; grid-template-columns: repeat(3, 1fr); gap: 22px; }
.box { height: 505px; padding: 18px 22px; transition: opacity .35s; }
.box b { font-size: 28px; }
.k { font-size: 25px; color: var(--slate); margin: 0 0 6px; }
.who { font-size: 23px; color: var(--slate); margin: 2px 0 -6px; }
svg { width: 292px; display: block; margin: 0 auto; }
text { font-family: 'CMU', sans-serif; font-size: 24px; text-anchor: middle; fill: var(--text); }
.d { font-size: 26px; line-height: 1.3; margin: 8px 0 0; }
</style>
