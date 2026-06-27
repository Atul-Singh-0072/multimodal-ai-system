import { useState } from 'react'

function UploadPDF() {

  const [file, setFile] = useState(null)

  const [question, setQuestion] = useState('')

  const [response, setResponse] = useState('')

  const uploadPDF = async () => {

    const formData = new FormData()

    formData.append('file', file)

    const res = await fetch(
      'http://127.0.0.1:5000/upload-pdf',
      {
        method: 'POST',
        body: formData
      }
    )

    const data = await res.json()

    alert(data.response)
  }

  const askQuestion = async () => {

    const formData = new FormData()

    formData.append('question', question)

    const res = await fetch(
      'http://127.0.0.1:5000/ask-pdf',
      {
        method: 'POST',
        body: formData
      }
    )

    const data = await res.json()

    setResponse(data.response)
  }

  return (

    <div className="card">

      <h2>📄 Document Q&amp;A</h2>

      <input
        type="file"
        accept=".pdf"
        onChange={(e) => setFile(e.target.files[0])}
      />

      <button onClick={uploadPDF}>
        Upload PDF
      </button>

      <textarea
        placeholder="Ask question from PDF..."
        value={question}
        onChange={(e) => setQuestion(e.target.value)}
      />

      <button onClick={askQuestion}>
        Ask PDF
      </button>

      <div className="response-box">
        {response}
      </div>

    </div>
  )
}

export default UploadPDF