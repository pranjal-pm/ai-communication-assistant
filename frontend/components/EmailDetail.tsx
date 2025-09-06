'use client'

import { useState } from 'react'
import { 
  Mail, 
  Clock, 
  User, 
  Phone, 
  Tag, 
  AlertCircle, 
  CheckCircle, 
  Send,
  Bot,
  Edit3
} from 'lucide-react'
import { Email } from '@/types'
import { format } from 'date-fns'
import toast from 'react-hot-toast'

interface EmailDetailProps {
  email: Email
  onResponse: (emailId: number, responseText: string, includeAI: boolean) => void
}

export default function EmailDetail({ email, onResponse }: EmailDetailProps) {
  const [responseText, setResponseText] = useState('')
  const [includeAI, setIncludeAI] = useState(true)
  const [isSending, setIsSending] = useState(false)
  const [showResponseForm, setShowResponseForm] = useState(false)

  const getPriorityBadge = (priority: string) => {
    const styles = {
      urgent: 'badge badge-urgent',
      high: 'badge badge-high',
      normal: 'badge badge-normal',
      low: 'badge badge-low'
    }
    return styles[priority as keyof typeof styles] || styles.normal
  }

  const getSentimentBadge = (sentiment: string) => {
    const styles = {
      positive: 'badge badge-positive',
      negative: 'badge badge-negative',
      neutral: 'badge badge-neutral'
    }
    return styles[sentiment as keyof typeof styles] || styles.neutral
  }

  const handleSendResponse = async () => {
    if (!responseText.trim()) {
      toast.error('Please enter a response message')
      return
    }

    setIsSending(true)
    try {
      await onResponse(email.id, responseText, includeAI)
      toast.success('Response sent successfully!')
      setResponseText('')
      setShowResponseForm(false)
    } catch (error) {
      toast.error('Failed to send response')
    } finally {
      setIsSending(false)
    }
  }

  const handleUseAIResponse = () => {
    if (email.ai_response) {
      setResponseText(email.ai_response)
      setIncludeAI(false)
      setShowResponseForm(true)
    }
  }

  return (
    <div className="space-y-6">
      {/* Email Header */}
      <div className="card">
        <div className="flex items-start justify-between mb-4">
          <div className="flex items-center gap-2">
            <User className="h-5 w-5 text-gray-400" />
            <div>
              <h3 className="font-medium text-gray-900">
                {email.sender_name || 'Unknown Sender'}
              </h3>
              <p className="text-sm text-gray-500">{email.sender_email}</p>
            </div>
          </div>
          
          <div className="flex items-center gap-2">
            <span className={`${getPriorityBadge(email.priority)}`}>
              {email.priority}
            </span>
            <span className={`${getSentimentBadge(email.sentiment)}`}>
              {email.sentiment}
            </span>
          </div>
        </div>

        <div className="flex items-center gap-4 text-sm text-gray-500 mb-4">
          <div className="flex items-center gap-1">
            <Clock className="h-4 w-4" />
            {format(new Date(email.received_at), 'MMM d, yyyy h:mm a')}
          </div>
          
          {email.extracted_phone && (
            <div className="flex items-center gap-1">
              <Phone className="h-4 w-4" />
              {email.extracted_phone}
            </div>
          )}
          
          {email.category && (
            <div className="flex items-center gap-1">
              <Tag className="h-4 w-4" />
              {email.category}
            </div>
          )}
        </div>

        <h2 className="text-lg font-semibold text-gray-900 mb-3">
          {email.subject}
        </h2>

        <div className="prose max-w-none">
          <p className="text-gray-700 whitespace-pre-wrap">
            {email.body}
          </p>
        </div>
      </div>

      {/* Extracted Information */}
      {(email.extracted_requirements || email.extracted_keywords) && (
        <div className="card">
          <h3 className="font-medium text-gray-900 mb-3">Extracted Information</h3>
          
          {email.extracted_requirements && (
            <div className="mb-3">
              <h4 className="text-sm font-medium text-gray-700 mb-1">Requirements:</h4>
              <p className="text-sm text-gray-600">{email.extracted_requirements}</p>
            </div>
          )}
          
          {email.extracted_keywords && (
            <div>
              <h4 className="text-sm font-medium text-gray-700 mb-1">Keywords:</h4>
              <div className="flex flex-wrap gap-1">
                {email.extracted_keywords.split(', ').map((keyword, index) => (
                  <span
                    key={index}
                    className="px-2 py-1 bg-gray-100 text-gray-700 text-xs rounded-full"
                  >
                    {keyword}
                  </span>
                ))}
              </div>
            </div>
          )}
        </div>
      )}

      {/* AI Response */}
      {email.ai_response && (
        <div className="card">
          <div className="flex items-center gap-2 mb-3">
            <Bot className="h-5 w-5 text-primary-600" />
            <h3 className="font-medium text-gray-900">AI Generated Response</h3>
          </div>
          
          <div className="bg-gray-50 rounded-lg p-4 mb-4">
            <p className="text-gray-700 whitespace-pre-wrap">
              {email.ai_response}
            </p>
          </div>
          
          <button
            onClick={handleUseAIResponse}
            className="btn btn-primary flex items-center gap-2"
          >
            <Edit3 className="h-4 w-4" />
            Use AI Response
          </button>
        </div>
      )}

      {/* Response Form */}
      {showResponseForm ? (
        <div className="card">
          <h3 className="font-medium text-gray-900 mb-3">Send Response</h3>
          
          <div className="mb-4">
            <label className="block text-sm font-medium text-gray-700 mb-2">
              Response Message
            </label>
            <textarea
              value={responseText}
              onChange={(e) => setResponseText(e.target.value)}
              rows={6}
              className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-primary-500"
              placeholder="Type your response here..."
            />
          </div>
          
          <div className="flex items-center gap-2 mb-4">
            <input
              type="checkbox"
              id="includeAI"
              checked={includeAI}
              onChange={(e) => setIncludeAI(e.target.checked)}
              className="h-4 w-4 text-primary-600 focus:ring-primary-500 border-gray-300 rounded"
            />
            <label htmlFor="includeAI" className="text-sm text-gray-700">
              Include AI response in the email
            </label>
          </div>
          
          <div className="flex gap-2">
            <button
              onClick={handleSendResponse}
              disabled={isSending}
              className="btn btn-primary flex items-center gap-2"
            >
              <Send className="h-4 w-4" />
              {isSending ? 'Sending...' : 'Send Response'}
            </button>
            
            <button
              onClick={() => setShowResponseForm(false)}
              className="btn btn-secondary"
            >
              Cancel
            </button>
          </div>
        </div>
      ) : (
        <div className="card">
          <div className="flex items-center justify-between">
            <div>
              <h3 className="font-medium text-gray-900">Response Actions</h3>
              <p className="text-sm text-gray-500">
                {email.status === 'responded' 
                  ? 'This email has been responded to'
                  : 'Send a response to this email'
                }
              </p>
            </div>
            
            {email.status !== 'responded' && (
              <button
                onClick={() => setShowResponseForm(true)}
                className="btn btn-primary flex items-center gap-2"
              >
                <Send className="h-4 w-4" />
                Respond
              </button>
            )}
          </div>
          
          {email.status === 'responded' && email.responded_at && (
            <div className="mt-3 flex items-center gap-2 text-sm text-success-600">
              <CheckCircle className="h-4 w-4" />
              Responded on {format(new Date(email.responded_at), 'MMM d, h:mm a')}
            </div>
          )}
        </div>
      )}
    </div>
  )
}
