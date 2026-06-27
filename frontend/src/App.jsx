import { useState } from 'react'
import ChatBox from './components/ChatBox'
import HistoryPanel from './components/HistoryPanel'
import LoginModal from './components/LoginModal'
import { saveAuth, clearAuth } from './auth'

function App() {

  const [showHistory, setShowHistory] = useState(false)
  const [showLogin, setShowLogin] = useState(false)
  const [user, setUser] = useState(
    () => JSON.parse(localStorage.getItem('aios_user') || 'null')
  )

  const handleLogin = (u, token) => {
    setUser(u)
    saveAuth(token, u)
    setShowLogin(false)
  }

  const handleLogout = () => {
    setUser(null)
    clearAuth()
  }

  return (

    <div className="app">

      {/* SIDEBAR */}

      <div className="sidebar">

        <div className="brand">
          <div className="brand-logo">🧠</div>
          <div>
            <h1>AI OS</h1>
            <p>Multimodal Assistant</p>
          </div>
        </div>

        <div className="menu">

          <div className="menu-item active">
            <span>💬</span> AI Chat
          </div>

          <div className="menu-item">
            <span>📄</span> PDF RAG
          </div>

          <div className="menu-item">
            <span>🖼️</span> Vision AI
          </div>

          <div className="menu-item">
            <span>🎙️</span> Voice AI
          </div>

          <div className="menu-item" onClick={() => setShowHistory(true)}>
            <span>📜</span> History
          </div>

        </div>

        <div className="sidebar-account">
          {user ? (
            <div className="account">
              {user.picture
                ? <img className="avatar" src={user.picture} alt="" referrerPolicy="no-referrer" />
                : <div className="avatar">{(user.name || user.email)[0].toUpperCase()}</div>}
              <div className="account-info">
                <div className="account-name">{user.name || user.email.split('@')[0]}</div>
                <div className="account-sub">{user.email}</div>
              </div>
              <button className="logout-btn" onClick={handleLogout} title="Log out">⎋</button>
            </div>
          ) : (
            <button className="login-btn" onClick={() => setShowLogin(true)}>
              👤 Log in
            </button>
          )}
        </div>

      </div>

      {/* MAIN CONTENT */}

      <div className="main-content">

        <div className="topbar">

          <h2>Multimodal AI System</h2>

          <span className="status-badge">
            <span className="dot"></span> Online
          </span>

        </div>

        <div className="content-grid">

          <div className="chat-wrap">

            <ChatBox />

          </div>

        </div>

      </div>

      {/* HISTORY DRAWER */}

      <HistoryPanel
        open={showHistory}
        onClose={() => setShowHistory(false)}
      />

      {/* LOGIN MODAL */}

      <LoginModal
        open={showLogin}
        onClose={() => setShowLogin(false)}
        onLogin={handleLogin}
      />

    </div>
  )
}

export default App
