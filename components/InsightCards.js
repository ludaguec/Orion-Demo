'use client'

import { useEffect, useState } from 'react'

export default function InsightCards() {
  const [cards, setCards] = useState([
    {
      title: 'Revenue',
      value: '$0',
      change: '+0%',
      trend: 'up',
      icon: '💰',
      color: 'from-green-500 to-emerald-600'
    },
    {
      title: 'Customer Growth',
      value: '0',
      change: '+0%',
      trend: 'up',
      icon: '👥',
      color: 'from-blue-500 to-cyan-600'
    },
    {
      title: 'Conversion Rate',
      value: '0%',
      change: '-0%',
      trend: 'down',
      icon: '📈',
      color: 'from-purple-500 to-pink-600'
    },
    {
      title: 'Active Users',
      value: '0',
      change: '+0%',
      trend: 'up',
      icon: '⚡',
      color: 'from-orange-500 to-red-600'
    }
  ])

  useEffect(() => {
    // Generate random data for demo
    const revenue = (Math.random() * 500 + 200).toFixed(2)
    const revenueChange = (Math.random() * 20 + 5).toFixed(1)

    const customers = Math.floor(Math.random() * 5000 + 10000)
    const customerChange = (Math.random() * 15 + 8).toFixed(1)

    const conversion = (Math.random() * 5 + 2).toFixed(2)
    const conversionChange = (Math.random() * 2 + 0.5).toFixed(1)

    const users = Math.floor(Math.random() * 2000 + 5000)
    const usersChange = (Math.random() * 12 + 3).toFixed(1)

    setCards([
      {
        title: 'Revenue',
        value: `$${revenue}k`,
        change: `+${revenueChange}%`,
        trend: 'up',
        icon: '💰',
        color: 'from-green-500 to-emerald-600'
      },
      {
        title: 'Customer Growth',
        value: customers.toLocaleString(),
        change: `+${customerChange}%`,
        trend: 'up',
        icon: '👥',
        color: 'from-blue-500 to-cyan-600'
      },
      {
        title: 'Conversion Rate',
        value: `${conversion}%`,
        change: `-${conversionChange}%`,
        trend: 'down',
        icon: '📈',
        color: 'from-purple-500 to-pink-600'
      },
      {
        title: 'Active Users',
        value: users.toLocaleString(),
        change: `+${usersChange}%`,
        trend: 'up',
        icon: '⚡',
        color: 'from-orange-500 to-red-600'
      }
    ])
  }, [])

  return (
    <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
      {cards.map((card, index) => (
        <div
          key={index}
          className="bg-slate-800 border border-slate-700 rounded-xl p-6 hover:border-slate-600 transition-all hover:shadow-lg hover:shadow-slate-900/50"
        >
          <div className="flex items-center justify-between mb-4">
            <div className={`w-12 h-12 rounded-lg bg-gradient-to-br ${card.color} flex items-center justify-center text-2xl`}>
              {card.icon}
            </div>
            <div className={`flex items-center gap-1 text-sm font-medium ${
              card.trend === 'up' ? 'text-green-400' : 'text-red-400'
            }`}>
              <span>{card.trend === 'up' ? '↑' : '↓'}</span>
              <span>{card.change}</span>
            </div>
          </div>
          <h3 className="text-slate-400 text-sm font-medium mb-1">{card.title}</h3>
          <p className="text-3xl font-bold text-white">{card.value}</p>
        </div>
      ))}
    </div>
  )
}
