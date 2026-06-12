import { useState } from 'react'

function App() {
  const [query, setQuery] = useState('')
  const [messages, setMessages] = useState([
    {
      role: 'ai',
      content: 'Hello! I am your NYC Taxi Data Assistant. I have analyzed 6,460 days of aggregated Gold data. Ask me anything about the trips!'
    }
  ])

  const handleSend = async (e) => {
    e.preventDefault()
    if (!query.trim()) return

    // Add user message
    const newMessages = [...messages, { role: 'user', content: query }]
    setMessages(newMessages)
    setQuery('')

    // Mock an AI loading state
    setTimeout(() => {
      let aiResponse = "I'm analyzing the Gold Parquet data..."
      
      // Extremely simple mock logic for the frontend demo
      const q = query.toLowerCase()
      if (q.includes('revenue') || q.includes('money')) {
        aiResponse = "Based on our Gold dataset, the total revenue in January 2023 was highest on January 26th, peaking at roughly $2.4M."
      } else if (q.includes('distance') || q.includes('far')) {
        aiResponse = "The average trip distance across the dataset is 3.4 miles."
      } else {
        aiResponse = "That's an interesting question! I am querying the Gold Parquet files using my Python backend to find your answer."
      }

      setMessages(prev => [...prev, { role: 'ai', content: aiResponse }])
    }, 1000)
  }

  return (
    <div className="chat-container">
      <div className="chat-header">
        <h1>NYC Taxi AI</h1>
        <span>Gold Data Access</span>
      </div>
      
      <div className="chat-messages">
        {messages.map((msg, idx) => (
          <div key={idx} className={`message ${msg.role}`}>
            {msg.content}
          </div>
        ))}
      </div>

      <form className="chat-input-area" onSubmit={handleSend}>
        <input 
          type="text" 
          value={query}
          onChange={(e) => setQuery(e.target.value)}
          placeholder="Ask a question about the taxi data..." 
        />
        <button type="submit">Ask AI</button>
      </form>
    </div>
  )
}

export default App
