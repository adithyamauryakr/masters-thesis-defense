<script setup lang="ts">
// One SN2 step (HO- + CH3Br) in five existing notations. Click 1: what each one lacks. Click 2: MechJSON.
// Teal = first curved arrow (O to C), rust = second (C-Br to Br). No colour = no arrow stored.
// BE matrix: diagonal = lone (non-bonding) electrons, off-diagonal = bond order; HO is treated as one centre. before + change = after.
// Syntax: Daylight theory manual; MechSMILES arXiv 2512.05722; SM-SMARTS arXiv 2612.05340, Table 1 and Appendix A.
import { useSlideContext } from '@slidev/client'
const { $clicks } = useSlideContext()
type Part = [string, string?]
const be = [[[6, 0, 0], [0, 0, 1], [0, 1, 6]], [[-2, 1, 0], [1, 0, -1], [0, -1, 2]], [[4, 1, 0], [1, 0, 0], [0, 0, 8]]]
const num = (v: number, k: number) => v < 0 ? `−${-v}` : k === 1 && v > 0 ? `+${v}` : `${v}`
const rows: { n: string, s: string, l: Part[][], x: string, be?: boolean }[] = [
  { n: 'SMARTS', s: 'search pattern', l: [[['[CX4][Br]']]], x: 'no reaction' },
  { n: 'SMIRKS', s: 'reaction rule', l: [[['[OH-:1].[C:2][Br:3]>>[OH+0:1][C:2].[Br-:3]']]], x: 'no curved arrows' },
  { n: 'BE matrix', s: 'used by FlowER', l: [], be: true, x: 'only electron counts,\nno stereochemistry' },
  { n: 'MechSMILES', s: 'SMILES + arrows', l: [[['[OH-:1].[CH3:2][Br:3]|'], ['(1, 2)', 'teal'], [';'], ['((2, 3), 3)', 'rust']]], x: 'no radicals,\none step at a time' },
  { n: 'SM-SMARTS', s: 'used by MechParser', l: [
    [['A: '], ['δ[αOH-:1]', 'teal'], ['.'], ['δ', 'teal'], ['[CH3:2]-[Br:3]']],
    [['B: '], ['δ[αOH-:1]', 'teal'], ['.'], ['δ', 'teal'], ['[CH3:2]'], ['![γBr:3]', 'rust']]], x: 'no stereochemical\nchange, no conditions' },
]
</script>

<template>
  <div class="nt">
    <svg viewBox="0 0 560 104">
      <g class="a"><text x="120" y="82">HO</text><text x="282" y="82">CH</text><text x="382" y="82">Br</text></g>
      <text x="308" y="90" class="sub">3</text><path d="M149 56h13" stroke="#26292E" stroke-width="3.5" />
      <path d="M322 72H360" stroke="#26292E" stroke-width="4" />
      <g class="i"><text x="92" y="100">1</text><text x="262" y="100">2</text><text x="410" y="100">3</text></g>
      <path d="M152 48C176 4 244 4 268 42" fill="none" stroke="#2D7D8B" stroke-width="4" /><path d="M274 53L256 42 274 34Z" fill="#2D7D8B" />
      <path d="M341 62C346 20 372 14 384 40" fill="none" stroke="#A34C3F" stroke-width="4" /><path d="M388 53L374 41 391 35Z" fill="#A34C3F" />
    </svg>
    <div v-for="r in rows" :key="r.n" class="r" :class="{ rbe: r.be, one: r.l.length === 1 }">
      <div><b>{{ r.n }}</b><span class="slate">{{ r.s }}</span></div>
      <div v-if="r.be" class="be">
        <div class="lb"><i>O</i><i>C</i><i>Br</i></div>
        <template v-for="(m, k) in be" :key="k"><u v-if="k">{{ k === 1 ? '+' : '=' }}</u><div class="mx"><i v-for="(v, j) in m.flat()" :key="j" :class="{ z: !v }">{{ num(v, k) }}</i></div></template>
      </div>
      <div v-else class="m"><p v-for="(l, i) in r.l" :key="i"><span v-for="(p, j) in l" :key="j" :class="p[1]">{{ p[0] }}</span></p></div>
      <div class="x rust" :style="{ opacity: $clicks >= 1 ? 1 : 0 }">{{ r.x }}</div>
    </div>
    <div class="us" :style="{ opacity: $clicks >= 2 ? 1 : 0 }"><b class="teal">MechJSON:</b> the whole scheme as one network, with stereochemistry, transition states, conditions</div>
  </div>
</template>

<style scoped>
svg { display: block; height: 100px; margin: -14px auto 6px; }
text { font-family: 'CMU', sans-serif; text-anchor: middle; fill: var(--text); }
.a text { font-size: 36px; } .sub { font-size: 24px; } .i text { font-size: 22px; fill: var(--slate); }
.r { line-height: 1.1; display: grid; grid-template-columns: 226px 1fr 258px; gap: 18px; align-items: center; height: 76px; border-top: 2px solid var(--line); }
.r.one { height: 68px; } .r.rbe { height: 98px; }
.be { display: flex; align-items: center; gap: 14px; font-size: 23px; line-height: 28px; } .be i { font-style: normal; text-align: center; } .be u { text-decoration: none; }
.lb { display: grid; width: 26px; color: var(--slate); } .mx { display: grid; grid-template-columns: repeat(3, 38px); padding: 0 4px; border: solid var(--slate); border-width: 0 2px; border-radius: 8px; } .mx .z { color: var(--slate); }
.r b { display: block; font-size: 27px; line-height: 1.15; } .r span.slate { font-size: 23px; line-height: 1.2; }
.m p { font-family: 'CMU Mono', monospace; font-size: 23px; line-height: 1.4; margin: 0; white-space: pre; }
.m .teal, .m .rust { font-weight: 700; }
.x { font-size: 26px; line-height: 1.2; white-space: pre-line; transition: opacity .35s; }
.us { background: var(--panel); border-radius: 12px; padding: 9px 20px; font-size: 26px; transition: opacity .35s; margin-top: 4px; }
</style>
