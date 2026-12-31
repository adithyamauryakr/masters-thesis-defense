<script setup lang="ts">defineProps<{ act: string }>()</script>
<template>
  <div class="slidev-layout act">
    <div class="holes"><i v-for="n in 16" :key="n" /></div>
    <div class="mid"><p>{{ act }}</p><slot /></div>
    <div class="holes"><i v-for="n in 16" :key="n" /></div>
  </div>
</template>
<style scoped>
.act { padding: 0; height: 100%; display: flex; flex-direction: column; justify-content: space-between; background: #fff; }
.holes { background: #2B2F36; height: 96px; display: flex; justify-content: space-evenly; align-items: center; }
.holes i { width: 44px; height: 34px; border-radius: 8px; background: #fff; }
.mid { text-align: center; }
.mid p { font-size: 28px; color: var(--gold); margin: 0 0 14px; }
.mid :deep(h1) { font-size: 66px; }
</style>
