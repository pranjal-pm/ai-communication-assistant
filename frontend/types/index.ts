export interface Email {
  id: number
  sender_email: string
  sender_name?: string
  subject: string
  body: string
  received_at: string
  priority: 'urgent' | 'high' | 'normal' | 'low'
  sentiment: 'positive' | 'negative' | 'neutral'
  category: string
  confidence_score: number
  ai_response?: string
  status: 'pending' | 'responded' | 'resolved'
  responded_at?: string
  extracted_phone?: string
  extracted_requirements?: string
  extracted_keywords?: string
  is_read: boolean
  is_archived: boolean
  created_at: string
  updated_at: string
}

export interface Analytics {
  total_emails_24h: number
  urgent_emails: number
  responded_emails: number
  pending_emails: number
  sentiment_distribution: {
    positive: number
    negative: number
    neutral: number
  }
  priority_distribution: {
    urgent: number
    high: number
    normal: number
    low: number
  }
  category_distribution: Record<string, number>
  avg_response_time: number
  response_rate: number
  hourly_distribution: Record<string, number>
  top_senders: Array<{
    email: string
    name?: string
    count: number
  }>
  trends: {
    daily_counts: Array<{
      date: string
      count: number
    }>
    trend_direction: 'increasing' | 'decreasing' | 'stable'
  }
  timestamp: string
}

export interface EmailListResponse {
  emails: Email[]
  total: number
}

export interface SendEmailRequest {
  response_text: string
  include_ai_response: boolean
}
