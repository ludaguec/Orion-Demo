'use client'

import { useState } from 'react'

export default function ChatArea() {
  const [messages, setMessages] = useState([
    {
      role: 'assistant',
      content: 'Hello! I\'m Orion, your AI business intelligence assistant. Ask me anything about your business metrics, trends, or insights. For example: "Why is revenue down?" or "What are the top performing products?"'
    }
  ])
  const [input, setInput] = useState('')
  const [isTyping, setIsTyping] = useState(false)

  const mockResponses = [
    "Based on the data analysis, I've identified several key factors contributing to this trend. The primary driver appears to be seasonal fluctuations in customer behavior, particularly in the last quarter. Additionally, there's been a 15% increase in competition in your market segment.",
    "Looking at the historical data, this metric has shown consistent growth over the past 6 months. The current trajectory suggests we'll exceed our quarterly targets by approximately 12%. I recommend focusing on retention strategies to maximize this momentum.",
    "The data reveals an interesting pattern. Customer acquisition costs have decreased by 8% while lifetime value has increased by 14%. This indicates your marketing campaigns are becoming more efficient. I'd suggest scaling the top-performing channels.",
    "After analyzing the trends, it appears that conversion rates are highest during mid-week periods (Tuesday-Thursday). Mobile users show 23% higher engagement compared to desktop. Consider optimizing your mobile experience and timing campaigns accordingly.",
    "The revenue fluctuation you're observing is primarily influenced by three factors: 1) Product mix changes (contributing 45%), 2) Pricing adjustments (contributing 30%), and 3) Market expansion (contributing 25%). Each area presents opportunities for optimization."
  ]

  const handleSubmit = (e) => {
    e.preventDefault()
    if (!input.trim()) return

    const userMessage = { role: 'user', content: input }
    setMessages(prev => [...prev, userMessage])
    setInput('')
    setIsTyping(true)

    // Simulate AI response with delay
    setTimeout(() => {
      const randomResponse = mockResponses[Math.floor(Math.random() * mockResponses.length)]
      const assistantMessage = { role: 'assistant', content: randomResponse }
      setMessages(prev => [...prev, assistantMessage])
      setIsTyping(false)
    }, 1500)
  }

  return (
    <div className="bg-slate-800 rounded-xl border border-slate-700 overflow-hidden flex flex-col" style={{ height: '600px' }}>
      {/* Chat Header */}
      <div className="bg-slate-700/50 px-6 py-4 border-b border-slate-700">
        <h3 className="text-lg font-semibold text-white">AI Chat Assistant</h3>
        <p className="text-sm text-slate-400">Ask questions about your business data</p>
      </div>

      {/* Messages */}
      <div className="flex-1 overflow-y-auto p-6 space-y-4">
        {messages.map((message, index) => (
          <div
            key={index}
            className={`flex ${message.role === 'user' ? 'justify-end' : 'justify-start'}`}
          >
            <div className={`flex gap-3 max-w-[80%] ${message.role === 'user' ? 'flex-row-reverse' : 'flex-row'}`}>
              <div className={`w-8 h-8 rounded-lg flex items-center justify-center flex-shrink-0 ${
                message.role === 'user'
                  ? 'bg-gradient-to-br from-blue-500 to-purple-600'
                  : 'bg-gradient-to-br from-green-500 to-emerald-600'
              }`}>
                {message.role === 'user' ? '👤' : '🤖'}
              </div>
              <div className={`rounded-lg p-4 ${
                message.role === 'user'
                  ? 'bg-blue-600 text-white'
                  : 'bg-slate-700 text-slate-100'
              }`}>
                <p className="text-sm leading-relaxed">{message.content}</p>
              </div>
            </div>
          </div>
        ))}

        {isTyping && (
          <div className="flex justify-start">
            <div className="flex gap-3 max-w-[80%]">
              <div className="w-8 h-8 rounded-lg flex items-center justify-center flex-shrink-0 bg-gradient-to-br from-green-500 to-emerald-600">
                🤖
              </div>
              <div className="rounded-lg p-4 bg-slate-700">
                <div className="flex gap-1">
                  <div className="w-2 h-2 bg-slate-400 rounded-full animate-bounce" style={{ animationDelay: '0ms' }}></div>
                  <div className="w-2 h-2 bg-slate-400 rounded-full animate-bounce" style={{ animationDelay: '150ms' }}></div>
                  <div className="w-2 h-2 bg-slate-400 rounded-full animate-bounce" style={{ animationDelay: '300ms' }}></div>
                </div>
              </div>
            </div>
          </div>
        )}
      </div>

      {/* Input */}
      <div className="border-t border-slate-700 p-4">
        <form onSubmit={handleSubmit} className="flex gap-3">
          <input
            type="text"
            value={input}
            onChange={(e) => setInput(e.target.value)}
            placeholder="Ask a question about your business metrics..."
            className="flex-1 bg-slate-700 text-white rounded-lg px-4 py-3 focus:outline-none focus:ring-2 focus:ring-blue-500 placeholder-slate-400"
          />
          <button
            type="submit"
            disabled={!input.trim() || isTyping}
            className="bg-blue-600 hover:bg-blue-700 disabled:bg-slate-600 disabled:cursor-not-allowed text-white px-6 py-3 rounded-lg font-medium transition-colors"
          >
            Send
          </button>
        </form>
        <p className="text-xs text-slate-500 mt-2">Orion AI can make mistakes. Verify important information.</p>
      </div>
    </div>
  )
}
