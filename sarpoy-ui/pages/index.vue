<template>
  <div class="container mx-auto px-4 py-16">
    <!-- Hero Section -->
    <div class="text-center mb-16">
      <h1 class="text-5xl md:text-7xl font-bold mb-6">
        <span class="gradient-text">Solve Puzzles.</span>
        <br />
        <span class="text-white">Win SOL.</span>
      </h1>
      <p class="text-xl text-slate-400 max-w-2xl mx-auto mb-8">
        Create and solve cryptographic puzzles on Solana. Each puzzle has a prize pool
        that goes to the first solver. Can you crack the code?
      </p>
      <div class="flex items-center justify-center gap-4">
        <NuxtLink to="/bots" class="btn-primary">
          Explore Puzzles
        </NuxtLink>
        <NuxtLink to="/create" class="btn-secondary">
          Create Puzzle
        </NuxtLink>
      </div>
    </div>

    <!-- Stats Section -->
    <div class="grid grid-cols-1 md:grid-cols-3 gap-6 mb-16">
      <div class="card text-center">
        <div class="text-4xl font-bold gradient-text mb-2">{{ stats.activeBots }}</div>
        <div class="text-slate-400">Active Puzzles</div>
      </div>
      <div class="card text-center">
        <div class="text-4xl font-bold gradient-text mb-2">{{ stats.totalVolume }}</div>
        <div class="text-slate-400">SOL Volume</div>
      </div>
      <div class="card text-center">
        <div class="text-4xl font-bold gradient-text mb-2">{{ stats.puzzlesSolved }}</div>
        <div class="text-slate-400">Puzzles Solved</div>
      </div>
    </div>

    <!-- Puzzle Listings -->
    <div v-if="loading" class="mb-16">
      <div class="flex items-center justify-between mb-6">
        <h2 class="text-2xl font-bold">Loading Puzzles...</h2>
      </div>
      <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
        <div v-for="i in 3" :key="`skeleton-${i}`" class="card animate-pulse">
          <div class="h-6 bg-slate-800 rounded w-1/2 mb-4"></div>
          <div class="h-4 bg-slate-800 rounded w-full mb-2"></div>
          <div class="h-4 bg-slate-800 rounded w-2/3 mb-4"></div>
          <div class="flex justify-between">
            <div class="h-4 bg-slate-800 rounded w-20"></div>
            <div class="h-4 bg-slate-800 rounded w-16"></div>
          </div>
        </div>
      </div>
    </div>

    <template v-else>
      <!-- Demo Bots (shown when no real puzzles exist) -->
      <div v-if="showDemoBots" class="mb-16">
        <div class="flex items-center justify-between mb-6">
          <h2 class="text-2xl font-bold">Try Free Demos</h2>
          <NuxtLink to="/bots" class="text-solana-400 hover:text-solana-300">
            View All Puzzles →
          </NuxtLink>
        </div>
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
            <div class="flex items-start justify-between mb-4">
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
            <p class="text-slate-300 text-sm mb-4 line-clamp-2">{{ bot.description }}</p>
            <div class="flex items-center justify-between">
              <div class="flex items-center gap-2">
                <span class="text-purple-400">🎮</span>
                <span class="font-semibold">No SOL needed</span>
              </div>
              <div class="text-sm text-slate-400">
                Free to play
              </div>
            </div>
          </NuxtLink>
        </div>
      </div>

      <!-- Featured Bots (real prize puzzles) -->
      <div v-else-if="featuredBots.length > 0" class="mb-16">
        <div class="flex items-center justify-between mb-6">
          <h2 class="text-2xl font-bold">Featured Puzzles</h2>
          <NuxtLink to="/bots" class="text-solana-400 hover:text-solana-300">
            View All →
          </NuxtLink>
        </div>
        <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          <NuxtLink
            v-for="bot in featuredBots"
            :key="bot.id"
            :to="`/bots/${bot.id}`"
            class="card group cursor-pointer"
          >
            <div class="flex items-start justify-between mb-4">
              <div>
                <h3 class="text-lg font-bold group-hover:text-solana-400 transition-colors">
                  {{ bot.name }}
                </h3>
                <p class="text-sm text-slate-400">{{ bot.creator.slice(0, 8) }}...</p>
              </div>
              <span v-if="bot.isSolved" class="px-2 py-1 bg-green-500/20 text-green-400 text-xs rounded-full">
                Solved
              </span>
              <span v-else class="px-2 py-1 bg-solana-500/20 text-solana-400 text-xs rounded-full">
                Active
              </span>
            </div>
            <p class="text-slate-300 text-sm mb-4 line-clamp-2">{{ bot.description }}</p>
            <div class="flex items-center justify-between">
              <div class="flex items-center gap-2">
                <span class="text-yellow-400">🏆</span>
                <span class="font-semibold">{{ bot.pot }} SOL</span>
              </div>
              <div class="text-sm text-slate-400">
                {{ bot.messageCount }} messages
              </div>
            </div>
          </NuxtLink>
        </div>
      </div>

      <!-- Empty State -->
      <div v-else class="mb-16 text-center py-12">
        <div class="text-5xl mb-4">🧠</div>
        <h2 class="text-2xl font-bold mb-2">No puzzles yet</h2>
        <p class="text-slate-400 mb-6">Be the first to deploy a puzzle and kick off the prize pool.</p>
        <NuxtLink to="/create" class="btn-primary">
          Create Puzzle
        </NuxtLink>
      </div>
    </template>

    <!-- How It Works -->
    <div>
      <h2 class="text-2xl font-bold text-center mb-8">How It Works</h2>
      <div class="grid grid-cols-1 md:grid-cols-3 gap-8">
        <div class="text-center">
          <div class="w-16 h-16 mx-auto mb-4 rounded-2xl bg-gradient-to-br from-solana-500/20 to-purple-500/20 flex items-center justify-center">
            <span class="text-2xl">1</span>
          </div>
          <h3 class="text-lg font-bold mb-2">Create a Puzzle</h3>
          <p class="text-slate-400">Set up a puzzle with a secret objective and lock up a SOL prize pool.</p>
        </div>
        <div class="text-center">
          <div class="w-16 h-16 mx-auto mb-4 rounded-2xl bg-gradient-to-br from-solana-500/20 to-purple-500/20 flex items-center justify-center">
            <span class="text-2xl">2</span>
          </div>
          <h3 class="text-lg font-bold mb-2">Chat to Solve</h3>
          <p class="text-slate-400">Chat with the puzzle bot. Each message costs SOL, and the price increases with each attempt.</p>
        </div>
        <div class="text-center">
          <div class="w-16 h-16 mx-auto mb-4 rounded-2xl bg-gradient-to-br from-solana-500/20 to-purple-500/20 flex items-center justify-center">
            <span class="text-2xl">3</span>
          </div>
          <h3 class="text-lg font-bold mb-2">Win the Prize</h3>
          <p class="text-slate-400">Figure out the secret objective and submit the correct solution to claim the prize.</p>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import type { Bot } from '~/types/api'

const stats = ref({
  activeBots: 0,
  totalVolume: '0',
  puzzlesSolved: 0
})

const featuredBots = ref<Bot[]>([])
const demoBots = ref<Bot[]>([])
const showDemoBots = ref(false)
const loading = ref(true)

const api = useApi()

const fetchData = async () => {
  try {
    // Fetch stats and featured bots in parallel
    const [statsData, featuredData, demoData] = await Promise.all([
      api.fetchStats(),
      api.fetchFeaturedBots(),
      api.fetchDemoBots()
    ])

    stats.value = {
      activeBots: statsData.activeBots,
      totalVolume: statsData.totalVolume.toLocaleString(),
      puzzlesSolved: statsData.puzzlesSolved
    }

    featuredBots.value = featuredData
    demoBots.value = demoData

    // Show demo bots if no featured bots exist
    showDemoBots.value = featuredBots.value.length === 0 && demoBots.value.length > 0
  } catch (e) {
    console.error('Failed to fetch homepage data:', e)
    // Fetch demo bots as fallback
    try {
      demoBots.value = await api.fetchDemoBots()
      showDemoBots.value = demoBots.value.length > 0
    } catch (demoError) {
      console.error('Failed to fetch demo bots:', demoError)
      // No demo bots available either - page will show empty state
    }
  } finally {
    loading.value = false
  }
}

fetchData()

useHead({
  title: 'Sarpoy - Solana Puzzle Arena'
})
</script>
