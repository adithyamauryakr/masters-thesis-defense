<script setup lang="ts">
// The score shrinks as the matching gets stricter; the dotted part is what was lost.
// Macro F1 averaged over both proprietary models and the 8 shared methods.
// Source: generated/results_commands.tex (Shared…FMacro)
import { useSlideContext } from '@slidev/client'
const { $clicks } = useSlideContext()
const rows = [
  { n: 'Species found', v: 0.86, at: 0, c: 'var(--teal)' },
  { n: '+ connectivity', v: 0.72, from: 0.86, loss: '−0.14', at: 1, c: 'var(--rust)' },
  { n: '+ exact structure', v: 0.67, from: 0.72, at: 1, c: 'var(--rust)' },
  { n: 'Curved arrow', v: 0.72, at: 2, c: 'var(--slate)' },
  { n: 'Complete reaction step', v: 0.62, at: 2, c: 'var(--slate)' },
]
const blocks = [rows.slice(0, 3), rows.slice(3, 4), rows.slice(4)] // species, arrows, steps
const on = (at: number) => $clicks.value >= at
// a block's grid comes with its first row; the F1 axis sits under the last block shown
const shown = (k: number) => on(blocks[k][0].at)
const hasAxis = (k: number) => shown(k) && (k === blocks.length - 1 || !shown(k + 1))
const pc = (v: number) => `${v * 100}%`
</script>

<template>
  <div class="ladder">
    <div v-for="(block, k) in blocks" :key="k" class="block">
      <div class="plot" :class="{ off: !shown(k) }">
        <div v-for="t in [0, 0.2, 0.4, 0.6, 0.8, 1]" :key="t" class="rule" :class="{ base: !t }" :style="{ left: pc(t) }"><span v-if="hasAxis(k)">{{ t.toFixed(1) }}</span></div>
        <div v-if="hasAxis(k)" class="axis">F1</div>
      </div>
      <div v-for="r in block" :key="r.n" class="r" :class="{ off: !on(r.at) }" :style="{ '--c': r.c }">
        <div class="n">{{ r.n }}</div>
        <div class="t">
          <div v-if="r.from" class="lost" :style="{ left: pc(r.v), width: pc(r.from - r.v) }"><span v-if="r.loss">{{ r.loss }}</span></div>
          <div class="stem" :style="{ width: pc(on(r.at) ? r.v : r.from ?? 0) }"><i /></div>
        </div>
        <b>{{ r.v.toFixed(2) }}</b>
      </div>
    </div>
  </div>
</template>

<style scoped>
.ladder { display: grid; gap: 38px; margin: 26px 0 70px; }
.block { position: relative; }
.plot { position: absolute; left: 324px; right: 104px; top: 0; bottom: 0; transition: opacity .35s; }
.rule { position: absolute; top: 0; bottom: 0; border-left: 1px solid #E6EAEC; }
.rule.base { border-left: 2px solid var(--line); }
.rule span { position: absolute; top: 100%; margin-top: 4px; width: 60px; left: -30px; text-align: center; font-size: 22px; line-height: 26px; color: var(--slate); }
.axis { position: absolute; top: 100%; left: 0; right: 0; margin-top: 29px; text-align: center; font-size: 24px; line-height: 28px; }
.r { position: relative; height: 72px; display: grid; grid-template-columns: 300px 1fr 80px; gap: 24px; align-items: center; transition: opacity .35s; }
.off { opacity: 0; }
.n { text-align: right; font-size: 28px; }
.t { position: relative; height: 4px; }
.stem { position: relative; height: 4px; background: color-mix(in srgb, var(--c) 55%, #fff); transition: width .8s cubic-bezier(.45,0,.3,1); }
.stem i { position: absolute; right: -10px; top: -8px; width: 20px; height: 20px; border-radius: 50%; background: var(--c); }
.lost { position: absolute; top: 0; height: 0; border-top: 4px dotted var(--rust); opacity: .75; }
.lost::after { content: ''; position: absolute; right: -8px; top: -10px; width: 16px; height: 16px; box-sizing: border-box; border-radius: 50%; background: #fff; border: 3px solid var(--rust); }
.lost span { position: absolute; left: 0; right: 0; bottom: 9px; text-align: center; font-size: 26px; line-height: 28px; font-weight: 700; color: var(--rust); }
.r b { font-size: 32px; color: var(--c); }
</style>
