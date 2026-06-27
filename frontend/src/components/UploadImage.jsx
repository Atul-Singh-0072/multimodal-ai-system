import { useState } from 'react'

function UploadImage() {

  const [file, setFile] = useState(null)

  const [question, setQuestion] = useState('')

  const [response, setResponse] = useState('')

  const uploadImage = async () => {

    const formData = new FormData()

    formData.append('file', file)

    formData.append('question', question)

    const res = await fetch(
      'http://127.0.0.1:5000/upload-image',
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

      <h2>🖼️ Vision AI</h2>

      <input
        type="file"
        accept="image/*"
        onChange={(e) => setFile(e.target.files[0])}
      />

      <textarea
        placeholder="Ask about image..."
        value={question}
        onChange={(e) => setQuestion(e.target.value)}
      />

      <button onClick={uploadImage}>
        Analyze Image
      </button>

      <div className="response-box">

        {response}

      </div>

    </div>
  )
}

export default UploadImage