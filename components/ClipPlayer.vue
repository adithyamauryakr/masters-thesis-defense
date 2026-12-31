<script setup lang="ts">
// Plays anim/<name> up to the next cue on each click, then holds the frame.
// Going back, or landing mid-slide, jumps straight to the held frame.
import { computed, nextTick, onBeforeUnmount, onMounted, ref, watch } from 'vue'
import { useIsSlideActive, useSlideContext } from '@slidev/client'

const SPEED = 1.35 // playback speed of every animation; 1 = as rendered

const props = defineProps<{ name: string }>()
const all = import.meta.glob('../cues/*.json', { eager: true, import: 'default' }) as Record<string, number[]>
const cues = all[`../cues/${props.name}.json`] ?? []
const file = `${import.meta.env.BASE_URL}video/${props.name}.mp4`
const src = ref<string>() // set once the whole clip is in memory: a streamed clip can stall mid-play

const { $clicks, $clicksContext, $renderContext } = useSlideContext()
const active = useIsSlideActive()
const video = ref<HTMLVideoElement>()
const live = computed(() => ['slide', 'presenter'].includes($renderContext.value))
let raf = 0, dog = 0
let goal: number | null = null // the cue being played to

const stopAt = (c: number) => cues[Math.min(c, cues.length - 1)] ?? 0
function hold(t: number) {
  cancelAnimationFrame(raf)
  goal = null
  video.value!.pause()
  video.value!.currentTime = t
}
function playTo(from: number, to: number) {
  const v = video.value!
  cancelAnimationFrame(raf)
  if (Math.abs(v.currentTime - from) > 0.35) v.currentTime = from
  v.playbackRate = SPEED
  // Pausing a play() that is still starting rejects with AbortError: that is us, not a failure.
  v.play().catch(e => e.name !== 'AbortError' && hold(to))
  goal = to
  const tick = () => { if (!stopAtGoal()) raf = requestAnimationFrame(tick) }
  tick()
  // Watchdog: the browser's decoder sometimes stalls. Restart it once, then jump to the cue.
  clearInterval(dog)
  let pos = v.currentTime, since = performance.now(), nudged = false
  dog = window.setInterval(() => {
    if (goal === null) return clearInterval(dog)
    const now = performance.now()
    if (v.currentTime > pos + 0.1) { pos = v.currentTime; since = now; return }
    if (now - since > 3000) {
      console.info(`clip ${props.name}: stalled at ${pos}, jumped to the cue`)
      hold(to)
    }
    else if (now - since > 1500 && !nudged) {
      console.info(`clip ${props.name}: stalled at ${pos}, restarted`)
      nudged = true
      v.pause()
      v.play().catch(() => {})
    }
  }, 250)
}
// Runs every screen refresh, and on the video's own timeupdate in case refreshes stall.
function stopAtGoal() {
  const v = video.value
  if (!v || goal === null) return true
  if (v.currentTime < goal) return false
  v.pause()
  // On a busy machine this check runs late: go back to the cue frame.
  if (v.currentTime > goal + 0.15) v.currentTime = goal
  goal = null
  return true
}
function update(c: number, prev: number | undefined) {
  if (!video.value || !src.value) return
  if (!live.value) return hold(stopAt(c))
  if (!active.value) return
  const forward = prev === undefined ? c === 0 : c === prev + 1
  if (forward && c < cues.length) playTo(c ? cues[c - 1] : 0, stopAt(c))
  else if (stopAt(c) !== stopAt(prev ?? -1) || prev === undefined) hold(stopAt(c))
}
onMounted(async () => {
  $clicksContext.register(`reel-${props.name}`, { max: cues.length - 1, delta: 0 } as any)
  src.value = await fetch(file).then(r => r.ok ? r.blob() : Promise.reject(r.status))
    .then(b => `${URL.createObjectURL(b)}#${props.name}.mp4`) // the name is read by check, export and capture
    .catch(() => file)
  await nextTick()
  update($clicks.value, undefined)
})
watch(() => $clicks.value, (c, p) => update(c, p))
watch(active, a => a ? update($clicks.value, undefined) : video.value?.pause())
onBeforeUnmount(() => {
  cancelAnimationFrame(raf)
  clearInterval(dog)
  if (src.value?.startsWith('blob:')) URL.revokeObjectURL(src.value.split('#')[0])
})
</script>

<template>
  <video ref="video" class="reel" :src="src" muted playsinline preload="auto" @timeupdate="stopAtGoal" disablepictureinpicture />
</template>

<style scoped>
.reel { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; pointer-events: none; }
</style>
