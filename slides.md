---
theme: none
title: The Missing Middle
info: M.Sc. thesis defense, Adithya Maurya K R
canvasWidth: 1280
aspectRatio: 16/9
colorSchema: light
transition: fade
fonts:
  provider: none
layout: default
---

<div class="mt-24">
  <h1 style="font-size:84px">The Missing Middle</h1>
  <p style="font-size:32px; max-width:980px" class="slate">From Curved Arrows to Structured Data: Extracting Reaction Mechanisms from Images with Multimodal Large Language Models</p>
</div>

<div class="mt-14">
  <p><b>Adithya Maurya K R</b>, M.Sc. thesis defense</p>
  <p class="small slate">Supervisor: Dr. Kevin Jablonka. Co-supervisor: Martiño Ríos García.<br>UM-DAE Centre for Excellence in Basic Sciences and Friedrich Schiller University Jena</p>
</div>

<div class="flow" style="position:absolute; right:64px; bottom:44px; gap:36px">
  <img src="/img/cbs.png" style="height:72px"><img src="/img/Logo_UniJena.png" style="height:72px">
</div>

<!-- 20 s. Name, title, thank the committee. Do not explain the title yet. -->

---
layout: act
act: Act I
---

# A film with no middle

<!-- 5 s. Just let it land. -->

---
layout: reel
reel: MissingMiddle
---

# Reaction databases keep only the first and last scene

<!--
50 s. Entry: reactants and products. Click 1: the missing mechanism. Click 2: databases store only the ends.
-->

---
layout: reel
reel: CurvedArrows
---

# The middle, drawn with curved arrows

<!--
80 s. SN2. Entry: nucleophile, electrophile. Click 1: n(O) into sigma*. Click 2: C-Br breaks. Click 3: transition state. Click 4: inversion.
-->

---

# The mechanism decides the stereochemistry

<div class="cols" style="grid-template-columns: 1.25fr 1fr; align-items:center">
<div>
  <img src="/img/aldol.png" style="width:100%">
  <p class="src">Aldol reaction of a (<i>Z</i>)-enolate, from Kürti and Czakó (2005)</p>
</div>
<div>
  <p>Two chair-like <b>Zimmerman–Traxler</b> transition states</p>
  <div v-click class="mt-6"><b class="teal">Rationalise</b><br>selectivity</div>
  <div v-click class="mt-5"><b class="gold">Anticipate</b><br>side products</div>
  <div v-click class="mt-5"><b class="rust">Transfer</b><br>to unfamiliar substrates</div>
</div>
</div>

<!--
60 s. Green arrows = 1,3-diaxial interactions of R1 with X and L.
Three clicks: rationalise, anticipate, transfer.
-->

---

# An autonomous lab needs the middle, too

<div class="lab">
  <svg viewBox="0 0 600 524">
    <path d="M392 89A196 196 0 0 1 479 182" fill="none" stroke="#465A64" stroke-width="4"/><path d="M486 199L487 179 471 186Z" fill="#465A64"/><path d="M484 329A196 196 0 0 1 410 424" fill="none" stroke="#465A64" stroke-width="4"/><path d="M395 435L415 432 405 417Z" fill="#465A64"/><path d="M208 435A196 196 0 0 1 121 342" fill="none" stroke="#465A64" stroke-width="4"/><path d="M114 325L113 345 129 338Z" fill="#465A64"/><path d="M116 195A196 196 0 0 1 190 100" fill="none" stroke="#465A64" stroke-width="4"/><path d="M205 89L185 92 195 107Z" fill="#465A64"/>
    <rect x="220" y="32" width="160" height="68" rx="14" fill="#F4F0EC" stroke="#2D7D8B" stroke-width="4"/><text x="300" y="76" fill="#2D7D8B">Plan</text><rect x="416" y="228" width="160" height="68" rx="14" fill="#F4F0EC" stroke="#26292E" stroke-width="4"/><text x="496" y="272" fill="#26292E">Run</text><rect x="220" y="424" width="160" height="68" rx="14" fill="#F4F0EC" stroke="#8F6110" stroke-width="4"/><text x="300" y="468" fill="#8F6110">Analyse</text><rect x="24" y="228" width="160" height="68" rx="14" fill="#F4F0EC" stroke="#A34C3F" stroke-width="4"/><text x="104" y="272" fill="#A34C3F">Decide</text>
    <g v-click="1"><path d="M300 204L300 108" stroke="#2D7D8B" stroke-width="4" stroke-dasharray="3 9" stroke-linecap="round"/><path d="M300 320L300 416" stroke="#8F6110" stroke-width="4" stroke-dasharray="3 9" stroke-linecap="round"/><path d="M208 262L192 262" stroke="#A34C3F" stroke-width="4" stroke-dasharray="3 9" stroke-linecap="round"/><rect x="212" y="212" width="176" height="100" rx="50" fill="#26292E"/><text x="300" y="271" fill="#fff" style="font-size:27px">mechanism</text></g>
  </svg>
  <div>
  <LabPhoto />
  <div v-click="1" class="q">
    <div><b class="teal">Plan</b><p>Which route is likely to work?</p></div>
    <div><b class="gold">Analyse</b><p>Which by-products should we look for?</p></div>
    <div><b class="rust">Decide</b><p>Why did it fail, and what next?</p></div>
  </div>
  </div>
</div>

<style>
.lab { display: grid; grid-template-columns: 600px 1fr; gap: 44px; align-items: center; margin-top: 14px; }
.lab text { font-family: CMU; font-size: 30px; font-weight: 700; text-anchor: middle; }
.lab .q > div { margin: 34px 0; } .lab b { font-size: 34px; } .lab p { margin: 4px 0 0; }
.lab figure + .q > div { margin: 12px 0 0; line-height: 1.2; } .lab figure + .q b { font-size: 30px; } .lab figure + .q p { font-size: 28px; margin: 0; }
</style>

<!--
40 s. Entry: the loop of a self-driving lab. Click: what the mechanism adds at three of the four stations.
-->

---

# A century of mechanisms is locked inside figures

<div class="cols mt-4">
<div class="box" style="height:470px">
  <b class="rust">What AI models learn from</b>
  <p class="big rust" style="margin-top:16px; font-size:64px">2 million +</p>
  <p style="margin:8px 0 30px">reactions, without mechanisms</p>
  <svg viewBox="0 0 488 150" class="elim" style="width:100%">
    <g fill="none" stroke="#26292E" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">
      <path d="M6 66 36 49 66 66 96 49M66 66V92"/>
      <path d="M116 66H206M198 60 206 66 198 72" stroke="#465A64" stroke-width="2"/>
      <g stroke="#2D7D8B"><path d="M228 42 258 25 288 42 318 25M291 48 318 33"/></g>
      <g stroke="#A34C3F"><path d="M228 122 258 105 288 122 318 105M261 111 283 123"/></g>
    </g>
    <text x="66" y="112" text-anchor="middle">F</text>
    <text class="s" x="161" y="52" text-anchor="middle" fill="#465A64">NaOH</text><text class="s" x="161" y="90" text-anchor="middle" fill="#465A64">EtOH</text>
    <text x="336" y="31" style="font-weight:700" fill="#2D7D8B">1-butene</text><text class="s" x="336" y="56" fill="#2D7D8B">main product</text>
    <text x="336" y="111" fill="#A34C3F">2-butene</text><text class="s" x="336" y="136" fill="#A34C3F">LLM’s answer*</text>
  </svg>
</div>
<div v-click class="box" style="height:470px">
  <b class="teal">Where the mechanisms are</b>
  <p class="big teal" style="margin-top:16px; font-size:56px; line-height:67px; white-space:nowrap">About 100 years</p>
  <p style="margin:8px 0 0">of curved-arrow schemes</p>
  <div style="overflow:hidden; margin-top:36px"><img src="/img/dieckmann.png" style="width:215%; max-width:none; mix-blend-mode:multiply"></div>
</div>
</div>

<p class="src foot">* Own test: one question to one LLM, 15 November 2026</p>

<style>.elim text { font-family: CMU; font-size: 24px; } .elim .s { font-size: 23px; }</style>

<!--
45 s. A model trained on the left can name the right product and still not give a valid route to it.
-->

---
layout: reel
reel: PixelsNotChemistry
---

# A scheme is not data

<!--
50 s. Entry: what a chemist sees. Click 1: what the LLM is given. These are real pixel values from the arrow in the box.
-->

---

<div class="mt-12">
  <h1 style="font-size:56px; max-width:1130px">Can multimodal LLMs translate mechanism schemes into structured data, without task-specific training?</h1>
</div>

<div class="mt-10" style="display:grid; grid-template-columns:repeat(3,1fr); gap:28px">
  <div v-click class="box"><b class="gold">A language</b><p class="slate">representation</p></div>
  <div v-click class="box"><b class="teal">An answer key</b><p class="slate">ground truth</p></div>
  <div v-click class="box"><b class="rust">A fair examiner</b><p class="slate">evaluation</p></div>
</div>

<!-- 40 s. This is the research question. The three boxes are the plan for Act II. -->

---
layout: act
act: Act II
---

# Setting the exam

---
clicks: 2
---

# Existing notations: one S<sub>N</sub>2 step, five ways

<Notations />

<p class="src foot">Written for this talk. FlowER: Joung (2025). MechSMILES: Neukomm (2026). SM-SMARTS: Chen (2026)</p>

<!-- 90 s. Entry: same step, five notations; colour = a stored curved arrow. Click 1: what each lacks. Click 2: what MechJSON adds. -->

---
layout: reel
reel: MechJson
---

# A language (representation): MechJSON

<p class="slate" style="font-size:25px; margin-top:-12px">Inspired by <b class="teal">graph theory</b></p>

<!--
65 s. Entry: molecules. Click 1: the step. Click 2: curved arrows become addresses. Click 3: full network.
-->

---

# One schema for what textbooks actually draw

<div class="feat">
  <div class="box"><div class="im"><img src="/img/c_cr.png"></div><div><b class="teal">Hapticity</b><p>η<sup>6</sup>: one bond, six carbons</p>
<pre>source: "Cr0"
target: ["C0", "C1", "C2",
         "C3", "C4", "C5"]</pre></div></div>
  <div class="box"><div class="im"><img src="/img/c_ts.png"></div><div><b class="gold">Transition states</b><p>partial bonds</p>
<pre>source: "C1"
target: "C2"
order:  0.5
bond_class: "partial"</pre></div></div>
  <div class="box"><div class="im"><img src="/img/c_syn.png"></div><div><b class="rust">Stereochemistry</b><p>wedge and hash, as drawn</p>
<pre>source: "C0"
target: "O0"
stereo: "solid wedge"</pre></div></div>
  <div class="box"><div class="im"><img src="/img/c_chain.png"></div><div><b class="slate">Placeholders</b><p>R groups, chains, tethers</p>
<pre>id:     "R0"
symbol: "R"
type_label: "r_group"</pre></div></div>
</div>

<style>
.feat { display: grid; grid-template-columns: 1fr 1fr; gap: 20px; margin-top: 8px; }
.feat .box { padding: 16px 18px; height: 262px; display: grid; grid-template-columns: 184px 1fr; gap: 18px; }
.feat .im { background: #fff; border-radius: 8px; display: flex; align-items: center; justify-content: center; padding: 8px; }
.feat img { max-height: 205px; max-width: 100%; }
.feat p { font-size: 26px; line-height: 1.2; margin: 2px 0 12px; white-space: nowrap; }
.feat pre { font-family: 'CMU Mono', monospace; font-size: 22px; line-height: 1.35; margin: 0; background: none; }
</style>

<!-- 40 s. For the chemists: these are the cases that a plain molecular graph struggles with. Point at the chromium complex first. -->

---

# Three extraction strategies

<div class="mt-10" style="display:grid; gap:40px">
<div>
  <p><b class="teal">Direct image prompting.</b> <span class="slate">With 0, 1 or a few solved examples</span></p>
  <div class="flow"><div class="box">scheme image</div><span class="ar">→</span><div class="box ai">LLM</div><span class="ar">→</span><div class="box out">MechJSON</div></div>
</div>
<div v-click>
  <p><b class="gold">SVG as intermediate.</b> <span class="slate">A drawing stored as text</span></p>
  <div class="flow"><div class="box">scheme image</div><span class="ar">→</span><div class="box ai">LLM</div><span class="ar">→</span><div class="box">SVG text</div><span class="ar">→</span><div class="box ai">LLM</div><span class="ar">→</span><div class="box out">MechJSON</div></div>
</div>
<div v-click>
  <p><b class="rust">Staged workflow.</b> <span class="slate">With checks in between</span></p>
  <div class="flow"><div class="box">SVG text</div><span class="ar">→</span><div class="box ai">identify species</div><span class="ar">→</span><div class="box ai">molecular graphs,<br>reaction steps</div><span class="ar">→</span><div class="box ai">curved arrows</div><span class="ar">→</span><div class="box out">MechJSON</div></div>
</div>
</div>

<!-- 50 s. No training or fine-tuning anywhere: only prompts. -->

---

# An answer key: the ground truth

<div class="cols" style="align-items:center; margin-top:56px">
<div>
  <p>Named reactions from Kürti and Czakó, transcribed <b>by hand</b></p>
  <v-clicks>
  <p class="mt-8">A tidy output can still be <b>chemically wrong</b></p>
  <p class="mt-8">The key shows <b>how good</b> it is, <b>and at what</b></p>
  </v-clicks>
</div>
<div style="display:grid; grid-template-columns:1fr 1fr; gap:22px">
  <div class="box"><div class="big teal" style="font-size:96px">22</div>reactions</div>
  <div class="box"><div class="big" style="font-size:96px">272</div>species</div>
  <div class="box"><div class="big" style="font-size:96px">163</div>reaction steps</div>
  <div class="box"><div class="big rust" style="font-size:96px">149</div>curved arrows</div>
</div>
</div>

<!-- 50 s. Slow down. This is the "why ground truth" slide. -->

---
clicks: 4
---

# A fair examiner: the evaluation

<p class="slate" style="font-size:27px">Two correct answers can look different</p>

<EvalSteps />

<p v-click="4" class="small" style="margin:12px 0 0"><b class="teal">This work:</b> standard tools, combined for reaction mechanisms</p>

<!-- 45 s. Overview only. The next three slides show steps 2, 4 and 5. Step 3 comes back with the results. -->

---
layout: reel
reel: NetworkAlign
---

# Step 2: pair the species of both networks

<!--
130 s. Entry: two networks. Click 1: labels do not help. Click 2: same structure? Click 3: size clearly different? Click 4: unclear, ask an LLM. Click 5: best overall pairs. Click 6: aligned.
Say the question first. The technical name is the small line below it.
-->

---
clicks: 2
---

# Step 4: which atom is which?

<AtomMap />

<p class="small" style="margin:14px 0 0">Same colour: same atom. Dotted red: misread</p>

<!-- 45 s. Tried in this order. Entry: exact. Click 1: skeleton (elements, bonds and bond orders agree). Click 2: edit distance. -->

---
layout: reel
reel: Scoring
---

# Step 5: correct, missed or invented?

<!-- 50 s. Entry: the circles. Click 1: precision and recall. Click 2: F1. Example numbers, not results. -->

---
layout: act
act: Act III
---

# What the LLMs saw

---
clicks: 1
---

# Proprietary LLMs read mechanisms zero-shot

<ModelBars />

<p class="src foot">Macro F1, 22 reactions, canonical scoring. Zero-shot: no solved examples. Gemma: 2 of 22 requests failed, scored 0</p>

<!-- 65 s. Entry: two proprietary models. Click 1: the two open-weight models. Small open models: 27 and 31 billion parameters. -->

---

# Not every error is a chemical error

<div class="cols" style="align-items:center; margin-top:10px">
<div style="text-align:center">
  <svg viewBox="0 0 460 210" style="width:100%">
    <g fill="none" stroke="#26292E" stroke-width="5" stroke-linecap="round">
      <g transform="translate(110,105)"><path d="M0-80 69-40V40L0 80-69 40V-40Z"/><path d="M4-61 51-34M51 34 4 61M-54-28V28"/></g>
      <g transform="translate(350,105)"><path d="M0-80 69-40V40L0 80-69 40V-40Z"/><path d="M-4-61-51-34M-51 34-4 61M54-28V28"/></g>
    </g>
    <path d="M212 96h36M212 114h36" stroke="#2D7D8B" stroke-width="7" stroke-linecap="round"/>
  </svg>
  <p>Two Kekulé structures, <b class="teal">one molecule</b></p>
  <p class="slate">Strict scoring calls this an error</p>
</div>
<div v-click>
  <p style="margin-top:0"><b>Canonical rules</b> <span class="slate">(F1, strict → canonical)</span></p>
  <div class="box gain">Exact molecule
    <div class="flow"><span class="big slate" style="font-size:54px">0.49</span><span class="ar">→</span><span class="big teal">0.67</span></div>
    <p class="slate">Mostly: labels such as “leaving group” no longer count</p></div>
  <div class="box gain">Curved arrow
    <div class="flow"><span class="big slate" style="font-size:54px">0.49</span><span class="ar">→</span><span class="big teal">0.72</span></div>
    <p class="slate">Mostly: its step need not match exactly</p></div>
</div>
</div>

<p class="src foot">Same answers, same rules for every model. Rules written after seeing errors on these 22 reactions</p>

<style>.gain { margin-top: 16px; padding: 18px 26px; } .gain p { font-size: 26px; line-height: 1.25; margin: 6px 0 0; }</style>

<!-- 55 s. Kekulé is the easiest example, not the main source of the gain. Say where the gain comes from. -->

---
clicks: 2
---

# Species are found, connectivity is lost

<Ladder />

<p class="src foot">Macro F1, average over both proprietary models and 8 shared methods</p>

<!-- 55 s. Entry: 0.86 found. Click 1: the big drop is connectivity. Click 2: arrows and steps. -->

---

# A good SVG helps Claude with stereochemistry

<div class="cols mt-8">
<div class="box" style="height:440px">
  <b class="gold">SVG drawn by GPT-6 Astra</b>
  <p class="big gold mt-4">+0.13</p>
  <p>F1 on <b>wedges and hashes</b>, Claude Opus 5.5 against its zero-shot</p>
  <p class="slate">95% CI 0.05 to 0.22, 9 reactions</p>
  <p class="slate">No gain from Claude’s own SVG, or for GPT</p>
</div>
<div v-click class="box" style="height:440px">
  <b class="rust">Staged workflow</b>
  <p class="big rust mt-4">0.77 → 0.83</p>
  <p>F1 on <b>curved arrows</b>, Claude Opus 5.5 against its best single call</p>
  <p class="slate">10 reactions: promising, not confirmed</p>
  <p class="slate">GPT’s run was cut short</p>
</div>
</div>

<!-- 50 s. Claude only, on both sides. Be careful with the claim on the right: ten reactions. -->

---

# It breaks on organometallic and placeholder notation

<img src="/img/dotz.png" style="height:345px; margin:0 auto">
<p class="src" style="text-align:center; margin-top:0">Dötz benzannulation. Species found: F1 0.63, connectivity: 0.14</p>

<div class="cols" style="margin-top:10px">
  <div v-click class="box" style="padding:16px 24px"><b class="rust">Reading errors</b><br>The models must improve</div>
  <div v-click class="box" style="padding:16px 24px"><b class="teal">Representation mismatches</b><br>(CO)<sub>5</sub> or five CO? The benchmark must improve</div>
</div>

<!-- 50 s. Point at Cr(CO)5, then at the arc, which stands for any tether. -->

---

# What this does not show yet, and what comes next

<div class="cols mt-8">
<div>
  <b class="slate">Limits today</b>
  <ul class="mt-4 lim">
    <li>22 reactions, all from one textbook</li>
    <li>Small open-weight models tested</li>
    <li>An LLM judge helps with pairing</li>
    <li>Conditions are not scored</li>
  </ul>
</div>
<div v-click>
  <b class="teal">Next</b>
  <ul class="mt-4 lim">
    <li>More reactions and sources</li>
    <li>Larger open-weight models</li>
    <li>One form for ligands and placeholders</li>
    <li>Checks for atoms, charge and valence</li>
  </ul>
</div>
</div>

<style>.lim { list-style: disc; padding-left: 26px; } .lim li { margin: 24px 0; }</style>

<!-- 45 s. Say the limits plainly before the committee does. -->

---

# Conclusion

<div class="concl">
  <div><b class="teal">Zero-shot extraction works</b><div class="num"><b class="teal">0.67–0.72</b><span>exact-molecule F1</span></div></div>
  <div v-click><b class="gold">Evaluation must be canonical</b><div class="num"><b class="gold">0.49 → 0.67</b><span>strict → canonical</span></div></div>
  <div v-click><b class="slate">A good SVG helps Claude with stereo</b><div class="num"><b class="slate">+0.13</b><span>bond-stereo F1, GPT’s SVG</span></div></div>
  <div v-click><b class="rust">Connectivity is the bottleneck</b><div class="num"><b class="rust">0.86 → 0.72</b><span>found → connectivity</span></div></div>
</div>

<style>
.concl { display: grid; font-size: 36px; margin-top: 24px; }
.concl > div { display: grid; grid-template-columns: 1fr 330px; gap: 40px; align-items: center; border-top: 2px solid var(--line); height: 128px; }
.concl .num b { display: block; font-size: 46px; line-height: 1.1; }
.concl .num span { display: block; font-size: 25px; line-height: 1.3; color: var(--slate); }
</style>

<!-- 50 s. Source: thesis chapter 10, third paragraph, same order; numbers from chapter 7. -->

---
layout: reel
reel: RestoredMiddle
---

# The middle is within reach

<p v-click="2" style="position:absolute; left:0; right:0; bottom:60px; text-align:center; font-size:36px">A first step towards building <b class="teal">mechanism datasets at scale</b></p>

<!-- 25 s. Click 1: the middle appears. Click 2: closing line. Stop there. -->

---

# Acknowledgements

<div class="cols" style="margin-top:20px">
<div>
  <b class="teal">People</b>
  <p class="mt-6"><b>Dr. Kevin Jablonka</b><br><span class="slate">supervisor</span></p>
  <p class="mt-6"><b>Martiño Ríos García</b><br><span class="slate">co-supervisor</span></p>
  <p class="mt-6"><b>School of Chemical Sciences, CEBS</b><br><span class="slate">all faculty, for supporting my research stay</span></p>
  <p class="mt-6">My research group, friends and family</p>
</div>
<div>
  <b class="gold">Resources</b>
  <p class="mt-6"><b>Draco and Alpaca</b><br><span class="slate">computing clusters, Friedrich Schiller University Jena</span></p>
  <p class="mt-6"><b>LLM API access</b><br><span class="slate">provided by Dr. Kevin Jablonka</span></p>
</div>
</div>

<div class="flow" style="position:absolute; left:64px; bottom:44px; gap:36px">
  <img src="/img/cbs.png" style="height:84px"><img src="/img/Logo_UniJena.png" style="height:84px">
</div>

<!-- 20 s. People first, then the computing resources. -->

---

<div style="margin-top:210px; text-align:center">
  <h1 style="font-size:84px">Thank you</h1>
  <p class="slate" style="font-size:36px">Questions?</p>
</div>

<!-- Leave this up during questions. Backup slides follow. -->

---
layout: act
act: Backup
---

# Deleted scenes

---

# All components, all four models

<DotPlot kind="components" />

<p class="src foot">Macro F1, zero-shot, 22 reactions, canonical scoring. Hollow: open-weight. Gemma: 2 of 22 requests failed, scored 0</p>

---

# Most of the molecule score is lost at connectivity

<DotPlot kind="molLadder" />

<p class="src foot">Macro F1, 22 reactions, matching gets stricter from top to bottom</p>

---

# Right atoms mean right step and electron count

<DotPlot kind="arrowLadder" />

<p class="src foot">Macro F1, 22 reactions, matching gets stricter from top to bottom</p>

---

# Claude Opus 5.5 or GPT-6 Astra?

<DotPlot kind="models" />

<p class="src foot">Macro F1, mean of 8 shared methods, 22 reactions</p>

---

# Raster image or SVG?

<DotPlot kind="svg" />

<p class="src foot">Macro F1, 22 reactions</p>

---

# Strict or canonical scoring

<DotPlot kind="canon" />

<p class="src foot">Macro F1, both proprietary models, 8 shared methods</p>

---

# Missed or invented?

<DotPlot kind="errors" />

<p class="src foot">8 shared methods, 22 reactions</p>

---

# Six difficult reactions

| Reaction | Found | Connectivity | Steps | Main cause |
|---|---|---|---|---|
| Dötz benzannulation | 0.63 | 0.14 | 0.36 | `(CO)5` or five `(CO)` |
| Enyne metathesis | 0.68 | 0.19 | 0.34 | `tether` or `R` |
| Dieckmann | 0.78 | 0.29 | 0.33 | `(CH2)n` or `R` |
| Bartoli | 0.92 | 0.34 | 0.81 | R group with variable position |
| Clemmensen | 0.83 | 0.80 | 0.33 | by-products left out of steps |
| Claisen | 0.81 | 0.78 | 0.62 | charges misplaced |

<style>
table { width: 100%; font-size: 26px; border-collapse: collapse; margin-top: 20px; }
th { text-align: left; color: var(--slate); font-weight: 400; }
th, td { padding: 12px 10px; border-bottom: 1px solid var(--line); }
</style>

---

# The pairing cost, in full

$$C_{gp} = -\,w_s\,S_{gp} + w_c\,D_{gp} - I_{gp}$$

<div class="mt-8" style="display:grid; gap:16px">
<div><b class="teal">S</b>, first priority: judged to be the same molecule (0 or 1)</div>
<div><b class="gold">D</b>, tie-breaker: share of its reaction partners with no counterpart (0 to 1)</div>
<div><b class="rust">I</b>, last tie-breaker: identical in every detail (0 or 1)</div>
</div>

$$w_c = 1000\,(n+1), \qquad w_s = w_c\,(n+1)$$

<p class="slate">A lower priority can never outvote a higher one. n: size of the larger molecule set.</p>

---
layout: reel
reel: Hungarian
---

# How the Hungarian algorithm finds the minimum

---
layout: reel
reel: WLHash
---

# Is it the same structure? The WL hash

<!--
55 s. Weisfeiler-Lehman (WL) hash. Entry: three C3H8O graphs. Click 1: label by element. Click 2: add neighbours. Click 3: hashes.
The codes on screen are real WL hashes.
-->

---

# How a WL hash can go wrong

<div class="mt-8">

**Same molecule, different hash:** possible, for example two Kekulé drawings. The LLM judge decides.

**Different molecules, same hash:** rare, for example decalin and bicyclopentyl. An exact graph comparison catches it.

**Different hash:** not a rejection. The pair goes on to checks 2 and 3. Check 2 rejects it only if the heavy atoms differ by more than one.

</div>

---

# <span style="font-size:37px">What the 22<br>reactions cover</span>

<FeatureMap />

<p class="src foot">Coloured: occurs in the answer key. Darker: closer to the highest count in that row</p>

---

# Related work: MechParser

| | MechParser (2026) | This work |
|---|---|---|
| Approach | trained for the task | general LLMs, no training |
| Output | SM-SMARTS, step by step | MechJSON, a network |
| Test set | 151 diagrams | 22 schemes |
| Stereochemistry, conditions | not modelled | represented |
| Arrow F1, own test set | 0.89 | 0.83 (best zero-shot) |

<p class="small slate mt-6">Not comparable: test sets, scoring and scope differ</p>

<style>
table { width: 100%; font-size: 26px; border-collapse: collapse; margin-top: 16px; }
th { text-align: left; color: var(--slate); font-weight: 700; }
th, td { padding: 12px 10px; border-bottom: 1px solid var(--line); }
</style>

---

# One drawing, stored as pixels or as text

<div class="cols rs" style="margin-top:14px; gap:36px">
<div class="box">
  <b class="rust">Raster image (PNG)</b><p class="small slate">a grid of coloured pixels</p>
  <div class="pic"><img src="/img/carbonyl.png" style="image-rendering:pixelated"></div>
  <pre>255  255  241  133  255  255  136  235  240
255  255  222  155  255  255  161  215  255
255  255  252  116  247  248  115  249  255</pre>
</div>
<div v-click class="box">
  <b class="teal">Vector image (SVG)</b><p class="small slate">a list of shapes with coordinates</p>
  <div class="pic"><img src="/img/carbonyl.svg"></div>
  <pre><span>&lt;text x="60" y="24"&gt;<b>O</b>&lt;/text&gt;</span>
<span>&lt;path d="M57 54V30M63 54V30"/&gt;</span>
<span class="rust">&lt;path d="M68 44C88 44 90 18 73 17"/&gt;</span></pre>
</div>
</div>

<style>
.rs .box { height: 520px; padding: 20px 26px; }
.rs .box > p { margin: 0; line-height: 1.3; }
.rs .pic { background: #fff; border-radius: 8px; height: 262px; margin: 10px 0; display: flex; justify-content: center; }
.rs .pic img { height: 262px; }
.rs pre { font-family: 'CMU Mono', monospace; font-size: 23px; line-height: 1.4; margin: 18px 0 0; background: none; }
</style>

<!-- 35 s. Click 1: the SVG side. -->
