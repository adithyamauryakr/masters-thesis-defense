<script setup lang="ts">
// The evaluation in five pictures, one per click. Technical names are on the slides that follow.
import { useSlideContext } from '@slidev/client'
const { $clicks } = useSlideContext()
const ink = '#26292E', slate = '#465A64', teal = '#2D7D8B', gold = '#8F6110', rust = '#A34C3F', rose = '#B4566A', red = '#C8402F'
const steps = [
  { t: '1. Prepare', q: 'one way\nof writing', c: 'slate' },
  { t: '2. Pair species', q: 'which molecule\nis which?', c: 'gold' },
  { t: '3. Canonical rules', q: 'same molecule,\nother drawing', c: 'rose' },
  { t: '4. Align atoms', q: 'which atom\nis which?', c: 'teal' },
  { t: '5. Score', q: 'how much\nis right?', c: 'rust' },
]
// molecules as on slide 17: atoms x, y, colour, and bonds
type Mol = { a: [number, number, string][], b: [number, number, boolean?][], minus?: boolean }
const acid: Mol = { a: [[0, 2, ink], [-22, 14, teal], [0, -23, red], [22, 14, red]], b: [[0, 1], [0, 2, true], [0, 3]] }
const small: Mol = { a: [[-12, 0, gold], [12, 0, red]], b: [[0, 1]] }
const pairs: { l: Mol, r: Mol, q: string, y: number }[] = [
  { l: acid, r: acid, q: 'Same structure?', y: 36 },
  { l: acid, r: small, q: 'Size clearly different?', y: 144 },
  { l: { ...acid, minus: true }, r: acid, q: 'Unclear?', y: 252 },
]
const pal = [gold, '#7562A8', '#4F8F5F', rust], el = ['C', 'C', 'C', 'O'], ax = [22, 72, 122, 172]
const hex = (r: number) => `M0-${r} ${r * .866}-${r / 2}V${r / 2}L0 ${r}-${r * .866} ${r / 2}V-${r / 2}Z`
</script>

<template>
  <div class="es">
    <div v-for="(s, i) in steps" :key="s.t" class="box" :style="{ opacity: $clicks >= i ? 1 : 0 }">
      <b :class="s.c">{{ s.t }}</b>
      <p>{{ s.q }}</p>

      <svg v-if="i === 0" viewBox="0 0 160 320">
        <text x="86" y="62" class="big">OAc</text><path d="M22 51H46" :stroke="ink" class="ln" />
        <path d="M80 86V136M71 126 80 138 89 126" :stroke="slate" class="ln" />
        <g :stroke="ink" class="ln"><path d="M36 238 74 216M74 216 118 242M70 212V180M78 212V180M22 264V290" /></g>
        <text x="22" y="256" class="big">O</text><text x="74" y="172" class="big">O</text>
      </svg>

      <svg v-else-if="i === 1" viewBox="0 0 258 320">
        <g v-for="(p, k) in pairs" :key="k">
          <g v-for="(m, side) in [p.l, p.r]" :key="side" :transform="`translate(${side ? 142 : 42},${p.y})`">
            <circle r="35" fill="#fff" :stroke="slate" stroke-width="2.5" />
            <template v-for="(b, j) in m.b" :key="j">
              <line v-for="o in (b[2] ? [-3, 3] : [0])" :key="o" :x1="m.a[b[0]][0] + o" :y1="m.a[b[0]][1]" :x2="m.a[b[1]][0] + o" :y2="m.a[b[1]][1]" :stroke="ink" stroke-width="2.5" />
            </template>
            <circle v-for="(a, j) in m.a" :key="'a' + j" :cx="a[0]" :cy="a[1]" r="7" :fill="a[2]" />
            <path v-if="m.minus" d="M19 0H29" :stroke="red" stroke-width="3" />
          </g>
          <path v-if="k === 0" :d="`M206 ${p.y + 1}l11 12 22-26`" :stroke="teal" class="mk" />
          <path v-else-if="k === 1" :d="`M210 ${p.y - 12}l24 24m0-24l-24 24`" :stroke="rust" class="mk" />
          <g v-else><rect x="194" :y="p.y - 19" width="60" height="38" rx="10" :fill="ink" /><text x="224" :y="p.y + 8" style="fill:#fff; font-weight:700">LLM</text></g>
          <text x="2" :y="p.y + 61" style="text-anchor:start">{{ p.q }}</text>
        </g>
      </svg>

      <svg v-else-if="i === 2" viewBox="0 0 208 320">
        <g fill="none" :stroke="ink" stroke-width="4" stroke-linecap="round" stroke-linejoin="round">
          <g transform="translate(104,72)"><path :d="hex(56)" /><path d="M4-43 36-24.500M36 24.500 4 43M-38-18V18" /></g>
          <g transform="translate(104,244)"><path :d="hex(56)" /><circle r="30" /></g>
        </g>
        <path d="M88 153h32M88 165h32" :stroke="rose" stroke-width="6" stroke-linecap="round" />
      </svg>

      <svg v-else-if="i === 3" viewBox="0 0 194 320">
        <line v-for="(x, j) in ax" :key="j" :x1="x" :x2="x" :y1="j % 2 ? 48 : 84" :y2="j % 2 ? 272 : 236" :stroke="pal[j]" stroke-width="3.5" stroke-dasharray="2 9" stroke-linecap="round" />
        <g v-for="s in [0, 1]" :key="s">
          <line v-for="j in 3" :key="j" :x1="ax[j - 1]" :x2="ax[j]" :y1="(j % 2 ? 84 : 48) + s * (j % 2 ? 152 : 224)" :y2="(j % 2 ? 48 : 84) + s * (j % 2 ? 224 : 152)" :stroke="slate" stroke-width="4" />
          <g v-for="(x, j) in ax" :key="'n' + j" :transform="`translate(${x},${s ? (j % 2 ? 272 : 236) : (j % 2 ? 48 : 84)})`">
            <circle r="20" fill="#fff" /><circle r="20" :fill="pal[j]" fill-opacity=".38" :stroke="pal[j]" stroke-width="3" /><text y="8">{{ el[j] }}</text>
          </g>
        </g>
      </svg>

      <svg v-else viewBox="0 0 170 320">
        <g stroke-width="3.5" fill-opacity=".1"><circle cx="58" cy="82" r="54" :stroke="teal" :fill="teal" /><circle cx="112" cy="82" r="54" :stroke="rose" :fill="rose" /></g>
        <g :fill="teal"><circle cx="85" cy="58" r="7" /><circle cx="78" cy="82" r="7" /><circle cx="93" cy="92" r="7" /><circle cx="83" cy="110" r="7" /></g>
        <g :fill="gold"><circle cx="28" cy="68" r="7" /><circle cx="34" cy="100" r="7" /></g>
        <circle cx="140" cy="84" r="7" :fill="rust" />
        <g v-for="(w, j) in ['correct', 'missed', 'invented']" :key="w"><circle cx="30" :cy="190 + j * 42" r="9" :fill="[teal, gold, rust][j]" /><text x="52" :y="198 + j * 42" style="text-anchor:start; font-size:25px">{{ w }}</text></g>
      </svg>
    </div>
  </div>
</template>

<style scoped>
.es { display: grid; grid-template-columns: 184px 282px 232px 218px 1fr; gap: 12px; margin-top: 16px; }
.box { height: 476px; padding: 14px 12px; transition: opacity .35s; }
.box > b { display: block; font-size: 26px; white-space: nowrap; }
.box > p { font-size: 25px; line-height: 1.25; color: var(--slate); margin: 2px 0 14px; white-space: pre-line; }
svg { display: block; width: 100%; height: 320px; }
text { font-family: 'CMU', sans-serif; font-size: 23px; text-anchor: middle; fill: var(--text); }
.big { font-size: 32px; }
.ln { fill: none; stroke-width: 4px; stroke-linecap: round; stroke-linejoin: round; }
.mk { fill: none; stroke-width: 6px; stroke-linecap: round; stroke-linejoin: round; }
</style>
