import type {
  Bot,
  ChatSession,
  LeaderboardEntry,
  NonceResponse,
  RecentSolve,
  Stats,
  VerifyResponse
} from '~/types/api'

const config = useRuntimeConfig()

export function useApi() {
  const baseUrl = config.public.apiBase

  // Stats
  const fetchStats = async (): Promise<Stats> => {
    const response = await fetch(`${baseUrl}/api/v1/bots/stats`)
    if (!response.ok) throw new Error('Failed to fetch stats')
    return (await response.json()) as Stats
  }

  const fetchFeaturedBots = async (): Promise<Bot[]> => {
    const response = await fetch(`${baseUrl}/api/v1/bots/featured`)
    if (!response.ok) throw new Error('Failed to fetch featured bots')
    return (await response.json()) as Bot[]
  }

  const fetchDemoBots = async (): Promise<Bot[]> => {
    const response = await fetch(`${baseUrl}/api/v1/bots/demo`)
    if (!response.ok) throw new Error('Failed to fetch demo bots')
    return (await response.json()) as Bot[]
  }

  // Bots
  const fetchBots = async (params?: { search?: string; showSolved?: boolean }): Promise<Bot[]> => {
    const query = new URLSearchParams()
    if (params?.search) query.set('search', params.search)
    if (params?.showSolved) query.set('show_solved', 'true')

    const response = await fetch(`${baseUrl}/api/v1/bots?${query}`)
    if (!response.ok) throw new Error('Failed to fetch bots')
    return (await response.json()) as Bot[]
  }

  const fetchBot = async (botId: number): Promise<Bot> => {
    const response = await fetch(`${baseUrl}/api/v1/bots/${botId}`)
    if (!response.ok) throw new Error('Bot not found')
    return (await response.json()) as Bot
  }

  const createBot = async (data: {
    name: string
    description: string
    objective: string
    initial_pot: number
    creator_pubkey: string
  }): Promise<Bot> => {
    const response = await fetch(`${baseUrl}/api/v1/bots`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(data)
    })
    if (!response.ok) throw new Error('Failed to create bot')
    return (await response.json()) as Bot
  }

  // Chat
  const getChat = async (botId: number): Promise<ChatSession> => {
    const response = await fetch(`${baseUrl}/api/v1/chats/${botId}`, { credentials: 'include' })
    if (!response.ok) throw new Error('Chat not found')
    return (await response.json()) as ChatSession
  }

  const sendMessage = async (botId: number, content: string, signature?: string): Promise<ChatSession> => {
    const response = await fetch(`${baseUrl}/api/v1/chats/${botId}/messages`, {
      method: 'POST',
      credentials: 'include',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ content, transaction_signature: signature })
    })
    if (!response.ok) throw new Error('Failed to send message')
    return (await response.json()) as ChatSession
  }

  const submitSolution = async (botId: number, solution: string, solverAddress: string, isCorrect: boolean): Promise<ChatSession> => {
    const response = await fetch(`${baseUrl}/api/v1/chats/${botId}/submit-solution`, {
      method: 'POST',
      credentials: 'include',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ solution, solver_address: solverAddress, is_correct: isCorrect })
    })
    if (!response.ok) throw new Error('Failed to submit solution')
    return (await response.json()) as ChatSession
  }

  // Leaderboard
  const fetchLeaderboard = async (type: 'creators' | 'solvers'): Promise<LeaderboardEntry[]> => {
    const response = await fetch(`${baseUrl}/api/v1/leaderboard/${type}`)
    if (!response.ok) throw new Error('Failed to fetch leaderboard')
    return (await response.json()) as LeaderboardEntry[]
  }

  const fetchRecentSolves = async (limit = 10): Promise<RecentSolve[]> => {
    const response = await fetch(`${baseUrl}/api/v1/leaderboard/recent-solves?limit=${limit}`)
    if (!response.ok) throw new Error('Failed to fetch recent solves')
    return (await response.json()) as RecentSolve[]
  }

  // Auth
  const getNonce = async (address: string): Promise<NonceResponse> => {
    const response = await fetch(`${baseUrl}/api/v1/wallet/auth/nonce/${address}`)
    if (!response.ok) throw new Error('Failed to get nonce')
    return (await response.json()) as NonceResponse
  }

  const verifySignature = async (address: string, signature: string): Promise<VerifyResponse> => {
    const response = await fetch(`${baseUrl}/api/v1/wallet/auth/verify`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ address, signature })
    })
    if (!response.ok) throw new Error('Failed to verify signature')
    return (await response.json()) as VerifyResponse
  }

  return {
    fetchStats,
    fetchFeaturedBots,
    fetchDemoBots,
    fetchBots,
    fetchBot,
    createBot,
    getChat,
    sendMessage,
    submitSolution,
    fetchLeaderboard,
    fetchRecentSolves,
    getNonce,
    verifySignature
  }
}
