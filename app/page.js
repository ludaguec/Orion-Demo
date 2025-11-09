'use client';

import { useState, useRef, useEffect } from 'react';

export default function Home() {
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState('');
  const [loading, setLoading] = useState(false);
  const messagesEndRef = useRef(null);

  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'auto' });
  }, [messages]);

  const handleSendMessage = async (e) => {
    e.preventDefault();
    if (!input.trim() || loading) return;

    const userMessage = {
      id: Date.now().toString(),
      type: 'user',
      content: input,
    };

    setMessages((prev) => [...prev, userMessage]);
    setInput('');
    setLoading(true);

    try {
      const response = await fetch('/api/query', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ query: input }),
      });

      if (!response.ok) {
        throw new Error('Failed to get response');
      }

      const data = await response.json();

      const assistantMessage = {
        id: `assistant-${Date.now()}`,
        type: 'assistant',
        content: data.answer,
        reasoning: data.reasoning,
        sources: data.sources,
      };

      setMessages((prev) => [...prev, assistantMessage]);
    } catch (error) {
      const errorMessage = {
        id: `error-${Date.now()}`,
        type: 'error',
        content: 'Failed to get response. Please try again.',
      };
      setMessages((prev) => [...prev, errorMessage]);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="page-container">
      <div className="sidebar">
        <h2>Orion Demo</h2>
        <p>Ask questions across mock CRM + ERP data.</p>
      </div>

      <div className="main-area">
        <div className="messages-area">
          {messages.length === 0 && (
            <div className="placeholder">
              <p>Ask me about revenue, pipeline, or regional performance.</p>
              <p style={{ fontSize: '0.9rem', color: '#888', marginTop: '8px' }}>
                Example: "Why is revenue down this month?"
              </p>
            </div>
          )}
          {messages.map((msg) => (
            <div key={msg.id} className={`message message-${msg.type}`}>
              <div className="message-bubble">
                <p className="message-text">{msg.content}</p>
                {msg.reasoning && (
                  <div className="reasoning-section">
                    <strong>Reasoning:</strong>
                    <ul>
                      {msg.reasoning.map((line, idx) => (
                        <li key={idx}>{line}</li>
                      ))}
                    </ul>
                  </div>
                )}
                {msg.sources && (
                  <div className="sources-section">
                    <strong>Sources:</strong> {msg.sources.join(', ')}
                  </div>
                )}
              </div>
            </div>
          ))}
          {loading && (
            <div className="message message-assistant">
              <div className="message-bubble">
                <p className="message-text">Thinking...</p>
              </div>
            </div>
          )}
          <div ref={messagesEndRef} />
        </div>

        <form onSubmit={handleSendMessage} className="input-form">
          <input
            type="text"
            className="input-field"
            placeholder="Ask about your data..."
            value={input}
            onChange={(e) => setInput(e.target.value)}
            disabled={loading}
          />
          <button type="submit" className="send-button" disabled={loading}>
            Ask Orion
          </button>
        </form>
      </div>
    </div>
  );
}
