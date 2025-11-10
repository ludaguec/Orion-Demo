'use client'

import { useState } from 'react'
import Sidebar from '../components/Sidebar'
import ChatArea from '../components/ChatArea'
import InsightCards from '../components/InsightCards'

export default function Home() {
  const [activeTab, setActiveTab] = useState('Dashboard')

  return (
    <div className="flex h-screen bg-slate-900">
      <Sidebar activeTab={activeTab} setActiveTab={setActiveTab} />

      <main className="flex-1 flex flex-col overflow-hidden">
        {/* Header */}
        <header className="bg-slate-800 border-b border-slate-700 px-8 py-4">
          <div className="flex items-center justify-between">
            <div>
              <h1 className="text-2xl font-bold text-white">Orion</h1>
              <p className="text-sm text-slate-400">AI-Powered Business Intelligence</p>
            </div>
            <div className="flex items-center gap-4">
              <div className="w-10 h-10 rounded-full bg-gradient-to-br from-blue-500 to-purple-600 flex items-center justify-center text-white font-semibold">
                U
              </div>
            </div>
          </div>
        </header>

        {/* Main Content */}
        <div className="flex-1 overflow-auto p-8">
          {activeTab === 'Dashboard' && (
            <div className="max-w-7xl mx-auto space-y-8">
              <InsightCards />
              <ChatArea />
            </div>
          )}

          {activeTab === 'Insights' && (
            <div className="max-w-7xl mx-auto">
              <h2 className="text-3xl font-bold text-white mb-6">Business Insights</h2>
              <InsightCards />
              <div className="mt-8 bg-slate-800 rounded-lg p-6 border border-slate-700">
                <h3 className="text-xl font-semibold text-white mb-4">Recent Analysis</h3>
                <div className="space-y-4">
                  <div className="flex items-start gap-4">
                    <div className="w-2 h-2 rounded-full bg-green-500 mt-2"></div>
                    <div>
                      <p className="text-slate-300">Revenue growth is trending upward in Q4</p>
                      <p className="text-sm text-slate-500">2 hours ago</p>
                    </div>
                  </div>
                  <div className="flex items-start gap-4">
                    <div className="w-2 h-2 rounded-full bg-yellow-500 mt-2"></div>
                    <div>
                      <p className="text-slate-300">Customer churn rate requires attention</p>
                      <p className="text-sm text-slate-500">5 hours ago</p>
                    </div>
                  </div>
                  <div className="flex items-start gap-4">
                    <div className="w-2 h-2 rounded-full bg-blue-500 mt-2"></div>
                    <div>
                      <p className="text-slate-300">New market segment identified in analytics</p>
                      <p className="text-sm text-slate-500">1 day ago</p>
                    </div>
                  </div>
                </div>
              </div>
            </div>
          )}

          {activeTab === 'Settings' && (
            <div className="max-w-4xl mx-auto">
              <h2 className="text-3xl font-bold text-white mb-6">Settings</h2>
              <div className="bg-slate-800 rounded-lg p-6 border border-slate-700 space-y-6">
                <div>
                  <h3 className="text-lg font-semibold text-white mb-4">Preferences</h3>
                  <div className="space-y-4">
                    <div className="flex items-center justify-between">
                      <div>
                        <p className="text-slate-300">Email Notifications</p>
                        <p className="text-sm text-slate-500">Receive updates about insights</p>
                      </div>
                      <button className="w-12 h-6 bg-blue-600 rounded-full relative">
                        <div className="w-5 h-5 bg-white rounded-full absolute right-0.5 top-0.5"></div>
                      </button>
                    </div>
                    <div className="flex items-center justify-between">
                      <div>
                        <p className="text-slate-300">Dark Mode</p>
                        <p className="text-sm text-slate-500">Currently enabled</p>
                      </div>
                      <button className="w-12 h-6 bg-blue-600 rounded-full relative">
                        <div className="w-5 h-5 bg-white rounded-full absolute right-0.5 top-0.5"></div>
                      </button>
                    </div>
                  </div>
                </div>

                <div className="border-t border-slate-700 pt-6">
                  <h3 className="text-lg font-semibold text-white mb-4">Data Sources</h3>
                  <div className="space-y-2">
                    <div className="flex items-center gap-3 p-3 bg-slate-700/50 rounded">
                      <div className="w-3 h-3 bg-green-500 rounded-full"></div>
                      <span className="text-slate-300">Sales Database</span>
                    </div>
                    <div className="flex items-center gap-3 p-3 bg-slate-700/50 rounded">
                      <div className="w-3 h-3 bg-green-500 rounded-full"></div>
                      <span className="text-slate-300">CRM Integration</span>
                    </div>
                    <div className="flex items-center gap-3 p-3 bg-slate-700/50 rounded">
                      <div className="w-3 h-3 bg-yellow-500 rounded-full"></div>
                      <span className="text-slate-300">Marketing Analytics</span>
                    </div>
                  </div>
                </div>
              </div>
            </div>
          )}
        </div>
      </main>
    </div>
  )
}
