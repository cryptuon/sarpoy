<template>
  <div class="container mx-auto px-4 py-8">
    <!-- Header -->
    <div class="flex flex-col md:flex-row md:items-center justify-between gap-4 mb-8">
      <div>
        <h1 class="text-3xl font-bold mb-2">Explore Puzzles</h1>
        <p class="text-slate-400">Find and solve puzzles to win SOL prizes</p>
      </div>

      <!-- Filters -->
      <div class="flex items-center gap-4">
        <div class="relative">
          <input
            v-model="search"
            type="text"
            placeholder="Search puzzles..."
            class="input-field pl-10 w-64"
            @input="debouncedSearch"
          />
          <svg class="w-5 h-5 absolute left-3 top-1/2 -translate-y-1/2 text-slate-500" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z" />
          </svg>
        </div>

        <select v-model="sortBy" class="input-field w-40">
          <option value="newest">Newest</option>
          <option value="pot-size">Pot Size</option>
          <option value="popularity">Most Active</option>
        </select>
      </div>
    </div>

    <!-- Loading State -->
    <div v-if="loading" class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
      <div v-for="i in 6" :key="i" class="card animate-pulse">
        <div class="h-6 bg-slate-800 rounded w-1/2 mb-4"></div>
        <div class="h-4 bg-slate-800 rounded w-full mb-2"></div>
        <div class="h-4 bg-slate-800 rounded w-2/3 mb-4"></div>
        <div class="flex justify-between">
          <div class="h-4 bg-slate-800 rounded w-20"></div>
          <div class="h-4 bg-slate-800 rounded w-16"></div>
        </div>
      </div>
    </div>

    <!-- Demo Bots Section (shown when no prize bots exist) -->
    <div v-else-if="showDemoBots" class="mb-8">
      <div class="bg-gradient-to-r from-purple-500/10 to-solana-500/10 border border-purple-500/20 rounded-2xl p-6 mb-6">
        <p class="text-purple-300 text-center">
          No prize puzzles yet? Try these free demo puzzles to see how it works!
        </p>
      </div>
      <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
        <NuxtLink
          v-for="bot in demoBots"
          :key="bot.id"
          :to="`/bots/${bot.id}`"
          class="card group cursor-pointer border-purple-500/30 hover:border-purple-500/50"
        >
          <div class="flex items-start justify-between mb-3">
            <div>
              <h3 class="text-lg font-bold group-hover:text-purple-400 transition-colors">
                {{ bot.name }}
              </h3>
              <p class="text-sm text-slate-400">Demo Bot</p>
            </div>
            <span class="px-2 py-1 bg-purple-500/20 text-purple-400 text-xs rounded-full">
              FREE
            </span>
          </div>

          <p class="text-slate-400 text-sm mb-4 line-clamp-2">{{ bot.description }}</p>

          <div class="flex items-center justify-between text-sm">
            <div class="flex items-center gap-1">
              <span class="text-purple-400">🎮</span>
              <span class="font-semibold">No SOL needed</span>
            </div>
            <div class="text-slate-400">
              Free to play
            </div>
          </div>

          <div class="mt-3 pt-3 border-t border-slate-800 flex items-center justify-between text-xs text-slate-500">
            <span>{{ formatDate(bot.createdAt) }}</span>
            <span>Demo</span>
          </div>
        </NuxtLink>
      </div>
    </div>

    <!-- Empty State -->
    <div v-else-if="bots.length === 0" class="text-center py-16">
      <div class="text-6xl mb-4">🧩</div>
      <h2 class="text-2xl font-bold mb-2">No puzzles found</h2>
      <p class="text-slate-400 mb-6">Be the first to create a puzzle!</p>
      <NuxtLink to="/create" class="btn-primary">
        Create Puzzle
      </NuxtLink>
    </div>

    <!-- Bot Grid -->
    <div v-else class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
      <NuxtLink
        v-for="bot in bots"
        :key="bot.id"
        :to="`/bots/${bot.id}`"
        class="card group hover:border-solana-500/30"
      >
        <div class="flex items-start justify-between mb-3">
          <h3 class="text-lg font-bold group-hover:text-solana-400 transition-colors">
            {{ bot.name }}
          </h3>
          <span
            :class="bot.isSolved
              ? 'bg-green-500/20 text-green-400'
              : 'bg-solana-500/20 text-solana-400'"
            class="px-2 py-1 text-xs rounded-full"
          >
            {{ bot.isSolved ? 'Solved' : 'Active' }}
          </span>
        </div>

        <p class="text-slate-400 text-sm mb-4 line-clamp-2">{{ bot.description }}</p>

        <div class="flex items-center justify-between text-sm">
          <div class="flex items-center gap-1">
            <span class="text-yellow-400">🏆</span>
            <span class="font-semibold">{{ bot.pot }} SOL</span>
          </div>
          <div class="text-slate-400">
            {{ bot.messageCount }} messages
          </div>
        </div>

        <div class="mt-3 pt-3 border-t border-slate-800 flex items-center justify-between text-xs text-slate-500">
          <span>{{ formatDate(bot.createdAt) }}</span>
          <span>{{ bot.creator.slice(0, 8) }}...</span>
        </div>
      </NuxtLink>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, watch } from 'vue'
import type { Bot } from '~/types/api'

// State
const search = ref('')
const sortBy = ref('newest')
const loading = ref(true)
const bots = ref<Bot[]>([])
const demoBots = ref<Bot[]>([])
const showDemoBots = ref(false)

// API
const api = useApi()

// Methods
const formatDate = (dateStr: string) => {
  return new Date(dateStr).toLocaleDateString('en-US', {
    month: 'short',
    day: 'numeric'
  })
}

const fetchBots = async () => {
  loading.value = true
  try {
    const [prizeBots, demoData] = await Promise.all([
      api.fetchBots({ search: search.value, showSolved: true }),
      api.fetchDemoBots()
    ])

    bots.value = prizeBots
    demoBots.value = demoData

    applySort()

    // Show demo bots if no prize bots exist but demos do
    showDemoBots.value = bots.value.length === 0 && demoBots.value.length > 0
  } catch (e) {
    console.error('Failed to fetch bots:', e)
    // Try to fetch demo bots as fallback
    try {
      demoBots.value = await api.fetchDemoBots()
      showDemoBots.value = true
    } catch (demoError) {
      console.error('Failed to fetch demo bots:', demoError)
      showDemoBots.value = false
    }
  } finally {
    loading.value = false
  }
}

// Debounced search
let searchTimeout: any = null
const debouncedSearch = () => {
  clearTimeout(searchTimeout)
  searchTimeout = setTimeout(fetchBots, 300)
}

const applySort = () => {
  const sort = sortBy.value
  const sorted = [...bots.value]

  const getTime = (value?: string) => (value ? new Date(value).getTime() : 0)

  switch (sort) {
    case 'pot-size':
      sorted.sort((a, b) => (b.pot ?? 0) - (a.pot ?? 0))
      break
    case 'popularity':
      sorted.sort((a, b) => (b.messageCount ?? 0) - (a.messageCount ?? 0))
      break
    default:
      sorted.sort((a, b) => getTime(b.createdAt) - getTime(a.createdAt))
  }

  bots.value = sorted
}

watch(sortBy, applySort)

// Fetch on load
fetchBots()

useHead({
  title: 'Explore Puzzles - Sarpoy'
})
</script>
