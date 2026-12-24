<template>
  <div class="container mx-auto px-4 py-8">
    <div v-if="loading" class="flex items-center justify-center py-16">
      <div class="animate-spin rounded-full h-12 w-12 border-t-2 border-b-2 border-solana-500"></div>
    </div>

    <div v-else-if="!bot" class="text-center py-16">
      <h2 class="text-2xl font-bold mb-2">Bot not found</h2>
      <NuxtLink to="/bots" class="text-solana-400 hover:text-solana-300">
        ← Back to puzzles
      </NuxtLink>
    </div>

    <div v-else class="grid grid-cols-1 lg:grid-cols-3 gap-8">
      <!-- Left: Bot Info -->
      <div class="lg:col-span-1">
        <div class="card mb-6">
          <div class="flex items-start justify-between mb-2">
            <h1 class="text-2xl font-bold">{{ bot.name }}</h1>
            <span
              v-if="bot.isFree"
              class="px-2 py-1 bg-purple-500/20 text-purple-400 text-xs rounded-full"
            >
              FREE DEMO
            </span>
          </div>
          <span
            :class="bot.isSolved ? 'bg-green-500/20 text-green-400' : 'bg-solana-500/20 text-solana-400'"
            class="inline-block px-3 py-1 text-sm rounded-full mb-4"
          >
            {{ bot.isSolved ? '✓ Solved' : '○ Active' }}
          </span>

          <p class="text-slate-300 mb-4">{{ bot.description }}</p>

          <div class="space-y-3">
            <div class="flex items-center justify-between py-2 border-b border-slate-800">
              <span class="text-slate-400">Prize Pool</span>
              <span v-if="bot.isFree" class="font-semibold text-purple-400">🎮 Free Demo</span>
              <span v-else class="font-semibold text-yellow-400">🏆 {{ bot.pot }} SOL</span>
            </div>
            <div class="flex items-center justify-between py-2 border-b border-slate-800">
              <span class="text-slate-400">Messages</span>
              <span>{{ bot.messageCount }}</span>
            </div>
            <div class="flex items-center justify-between py-2 border-b border-slate-800">
              <span class="text-slate-400">Created</span>
              <span>{{ formatDate(bot.createdAt) }}</span>
            </div>
            <div class="flex items-center justify-between py-2">
              <span class="text-slate-400">Creator</span>
              <span class="font-mono text-sm">{{ bot.creator.slice(0, 8) }}...</span>
            </div>
          </div>
        </div>

        <!-- Objective Hint -->
        <div class="card">
          <h3 class="font-bold mb-2">🎯 Objective</h3>
          <p class="text-slate-400 text-sm">
            {{ bot.isFree ? 'Chat with the bot and figure out the answer. Submit your solution when you think you\'ve got it!' : 'Figure out the secret objective through conversation. The bot will guide you with hints!' }}
          </p>
        </div>
      </div>

      <!-- Right: Chat -->
      <div class="lg:col-span-2">
        <div class="card h-[600px] flex flex-col">
          <!-- Chat Header -->
          <div class="flex items-center justify-between pb-4 border-b border-slate-800">
            <div class="flex items-center gap-3">
              <div
                class="w-10 h-10 rounded-full flex items-center justify-center"
                :class="bot.isFree ? 'bg-gradient-to-br from-purple-500 to-pink-500' : 'bg-gradient-to-br from-solana-500 to-purple-500'"
              >
                <span class="font-bold">🤖</span>
              </div>
              <div>
                <h3 class="font-bold">{{ bot.name }}</h3>
                <p class="text-sm text-slate-400">
                  <span v-if="bot.isFree" class="text-purple-400">No cost - Free demo!</span>
                  <span v-else>Cost: <span class="text-solana-400">{{ currentCost }} SOL</span></span>
                </p>
              </div>
            </div>
            <button
              v-if="isCreator && !bot.isFree"
              @click="showSubmitModal = true"
              class="btn-primary text-sm"
            >
              Submit Solution
            </button>
          </div>

          <!-- Messages -->
          <div ref="messagesContainer" class="flex-1 overflow-y-auto py-4 space-y-4">
            <div
              v-for="(msg, i) in messages"
              :key="i"
              :class="msg.isUser ? 'flex justify-end' : 'flex justify-start'"
            >
              <div :class="msg.isUser ? 'chat-bubble-user' : 'chat-bubble-bot'">
                <p>{{ msg.content }}</p>
                <p v-if="msg.cost > 0" class="text-xs opacity-70 mt-1">
                  💰 {{ msg.cost }} SOL
                </p>
              </div>
            </div>

            <!-- Typing indicator -->
            <div v-if="isTyping" class="flex justify-start">
              <div class="chat-bubble-bot">
                <span class="flex gap-1">
                  <span class="w-2 h-2 bg-slate-500 rounded-full animate-bounce" style="animation-delay: 0ms"></span>
                  <span class="w-2 h-2 bg-slate-500 rounded-full animate-bounce" style="animation-delay: 150ms"></span>
                  <span class="w-2 h-2 bg-slate-500 rounded-full animate-bounce" style="animation-delay: 300ms"></span>
                </span>
              </div>
            </div>
          </div>

          <!-- Input -->
          <div class="pt-4 border-t border-slate-800">
            <form @submit.prevent="handleSendMessage" class="flex gap-3">
              <input
                v-model="messageInput"
                type="text"
                placeholder="Type your message..."
                class="input-field flex-1"
                :disabled="sending || bot.isSolved"
              />
              <button
                type="submit"
                class="btn-primary flex items-center gap-2"
                :disabled="!messageInput.trim() || sending || bot.isSolved"
              >
                <svg v-if="sending" class="w-5 h-5 animate-spin" fill="none" viewBox="0 0 24 24">
                  <circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4"></circle>
                  <path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4z"></path>
                </svg>
                <span v-else>Send</span>
              </button>
            </form>
            <p v-if="bot.isFree" class="text-xs text-purple-400 mt-2">
              🎮 This is a free demo puzzle. Messages are free and the bot will guide you with hints!
            </p>
            <p v-else class="text-xs text-slate-500 mt-2">
              💡 Each message costs {{ currentCost }} SOL. The cost increases with each message!
            </p>
          </div>
        </div>
      </div>
    </div>

    <!-- Submit Solution Modal (prize bots only) -->
    <div v-if="showSubmitModal" class="fixed inset-0 bg-black/50 flex items-center justify-center z-50">
      <div class="glass rounded-2xl p-6 w-full max-w-md mx-4">
        <h3 class="text-xl font-bold mb-4">Submit Solution</h3>
        <p class="text-slate-400 text-sm mb-4">
          Only the creator can verify solutions. Enter the solver's address, include their submitted answer,
          and mark whether it is correct.
        </p>
        <input
          v-model="solutionAddress"
          type="text"
          placeholder="Solver's wallet address"
          class="input-field mb-4"
        />
        <textarea
          v-model="solutionText"
          placeholder="Paste the solver's answer here..."
          class="input-field h-28 resize-none mb-4"
        />
        <div class="flex gap-3 mb-6">
          <button
            @click="submitSolution(true)"
            class="btn-primary flex-1"
            :disabled="!canSubmitSolution"
          >
            ✓ Correct!
          </button>
          <button
            @click="submitSolution(false)"
            class="btn-secondary flex-1"
            :disabled="!canSubmitSolution"
          >
            ✗ Wrong
          </button>
        </div>
        <button @click="showSubmitModal = false" class="text-slate-400 hover:text-white w-full">
          Cancel
        </button>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted, nextTick, watch, computed } from 'vue'
import type { Bot, Message } from '~/types/api'

// State
const route = useRoute()
const botId = Number(route.params.id)
const loading = ref(true)
const bot = ref<Bot | null>(null)
const messages = ref<Message[]>([])
const messageInput = ref('')
const currentCost = ref(0.01)
const sending = ref(false)
const isTyping = ref(false)
const showSubmitModal = ref(false)
const solutionAddress = ref('')
const solutionText = ref('')
const messagesContainer = ref<HTMLElement | null>(null)

// API
const api = useApi()
const solana = useSolana()

// Check if current user is creator
const isCreator = computed(() => {
  return solana.publicKey.value?.toString() === bot.value?.creator
})

// Scroll to bottom
const scrollToBottom = async () => {
  await nextTick()
  if (messagesContainer.value) {
    messagesContainer.value.scrollTop = messagesContainer.value.scrollHeight
  }
}

// Fetch bot data
const fetchBot = async () => {
  loading.value = true
  try {
    bot.value = await api.fetchBot(botId)
  } catch (e) {
    console.error('Failed to fetch bot:', e)
    bot.value = null
  }

  // Load chat
  try {
    const chat = await api.getChat(botId)
    messages.value = chat.messages
    currentCost.value = chat.currentCost
  } catch (e) {
    console.error('Failed to fetch chat:', e)
  }

  await scrollToBottom()
  loading.value = false
}

// Send message
const handleSendMessage = async () => {
  if (!messageInput.value.trim() || sending.value || !bot.value) return

  const content = messageInput.value
  messageInput.value = ''
  sending.value = true

  // Add user message immediately
  messages.value.push({
    content,
    isUser: true,
    cost: bot.value.isFree ? 0 : currentCost.value
  })
  await scrollToBottom()

  // Call API to send message
  try {
    const chat = await api.sendMessage(botId, content)

    // Update messages and cost from response
    messages.value = chat.messages
    currentCost.value = chat.currentCost

    await scrollToBottom()
  } catch (e) {
    console.error('Failed to send message:', e)
  } finally {
    sending.value = false
  }
}

// Submit solution (creator only)
const submitSolution = async (isCorrect: boolean) => {
  if (!canSubmitSolution.value) return

  try {
    const solverAddress = solutionAddress.value.trim()
    const solverAnswer = solutionText.value.trim()

    await api.submitSolution(botId, solverAnswer, solverAddress, isCorrect)
    showSubmitModal.value = false

    // Update bot status
    if (bot.value) {
      bot.value.isSolved = isCorrect
    }

    messages.value.push({
      content: isCorrect
        ? `🎉 Correct! The solution from ${solverAddress} has been verified and the prize transferred!`
        : `✗ ${solverAddress}'s answer wasn't quite right. Keep trying!`,
      isUser: false,
      cost: 0
    })
    solutionAddress.value = ''
    solutionText.value = ''
    await scrollToBottom()
  } catch (e) {
    console.error('Failed to submit solution:', e)
  }
}

const canSubmitSolution = computed(() => {
  return solutionAddress.value.trim().length > 0 && solutionText.value.trim().length > 0
})

const formatDate = (dateStr: string) => {
  return new Date(dateStr).toLocaleDateString('en-US', {
    month: 'short',
    day: 'numeric',
    hour: '2-digit',
    minute: '2-digit'
  })
}

onMounted(fetchBot)

useHead({
  title: computed(() => bot.value?.name ? `${bot.value.name} - Sarpoy` : 'Puzzle - Sarpoy')
})
</script>
