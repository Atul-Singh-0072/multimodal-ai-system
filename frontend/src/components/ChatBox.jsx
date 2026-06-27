import { useState, useEffect, useRef } from 'react'
import ReactMarkdown from 'react-markdown'
import remarkGfm from 'remark-gfm'
import { authHeaders } from '../auth'

const API = 'http://127.0.0.1:5000'
const ERR = '⚠️ Could not reach the AI server. Make sure the backend is running (cd backend → python app.py).'

function AiMessage({ content }) {

  const [copied, setCopied] = useState(false)

  const copy = () => {
    navigator.clipboard?.writeText(content)
    setCopied(true)
    setTimeout(() => setCopied(false), 1500)
  }

  const speak = () => {
    window.speechSynthesis.cancel()
    const u = new SpeechSynthesisUtterance(content)
    window.speechSynthesis.speak(u)
  }

  return (
    <div className="ai-message">
      <div className="md">
        <ReactMarkdown remarkPlugins={[remarkGfm]}>{content}</ReactMarkdown>
      </div>
      <div className="msg-actions">
        <button onClick={copy} title="Copy">{copied ? '✅' : '📋'}</button>
        <button onClick={speak} title="Read aloud">🔊</button>
      </div>
    </div>
  )
}

function ChatBox() {

  const [message, setMessage] = useState('')
  const [messages, setMessages] = useState([])
  const [loading, setLoading] = useState(false)
  const [streaming, setStreaming] = useState(false)
  const [image, setImage] = useState(null)
  const [pdfName, setPdfName] = useState(null)
  const [listening, setListening] = useState(false)

  const endRef = useRef(null)
  const imageInputRef = useRef(null)
  const pdfInputRef = useRef(null)
  const recognitionRef = useRef(null)

  useEffect(() => {
    endRef.current?.scrollIntoView({ behavior: 'smooth' })
  }, [messages, loading])

  useEffect(() => {
    const SR = window.SpeechRecognition || window.webkitSpeechRecognition
    if (!SR) return
    const rec = new SR()
    rec.continuous = false
    rec.interimResults = false
    rec.lang = 'en-US'
    rec.onstart = () => setListening(true)
    rec.onend = () => setListening(false)
    rec.onerror = () => setListening(false)
    rec.onresult = (e) => {
      const text = e.results[0][0].transcript
      setMessage(prev => (prev ? prev + ' ' : '') + text)
    }
    recognitionRef.current = rec
  }, [])

  const addMsg = (role, content) =>
    setMessages(prev => [...prev, { role, content }])

  const sendMessage = async () => {
    if (loading || streaming) return
    const text = message.trim()

    // 1) Image -> Vision
    if (image) {
      const img = image
      addMsg('user', `🖼️ ${img.name}${text ? '\n' + text : ''}`)
      setImage(null)
      setMessage('')
      setLoading(true)
      try {
        const fd = new FormData()
        fd.append('file', img)
        fd.append('question', text || 'Describe this image in detail.')
        const res = await fetch(`${API}/upload-image`, { method: 'POST', headers: authHeaders(), body: fd })
        const data = await res.json()
        addMsg('ai', data.response || 'No response.')
      } catch { addMsg('ai', ERR) } finally { setLoading(false) }
      return
    }

    if (!text) return

    // 2) PDF active -> RAG
    if (pdfName) {
      addMsg('user', text)
      setMessage('')
      setLoading(true)
      try {
        const fd = new FormData()
        fd.append('question', text)
        const res = await fetch(`${API}/ask-pdf`, { method: 'POST', headers: authHeaders(), body: fd })
        const data = await res.json()
        addMsg('ai', data.response || 'No response.')
      } catch { addMsg('ai', ERR) } finally { setLoading(false) }
      return
    }

    // 3) Normal chat (streaming, ChatGPT-style typing)
    addMsg('user', text)
    setMessage('')
    setLoading(true)
    let started = false
    try {
      const fd = new FormData()
      fd.append('message', text)
      const res = await fetch(`${API}/chat-stream`, { method: 'POST', headers: authHeaders(), body: fd })
      if (!res.ok || !res.body) throw new Error()
      const reader = res.body.getReader()
      const decoder = new TextDecoder()
      let acc = ''
      while (true) {
        const { done, value } = await reader.read()
        if (done) break
        acc += decoder.decode(value, { stream: true })
        if (!started) {
          started = true
          setLoading(false)
          setStreaming(true)
          setMessages(prev => [...prev, { role: 'ai', content: acc }])
        } else {
          setMessages(prev => {
            const c = [...prev]
            c[c.length - 1] = { role: 'ai', content: acc }
            return c
          })
        }
      }
      if (!started) addMsg('ai', 'No response.')
    } catch {
      if (started) {
        setMessages(prev => {
          const c = [...prev]
          c[c.length - 1] = { role: 'ai', content: ERR }
          return c
        })
      } else {
        addMsg('ai', ERR)
      }
    } finally {
      setLoading(false)
      setStreaming(false)
    }
  }

  const onPickImage = (e) => {
    const f = e.target.files[0]
    e.target.value = ''
    if (f) setImage(f)
  }

  const onPickPdf = async (e) => {
    const f = e.target.files[0]
    e.target.value = ''
    if (!f) return
    addMsg('user', `📄 ${f.name}`)
    setLoading(true)
    try {
      const fd = new FormData()
      fd.append('file', f)
      const res = await fetch(`${API}/upload-pdf`, { method: 'POST', headers: authHeaders(), body: fd })
      await res.json()
      setPdfName(f.name)
      addMsg('ai', `📄 **"${f.name}"** uploaded & indexed. Ask me anything about it!`)
    } catch { addMsg('ai', ERR) } finally { setLoading(false) }
  }

  const toggleMic = () => {
    const rec = recognitionRef.current
    if (!rec) { alert('Speech recognition is not supported in this browser.'); return }
    if (listening) { rec.stop(); return }
    try { rec.start() } catch { /* already started */ }
  }

  const clearChat = () => {
    setMessages([])
    setImage(null)
    setPdfName(null)
    window.speechSynthesis.cancel()
  }

  const handleKey = (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault()
      sendMessage()
    }
  }

  return (

    <div className="chat-container">

      <div className="chat-header">
        <span>AI Chat Assistant</span>
        <button className="clear-btn" onClick={clearChat} title="Clear current chat">
          🗑️ Clear
        </button>
      </div>

      <div className="chat-messages">

        {messages.length === 0 && !loading && (
          <div className="empty-state">
            👋 Hi! Ask me anything, or attach a 📄 PDF / 🖼️ image, or use the 🎙️ mic.<br />
            Past chats are saved under <b>📜 History</b>.
          </div>
        )}

        {messages.map((msg, index) => (
          msg.role === 'user'
            ? <div key={index} className="user-message">{msg.content}</div>
            : <AiMessage key={index} content={msg.content} />
        ))}

        {loading && (
          <div className="ai-message typing">AI is working…</div>
        )}

        <div ref={endRef} />

      </div>

      <div className="chat-input-area">

        {(image || pdfName) && (
          <div className="attach-bar">
            {image && (
              <span className="attach-chip">
                🖼️ {image.name}
                <button onClick={() => setImage(null)} title="Remove">×</button>
              </span>
            )}
            {pdfName && (
              <span className="attach-chip">
                📄 {pdfName} · asking this PDF
                <button onClick={() => setPdfName(null)} title="Stop using PDF">×</button>
              </span>
            )}
          </div>
        )}

        <div className="input-row">

          <div className="input-tools">
            <button className="tool-btn" title="Upload PDF" onClick={() => pdfInputRef.current.click()}>📎</button>
            <button className="tool-btn" title="Upload image" onClick={() => imageInputRef.current.click()}>🖼️</button>
            <button className={'tool-btn' + (listening ? ' rec' : '')} title="Voice input" onClick={toggleMic}>🎙️</button>
          </div>

          <textarea
            placeholder={
              image ? 'Ask about the image... (or just Send)'
                : pdfName ? 'Ask a question about the PDF...'
                : 'Ask anything...  (Enter to send)'
            }
            value={message}
            onChange={(e) => setMessage(e.target.value)}
            onKeyDown={handleKey}
          />

          <button className="send-btn" onClick={sendMessage} disabled={loading || streaming}>
            {loading || streaming ? '...' : 'Send'}
          </button>

          <input type="file" accept="image/*" ref={imageInputRef} onChange={onPickImage} hidden />
          <input type="file" accept=".pdf" ref={pdfInputRef} onChange={onPickPdf} hidden />

        </div>

      </div>

    </div>
  )
}

export default ChatBox
