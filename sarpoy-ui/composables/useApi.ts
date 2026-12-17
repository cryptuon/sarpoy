const config = useRuntimeConfig()

export function useApi() {
  const baseUrl = config.public.apiBase

  // Stats
  const fetchStats = async () => {
    const response = await fetch(`${baseUrl}/api/v1/bots/stats`)
    if (!response.ok) throw new Error('Failed to fetch stats')
    return response.json()
  }

  const fetchFeaturedBots = async () => {
    const response = await fetch(`${baseUrl}/api/v1/bots/featured`)
    if (!response.ok) throw new Error('Failed to fetch featured bots')
    return response.json()
  }

  const fetchDemoBots = async () => {
    const response = await fetch(`${baseUrl}/api/v1/bots/demo`)
    if (!response.ok) throw new Error('Failed to fetch demo bots')
    return response.json()
  }

  // Bots
  const fetchBots = async (params?: { search?: string; showSolved?: boolean }) => {
    const query = new URLSearchParams()
    if (params?.search) query.set('search', params.search)
    if (params?.showSolved) query.set('show_solved', 'true')

    const response = await fetch(`${baseUrl}/api/v1/bots?${query}`)
    if (!response.ok) throw new Error('Failed to fetch bots')
    return response.json()
  }

  const fetchBot = async (botId: number) => {
    const response = await fetch(`${baseUrl}/api/v1/bots/${botId}`)
    if (!response.ok) throw new Error('Bot not found')
    return response.json()
  }

  const createBot = async (data: {
    name: string
    description: string
    objective: string
    initial_pot: number
    creator_pubkey: string
  }) => {
    const response = await fetch(`${baseUrl}/api/v1/bots`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(data)
    })
    if (!response.ok) throw new Error('Failed to create bot')
    return response.json()
  }

  // Chat
  const getChat = async (botId: number) => {
    const response = await fetch(`${baseUrl}/api/v1/chats/${botId}`, { credentials: 'include' })
    if (!response.ok) throw new Error('Chat not found')
    return response.json()
  }

  const sendMessage = async (botId: number, content: string, signature?: string) => {
    const response = await fetch(`${baseUrl}/api/v1/chats/${botId}/messages`, {
      method: 'POST',
      credentials: 'include',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ content, transaction_signature: signature })
    })
    if (!response.ok) throw new Error('Failed to send message')
    return response.json()
  }

  const submitSolution = async (botId: number, solution: string, solverAddress: string, isCorrect: boolean) => {
    const response = await fetch(`${baseUrl}/api/v1/chats/${botId}/submit-solution`, {
      method: 'POST',
      credentials: 'include',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ solution, solver_address: solverAddress, is_correct: isCorrect })
    })
    if (!response.ok) throw new Error('Failed to submit solution')
    return response.json()
  }

  // Leaderboard
  const fetchLeaderboard = async (type: 'creators' | 'solvers') => {
    const response = await fetch(`${baseUrl}/api/v1/leaderboard/${type}`)
    if (!response.ok) throw new Error('Failed to fetch leaderboard')
    return response.json()
  }

  const fetchRecentSolves = async (limit = 10) => {
    const response = await fetch(`${baseUrl}/api/v1/leaderboard/recent-solves?limit=${limit}`)
    if (!response.ok) throw new Error('Failed to fetch recent solves')
    return response.json()
  }

  // Auth
  const getNonce = async (address: string) => {
    const response = await fetch(`${baseUrl}/api/v1/wallet/auth/nonce/${address}`)
    if (!response.ok) throw new Error('Failed to get nonce')
    return response.json()
  }

  const verifySignature = async (address: string, signature: string) => {
    const response = await fetch(`${baseUrl}/api/v1/wallet/auth/verify`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ address, signature })
    })
    if (!response.ok) throw new Error('Failed to verify signature')
    return response.json()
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
