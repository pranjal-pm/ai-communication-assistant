'use client'

import { useState } from 'react'
import { Mail, Clock, AlertCircle, CheckCircle, User, Phone, Tag } from 'lucide-react'
import { Email } from '@/types'
import { format } from 'date-fns'

interface EmailListProps {
  emails: Email[]
  onEmailSelect: (email: Email) => void
  selectedEmail: Email | null
}

export default function EmailList({ emails, onEmailSelect, selectedEmail }: EmailListProps) {
  const [filter, setFilter] = useState<'all' | 'urgent' | 'pending' | 'responded'>('all')
  const [sortBy, setSortBy] = useState<'date' | 'priority' | 'sentiment'>('date')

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

  const getStatusIcon = (status: string) => {
    switch (status) {
      case 'responded':
        return <CheckCircle className="h-4 w-4 text-success-600" />
      case 'pending':
        return <Clock className="h-4 w-4 text-warning-600" />
      default:
        return <Mail className="h-4 w-4 text-gray-400" />
    }
  }

  const filteredEmails = emails.filter(email => {
    switch (filter) {
      case 'urgent':
        return email.priority === 'urgent'
      case 'pending':
        return email.status === 'pending'
      case 'responded':
        return email.status === 'responded'
      default:
        return true
    }
  })

  const sortedEmails = [...filteredEmails].sort((a, b) => {
    switch (sortBy) {
      case 'priority':
        const priorityOrder = { urgent: 4, high: 3, normal: 2, low: 1 }
        return (priorityOrder[b.priority as keyof typeof priorityOrder] || 0) - 
               (priorityOrder[a.priority as keyof typeof priorityOrder] || 0)
      case 'sentiment':
        const sentimentOrder = { negative: 3, neutral: 2, positive: 1 }
        return (sentimentOrder[b.sentiment as keyof typeof sentimentOrder] || 0) - 
               (sentimentOrder[a.sentiment as keyof typeof sentimentOrder] || 0)
      default:
        return new Date(b.received_at).getTime() - new Date(a.received_at).getTime()
    }
  })

  return (
    <div className="space-y-6">
      {/* Filters and Controls */}
      <div className="card">
        <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4">
          <div className="flex flex-wrap gap-2">
            {[
              { key: 'all', label: 'All', count: emails.length },
              { key: 'urgent', label: 'Urgent', count: emails.filter(e => e.priority === 'urgent').length },
              { key: 'pending', label: 'Pending', count: emails.filter(e => e.status === 'pending').length },
              { key: 'responded', label: 'Responded', count: emails.filter(e => e.status === 'responded').length },
            ].map(({ key, label, count }) => (
              <button
                key={key}
                onClick={() => setFilter(key as any)}
                className={`px-3 py-1 rounded-full text-sm font-medium transition-colors ${
                  filter === key
                    ? 'bg-primary-100 text-primary-800'
                    : 'bg-gray-100 text-gray-700 hover:bg-gray-200'
                }`}
              >
                {label} ({count})
              </button>
            ))}
          </div>
          
          <div className="flex items-center gap-2">
            <label className="text-sm font-medium text-gray-700">Sort by:</label>
            <select
              value={sortBy}
              onChange={(e) => setSortBy(e.target.value as any)}
              className="px-3 py-1 border border-gray-300 rounded-md text-sm focus:outline-none focus:ring-2 focus:ring-primary-500"
            >
              <option value="date">Date</option>
              <option value="priority">Priority</option>
              <option value="sentiment">Sentiment</option>
            </select>
          </div>
        </div>
      </div>

      {/* Email List */}
      <div className="space-y-3">
        {sortedEmails.length === 0 ? (
          <div className="card text-center py-12">
            <Mail className="h-12 w-12 text-gray-400 mx-auto mb-4" />
            <h3 className="text-lg font-medium text-gray-900 mb-2">
              No emails found
            </h3>
            <p className="text-gray-500">
              {filter === 'all' 
                ? 'No emails have been received yet.'
                : `No ${filter} emails found.`
              }
            </p>
          </div>
        ) : (
          sortedEmails.map((email) => (
            <div
              key={email.id}
              onClick={() => onEmailSelect(email)}
              className={`card cursor-pointer transition-all duration-200 hover:shadow-md ${
                selectedEmail?.id === email.id
                  ? 'ring-2 ring-primary-500 bg-primary-50'
                  : 'hover:bg-gray-50'
              }`}
            >
              <div className="flex items-start justify-between">
                <div className="flex-1 min-w-0">
                  <div className="flex items-center gap-2 mb-2">
                    {getStatusIcon(email.status)}
                    <span className="font-medium text-gray-900 truncate">
                      {email.sender_name || email.sender_email}
                    </span>
                    <span className={`${getPriorityBadge(email.priority)}`}>
                      {email.priority}
                    </span>
                    <span className={`${getSentimentBadge(email.sentiment)}`}>
                      {email.sentiment}
                    </span>
                  </div>
                  
                  <h3 className="text-sm font-medium text-gray-900 mb-1 truncate">
                    {email.subject}
                  </h3>
                  
                  <p className="text-sm text-gray-600 mb-2 line-clamp-2">
                    {email.body.substring(0, 150)}...
                  </p>
                  
                  <div className="flex items-center gap-4 text-xs text-gray-500">
                    <div className="flex items-center gap-1">
                      <Clock className="h-3 w-3" />
                      {format(new Date(email.received_at), 'MMM d, h:mm a')}
                    </div>
                    
                    {email.extracted_phone && (
                      <div className="flex items-center gap-1">
                        <Phone className="h-3 w-3" />
                        Phone provided
                      </div>
                    )}
                    
                    {email.category && (
                      <div className="flex items-center gap-1">
                        <Tag className="h-3 w-3" />
                        {email.category}
                      </div>
                    )}
                  </div>
                </div>
                
                <div className="ml-4 flex-shrink-0">
                  {email.ai_response && (
                    <div className="text-xs text-success-600 font-medium">
                      AI Response Ready
                    </div>
                  )}
                </div>
              </div>
            </div>
          ))
        )}
      </div>
    </div>
  )
}
