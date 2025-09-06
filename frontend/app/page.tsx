'use client'

import { useState, useEffect } from 'react'
import { Mail, BarChart3, Clock, CheckCircle, AlertCircle, Users, TrendingUp } from 'lucide-react'
import EmailList from '@/components/EmailList'
import AnalyticsDashboard from '@/components/AnalyticsDashboard'
import EmailDetail from '@/components/EmailDetail'
import { Email, Analytics } from '@/types'

export default function Home() {
  const [activeTab, setActiveTab] = useState<'emails' | 'analytics'>('emails')
  const [selectedEmail, setSelectedEmail] = useState<Email | null>(null)
  const [emails, setEmails] = useState<Email[]>([])
  const [analytics, setAnalytics] = useState<Analytics | null>(null)
  const [loading, setLoading] = useState(true)
  const [refreshing, setRefreshing] = useState(false)

  const fetchEmails = async () => {
    try {
      const response = await fetch(`${process.env.NEXT_PUBLIC_API_URL}/emails`)
      const data = await response.json()
      setEmails(data.emails || [])
    } catch (error) {
      console.error('Error fetching emails:', error)
    }
  }

  const fetchAnalytics = async () => {
    try {
      const response = await fetch(`${process.env.NEXT_PUBLIC_API_URL}/analytics`)
      const data = await response.json()
      setAnalytics(data)
    } catch (error) {
      console.error('Error fetching analytics:', error)
    }
  }

  const refreshData = async () => {
    setRefreshing(true)
    try {
      await Promise.all([fetchEmails(), fetchAnalytics()])
    } finally {
      setRefreshing(false)
    }
  }

  useEffect(() => {
    const loadData = async () => {
      setLoading(true)
      await Promise.all([fetchEmails(), fetchAnalytics()])
      setLoading(false)
    }
    loadData()

    // Refresh data every 5 minutes
    const interval = setInterval(refreshData, 300000)
    return () => clearInterval(interval)
  }, [])

  const handleEmailSelect = (email: Email) => {
    setSelectedEmail(email)
  }

  const handleEmailResponse = async (emailId: number, responseText: string, includeAI: boolean) => {
    try {
      const response = await fetch(`${process.env.NEXT_PUBLIC_API_URL}/emails/${emailId}/respond`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          response_text: responseText,
          include_ai_response: includeAI,
        }),
      })

      if (response.ok) {
        // Refresh emails after sending response
        await fetchEmails()
        setSelectedEmail(null)
      }
    } catch (error) {
      console.error('Error sending response:', error)
    }
  }

  if (loading) {
    return (
      <div className="min-h-screen bg-gray-50 flex items-center justify-center">
        <div className="text-center">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-primary-600 mx-auto"></div>
          <p className="mt-4 text-gray-600">Loading AI Communication Assistant...</p>
        </div>
      </div>
    )
  }

  return (
    <div className="min-h-screen bg-gray-50">
      {/* Header */}
      <header className="bg-white shadow-sm border-b border-gray-200">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex justify-between items-center h-16">
            <div className="flex items-center">
              <Mail className="h-8 w-8 text-primary-600" />
              <h1 className="ml-3 text-2xl font-bold text-gray-900">
                AI Communication Assistant
              </h1>
            </div>
            <div className="flex items-center space-x-4">
              <button
                onClick={refreshData}
                disabled={refreshing}
                className="btn btn-secondary flex items-center"
              >
                <Clock className={`h-4 w-4 mr-2 ${refreshing ? 'animate-spin' : ''}`} />
                {refreshing ? 'Refreshing...' : 'Refresh'}
              </button>
            </div>
          </div>
        </div>
      </header>

      {/* Navigation */}
      <nav className="bg-white border-b border-gray-200">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex space-x-8">
            <button
              onClick={() => setActiveTab('emails')}
              className={`py-4 px-1 border-b-2 font-medium text-sm ${
                activeTab === 'emails'
                  ? 'border-primary-500 text-primary-600'
                  : 'border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300'
              }`}
            >
              <Mail className="h-4 w-4 inline mr-2" />
              Emails ({emails.length})
            </button>
            <button
              onClick={() => setActiveTab('analytics')}
              className={`py-4 px-1 border-b-2 font-medium text-sm ${
                activeTab === 'analytics'
                  ? 'border-primary-500 text-primary-600'
                  : 'border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300'
              }`}
            >
              <BarChart3 className="h-4 w-4 inline mr-2" />
              Analytics
            </button>
          </div>
        </div>
      </nav>

      {/* Main Content */}
      <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {activeTab === 'emails' ? (
          <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
            {/* Email List */}
            <div className="lg:col-span-2">
              <EmailList
                emails={emails}
                onEmailSelect={handleEmailSelect}
                selectedEmail={selectedEmail}
              />
            </div>
            
            {/* Email Detail */}
            <div className="lg:col-span-1">
              {selectedEmail ? (
                <EmailDetail
                  email={selectedEmail}
                  onResponse={handleEmailResponse}
                />
              ) : (
                <div className="card text-center">
                  <Mail className="h-12 w-12 text-gray-400 mx-auto mb-4" />
                  <h3 className="text-lg font-medium text-gray-900 mb-2">
                    Select an Email
                  </h3>
                  <p className="text-gray-500">
                    Choose an email from the list to view details and respond
                  </p>
                </div>
              )}
            </div>
          </div>
        ) : (
          <AnalyticsDashboard analytics={analytics} />
        )}
      </main>
    </div>
  )
}
