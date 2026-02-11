<template>
  <div class="bg-dashboard-card rounded-lg border border-dashboard-border p-4 hover:border-neon-blue transition-colors">
    <p class="text-sm text-gray-400 mb-2">{{ title }}</p>
    <div class="flex items-baseline gap-1">
      <span :class="valueClass" class="text-3xl font-bold font-mono">{{ value }}</span>
      <span class="text-sm text-gray-400">{{ unit }}</span>
    </div>
    <div class="mt-2 flex items-center gap-1">
      <span class="text-xs px-2 py-0.5 rounded" :class="badgeClass">+12.5%</span>
      <span class="text-xs text-gray-500">较昨日</span>
    </div>
  </div>
</template>

<script setup>
import { computed } from 'vue'

const props = defineProps({
  title: String,
  value: String,
  unit: String,
  color: {
    type: String,
    default: 'blue'
  }
})

const valueClass = computed(() => ({
  'text-neon-blue': props.color === 'blue',
  'text-neon-green': props.color === 'green',
  'text-neon-yellow': props.color === 'yellow',
  'text-neon-orange': props.color === 'orange',
  'text-neon-red': props.color === 'red',
}))

const badgeClass = computed(() => ({
  'bg-blue-500/20 text-neon-blue': props.color === 'blue',
  'bg-green-500/20 text-neon-green': props.color === 'green',
  'bg-yellow-500/20 text-neon-yellow': props.color === 'yellow',
  'bg-orange-500/20 text-neon-orange': props.color === 'orange',
  'bg-red-500/20 text-neon-red': props.color === 'red',
}))
</script>