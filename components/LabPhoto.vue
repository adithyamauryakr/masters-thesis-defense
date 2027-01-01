<script setup lang="ts">
// Slide 6 photo. Save it as components/lab-photo.jpg (or .png) and rebuild. Without the file, nothing is shown.
const src = Object.values(import.meta.glob('./lab-photo.{jpg,png}', { eager: true, query: '?url', import: 'default' }))[0] as string | undefined
</script>
<template>
  <figure v-if="src"><img :src="src"><figcaption>Autonomous lab. © 2023 UC Regents, Berkeley Lab</figcaption></figure>
</template>
<style scoped>
figure { margin: 0; }
img { width: 100%; height: 232px; object-fit: cover; border-radius: 12px; }
figcaption { font-size: 22px; line-height: 1.3; color: var(--slate); margin-top: 4px; }
</style>
