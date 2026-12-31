<script setup lang="ts">
// "10 / 30" during the talk; backup slides show their number only (press g, type it, Enter)
import { useNav } from '@slidev/client'
const { currentPage, currentLayout } = useNav()
const TALK = 30 // last slide of the talk
</script>
<template>
  <div v-if="currentPage > 1" class="pg" :class="{ act: currentLayout === 'act' }">
    <b>{{ currentPage }}</b><span v-if="currentPage <= TALK"> / {{ TALK }}</span>
  </div>
</template>
<style scoped>
.pg { position: absolute; right: 30px; bottom: 14px; font-family: 'CMU', sans-serif; font-size: 22px; line-height: 1; color: var(--slate); }
.pg b { font-weight: 400; color: var(--text); }
.pg.act { bottom: 112px; }
</style>
