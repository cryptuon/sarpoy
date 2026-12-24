// Response shapes match the camelCase aliases emitted by CamelModel in
// sarpoy-api/src/sarpoy_api/schemas/.

export interface Bot {
  id: number
  name: string
  creator: string
  description: string
  pot: number
  messageCount: number
  createdAt: string
  isSolved: boolean
  isHot: boolean
  isFree: boolean
}

export interface Message {
  content: string
  isUser: boolean
  cost: number
}

export interface ChatSession {
  botId: number
  messages: Message[]
  isSolved: boolean
  currentCost: number
}

export interface Stats {
  activeBots: number
  totalVolume: number
  puzzlesSolved: number
}

export interface LeaderboardEntry {
  name: string
  address: string
  earnings: number
  solved: number | null
}

export interface RecentSolve {
  id: number
  botName: string
  solver: string
  prize: number
  timeAgo: string
}

export interface NonceResponse {
  address: string
  nonce: string
  message: string
  expiresIn: number
}

export interface VerifyResponse {
  accessToken: string
  tokenType: string
  expiresIn: number
}
