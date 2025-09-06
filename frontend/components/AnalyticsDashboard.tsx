'use client'

import { 
  BarChart, 
  Bar, 
  XAxis, 
  YAxis, 
  CartesianGrid, 
  Tooltip, 
  ResponsiveContainer,
  PieChart,
  Pie,
  Cell,
  LineChart,
  Line
} from 'recharts'
import { 
  Mail, 
  AlertCircle, 
  CheckCircle, 
  Clock, 
  TrendingUp, 
  TrendingDown,
  Users,
  MessageSquare
} from 'lucide-react'
import { Analytics } from '@/types'

interface AnalyticsDashboardProps {
  analytics: Analytics | null
}

const COLORS = {
  positive: '#22c55e',
  negative: '#ef4444',
  neutral: '#6b7280',
  urgent: '#ef4444',
  high: '#f59e0b',
  normal: '#3b82f6',
  low: '#6b7280'
}

export default function AnalyticsDashboard({ analytics }: AnalyticsDashboardProps) {
  if (!analytics) {
    return (
      <div className="card text-center py-12">
        <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-primary-600 mx-auto"></div>
        <p className="mt-4 text-gray-600">Loading analytics...</p>
      </div>
    )
  }

  // Prepare data for charts
  const sentimentData = [
    { name: 'Positive', value: analytics.sentiment_distribution.positive, color: COLORS.positive },
    { name: 'Negative', value: analytics.sentiment_distribution.negative, color: COLORS.negative },
    { name: 'Neutral', value: analytics.sentiment_distribution.neutral, color: COLORS.neutral }
  ]

  const priorityData = [
    { name: 'Urgent', value: analytics.priority_distribution.urgent, color: COLORS.urgent },
    { name: 'High', value: analytics.priority_distribution.high, color: COLORS.high },
    { name: 'Normal', value: analytics.priority_distribution.normal, color: COLORS.normal },
    { name: 'Low', value: analytics.priority_distribution.low, color: COLORS.low }
  ]

  const hourlyData = Object.entries(analytics.hourly_distribution).map(([hour, count]) => ({
    hour,
    count
  }))

  const trendData = analytics.trends.daily_counts.map(item => ({
    date: new Date(item.date).toLocaleDateString('en-US', { month: 'short', day: 'numeric' }),
    count: item.count
  }))

  const getTrendIcon = () => {
    switch (analytics.trends.trend_direction) {
      case 'increasing':
        return <TrendingUp className="h-5 w-5 text-danger-600" />
      case 'decreasing':
        return <TrendingDown className="h-5 w-5 text-success-600" />
      default:
        return <div className="h-5 w-5 bg-gray-400 rounded-full"></div>
    }
  }

  const getTrendColor = () => {
    switch (analytics.trends.trend_direction) {
      case 'increasing':
        return 'text-danger-600'
      case 'decreasing':
        return 'text-success-600'
      default:
        return 'text-gray-600'
    }
  }

  return (
    <div className="space-y-6">
      {/* Key Metrics */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
        <div className="card">
          <div className="flex items-center">
            <div className="flex-shrink-0">
              <Mail className="h-8 w-8 text-primary-600" />
            </div>
            <div className="ml-4">
              <p className="text-sm font-medium text-gray-500">Total Emails (24h)</p>
              <p className="text-2xl font-semibold text-gray-900">
                {analytics.total_emails_24h}
              </p>
            </div>
          </div>
        </div>

        <div className="card">
          <div className="flex items-center">
            <div className="flex-shrink-0">
              <AlertCircle className="h-8 w-8 text-danger-600" />
            </div>
            <div className="ml-4">
              <p className="text-sm font-medium text-gray-500">Urgent Emails</p>
              <p className="text-2xl font-semibold text-gray-900">
                {analytics.urgent_emails}
              </p>
            </div>
          </div>
        </div>

        <div className="card">
          <div className="flex items-center">
            <div className="flex-shrink-0">
              <CheckCircle className="h-8 w-8 text-success-600" />
            </div>
            <div className="ml-4">
              <p className="text-sm font-medium text-gray-500">Responded</p>
              <p className="text-2xl font-semibold text-gray-900">
                {analytics.responded_emails}
              </p>
            </div>
          </div>
        </div>

        <div className="card">
          <div className="flex items-center">
            <div className="flex-shrink-0">
              <Clock className="h-8 w-8 text-warning-600" />
            </div>
            <div className="ml-4">
              <p className="text-sm font-medium text-gray-500">Pending</p>
              <p className="text-2xl font-semibold text-gray-900">
                {analytics.pending_emails}
              </p>
            </div>
          </div>
        </div>
      </div>

      {/* Response Metrics */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        <div className="card">
          <h3 className="text-lg font-medium text-gray-900 mb-4">Response Rate</h3>
          <div className="flex items-center">
            <div className="flex-1">
              <div className="w-full bg-gray-200 rounded-full h-2">
                <div 
                  className="bg-primary-600 h-2 rounded-full transition-all duration-300"
                  style={{ width: `${analytics.response_rate}%` }}
                ></div>
              </div>
              <p className="text-sm text-gray-600 mt-2">
                {analytics.response_rate}% of emails responded to
              </p>
            </div>
          </div>
        </div>

        <div className="card">
          <h3 className="text-lg font-medium text-gray-900 mb-4">Avg Response Time</h3>
          <div className="flex items-center">
            <Clock className="h-8 w-8 text-primary-600 mr-3" />
            <div>
              <p className="text-2xl font-semibold text-gray-900">
                {analytics.avg_response_time}h
              </p>
              <p className="text-sm text-gray-600">Average time to respond</p>
            </div>
          </div>
        </div>

        <div className="card">
          <h3 className="text-lg font-medium text-gray-900 mb-4">Trend</h3>
          <div className="flex items-center">
            {getTrendIcon()}
            <div className="ml-3">
              <p className={`text-lg font-semibold ${getTrendColor()}`}>
                {analytics.trends.trend_direction}
              </p>
              <p className="text-sm text-gray-600">Email volume trend</p>
            </div>
          </div>
        </div>
      </div>

      {/* Charts */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* Sentiment Distribution */}
        <div className="card">
          <h3 className="text-lg font-medium text-gray-900 mb-4">Sentiment Distribution</h3>
          <div className="h-64">
            <ResponsiveContainer width="100%" height="100%">
              <PieChart>
                <Pie
                  data={sentimentData}
                  cx="50%"
                  cy="50%"
                  innerRadius={60}
                  outerRadius={100}
                  paddingAngle={5}
                  dataKey="value"
                >
                  {sentimentData.map((entry, index) => (
                    <Cell key={`cell-${index}`} fill={entry.color} />
                  ))}
                </Pie>
                <Tooltip />
              </PieChart>
            </ResponsiveContainer>
          </div>
        </div>

        {/* Priority Distribution */}
        <div className="card">
          <h3 className="text-lg font-medium text-gray-900 mb-4">Priority Distribution</h3>
          <div className="h-64">
            <ResponsiveContainer width="100%" height="100%">
              <BarChart data={priorityData}>
                <CartesianGrid strokeDasharray="3 3" />
                <XAxis dataKey="name" />
                <YAxis />
                <Tooltip />
                <Bar dataKey="value" fill="#3b82f6" />
              </BarChart>
            </ResponsiveContainer>
          </div>
        </div>
      </div>

      {/* Hourly Distribution */}
      <div className="card">
        <h3 className="text-lg font-medium text-gray-900 mb-4">Email Volume by Hour (Last 24h)</h3>
        <div className="h-64">
          <ResponsiveContainer width="100%" height="100%">
            <LineChart data={hourlyData}>
              <CartesianGrid strokeDasharray="3 3" />
              <XAxis dataKey="hour" />
              <YAxis />
              <Tooltip />
              <Line type="monotone" dataKey="count" stroke="#3b82f6" strokeWidth={2} />
            </LineChart>
          </ResponsiveContainer>
        </div>
      </div>

      {/* Top Senders */}
      {analytics.top_senders.length > 0 && (
        <div className="card">
          <h3 className="text-lg font-medium text-gray-900 mb-4">Top Senders (Last 7 days)</h3>
          <div className="space-y-3">
            {analytics.top_senders.map((sender, index) => (
              <div key={index} className="flex items-center justify-between">
                <div className="flex items-center">
                  <Users className="h-4 w-4 text-gray-400 mr-2" />
                  <div>
                    <p className="text-sm font-medium text-gray-900">
                      {sender.name || sender.email}
                    </p>
                    <p className="text-xs text-gray-500">{sender.email}</p>
                  </div>
                </div>
                <div className="flex items-center">
                  <MessageSquare className="h-4 w-4 text-gray-400 mr-1" />
                  <span className="text-sm font-medium text-gray-900">{sender.count}</span>
                </div>
              </div>
            ))}
          </div>
        </div>
      )}

      {/* Daily Trend */}
      <div className="card">
        <h3 className="text-lg font-medium text-gray-900 mb-4">Daily Email Volume Trend</h3>
        <div className="h-64">
          <ResponsiveContainer width="100%" height="100%">
            <LineChart data={trendData}>
              <CartesianGrid strokeDasharray="3 3" />
              <XAxis dataKey="date" />
              <YAxis />
              <Tooltip />
              <Line type="monotone" dataKey="count" stroke="#3b82f6" strokeWidth={2} />
            </LineChart>
          </ResponsiveContainer>
        </div>
      </div>
    </div>
  )
}
