<script setup lang="ts">
// Zero-shot macro F1 as lollipops. Source: generated/results_commands.tex (…ImgZero…FMacro)
import { useSlideContext } from '@slidev/client'
const { $clicks } = useSlideContext()
const models = [
  { name: 'Claude Opus 5.5', c: 'var(--rust)', open: false },
  { name: 'GPT-6 Astra', c: 'var(--teal)', open: false },
  { name: 'Qwen 3.8 27B', c: 'var(--pink)', open: true },
  { name: 'Gemma 4 31B', c: 'var(--text)', open: true },
]
const groups = [
  { name: 'Species found', v: [0.88, 0.85, 0.50, 0.34] },
  { name: 'Exact molecule', v: [0.67, 0.72, 0.28, 0.20] },
  { name: 'Exact reaction step', v: [0.60, 0.54, 0.19, 0.09] },
  { name: 'Curved arrow', v: [0.83, 0.74, 0.18, 0.11] },
]
const on = (i: number) => !models[i].open || $clicks.value >= 1
</script>

<template>
  <div class="legend">
    <span v-for="(m, i) in models" :key="m.name" :class="{ off: !on(i), open: m.open }" :style="{ '--c': m.c }"><i />{{ m.name }}</span>
  </div>
  <div class="bars">
    <div v-for="(g, k) in groups" :key="g.name" class="group">
      <div class="lab">{{ g.name }}</div>
      <div class="plot">
        <div v-for="t in [0, 0.2, 0.4, 0.6, 0.8, 1]" :key="t" class="rule" :class="{ base: !t }" :style="{ left: `${t * 100}%` }"><span v-if="k === groups.length - 1">{{ t.toFixed(1) }}</span></div>
        <div v-if="k === groups.length - 1" class="axis">F1</div>
        <div v-for="(v, i) in g.v" :key="i" class="row" :class="{ off: !on(i), open: models[i].open }" :style="{ '--c': models[i].c }">
          <div class="stem" :style="{ width: on(i) ? `${v * 100}%` : 0 }"><i /><b>{{ v.toFixed(2) }}</b></div>
        </div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.legend { display: flex; gap: 40px; font-size: 24px; margin-left: 270px; }
i { display: inline-block; width: 15px; height: 15px; border-radius: 50%; background: var(--c); border: 3px solid var(--c); box-sizing: border-box; }
.open i { background: #fff; }
.legend i { margin-right: 10px; }
.legend span, .row { transition: opacity .35s; }
.off { opacity: 0; }
.bars { position: relative; margin: 16px 0 66px; display: grid; gap: 22px; }
.plot { position: relative; }
.rule { position: absolute; top: 0; bottom: 0; border-left: 1px solid #E6EAEC; }
.rule.base { border-left: 2px solid var(--line); }
.rule span { position: absolute; top: 100%; margin-top: 4px; width: 60px; left: -30px; text-align: center; font-size: 22px; line-height: 26px; color: var(--slate); }
.axis { position: absolute; top: 100%; left: 0; right: 0; margin-top: 29px; text-align: center; font-size: 24px; line-height: 28px; }
.group { display: grid; grid-template-columns: 248px 1fr; gap: 22px; align-items: center; margin-right: 60px; }
.lab { text-align: right; font-size: 28px; }
.row { position: relative; height: 24px; display: flex; align-items: center; }
.stem { position: relative; height: 3px; background: color-mix(in srgb, var(--c) 55%, #fff); transition: width .65s cubic-bezier(.2,.7,.2,1); }
.stem i { position: absolute; right: -7.5px; top: -6px; }
.stem b { position: absolute; left: 100%; margin-left: 16px; top: -11px; font-size: 24px; line-height: 25px; font-weight: 400; }
</style>
