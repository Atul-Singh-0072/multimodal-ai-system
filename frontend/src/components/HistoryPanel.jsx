import { useEffect, useState } from 'react'
import { authHeaders } from '../auth'

const API = 'http://127.0.0.1:5000'

function HistoryPanel({ open, onClose }) {

  const [history, setHistory] = useState([])
  const [loading, setLoading] = useState(false)

  useEffect(() => {
    if (!open) return
    setLoading(true)
    fetch(`${API}/history`, { headers: authHeaders() })
      .then(r => r.json())
      .then(d => setHistory((d.history || []).slice().reverse()))
      .catch(() => setHistory([]))
      .finally(() => setLoading(false))
  }, [open])

  const clearAll = async () => {
    try { await fetch(`${API}/clear-history`, { method: 'POST', headers: authHeaders() }) } catch { /* ignore */ }
    setHistory([])
  }

  if (!open) return null

  return (

    <div className="history-overlay" onClick={onClose}>

      <div className="history-drawer" onClick={(e) => e.stopPropagation()}>

        <div className="history-head">
          <h3>📜 Chat History</h3>
          <button className="icon-btn" onClick={onClose} title="Close">✕</button>
        </div>

        <div className="history-body">

          {loading && <p className="history-muted">Loading…</p>}

          {!loading && history.length === 0 && (
            <p className="history-muted">No conversations yet.</p>
          )}

          {history.map(item => (
            <div className="history-item" key={item.id}>
              <div className="history-q">🧑 {item.user_message}</div>
              <div className="history-a">🤖 {item.ai_response}</div>
            </div>
          ))}

        </div>

        {history.length > 0 && (
          <div className="history-foot">
            <button className="clear-btn" onClick={clearAll}>🗑️ Clear all history</button>
          </div>
        )}

      </div>

    </div>
  )
}

export default HistoryPanel
