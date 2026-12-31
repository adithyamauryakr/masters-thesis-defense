<script setup lang="ts">defineProps<{ image: string }>()</script>
<template><div class="slidev-layout sl plot"><div class="tx"><slot /></div><img :src="image"></div></template>
<style scoped>
.plot { display: grid; grid-template-columns: 330px 1fr; gap: 30px; }
.plot img { max-width: 100%; max-height: 640px; margin: auto; object-fit: contain; }
.tx :deep(h1) { font-size: 34px; } .tx :deep(p) { font-size: 21px; }
</style>
