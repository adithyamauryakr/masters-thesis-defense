<script setup lang="ts">defineProps<{ reel: string }>()</script>
<template><div class="slidev-layout sl"><ClipPlayer :name="reel" /><div class="over"><slot /></div></div></template>
<style scoped>.over { position: relative; z-index: 1; height: 100%; }</style>
