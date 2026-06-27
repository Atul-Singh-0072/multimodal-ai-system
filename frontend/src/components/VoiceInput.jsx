import { useEffect, useRef, useState } from 'react'

function VoiceInput() {

  const recognitionRef = useRef(null)

  const [listening, setListening] = useState(false)

  const [transcript, setTranscript] = useState('')

  const [response, setResponse] = useState('')

  const [loading, setLoading] = useState(false)

  const [supported, setSupported] = useState(true)

  useEffect(() => {

    const SpeechRecognition =
      window.SpeechRecognition ||
      window.webkitSpeechRecognition

    if (!SpeechRecognition) {

      setSupported(false)

      return
    }

    const recognition = new SpeechRecognition()

    // FASTER RESPONSE

    recognition.continuous = false

    recognition.interimResults = false

    recognition.lang = 'en-US'

    recognition.maxAlternatives = 1

    // START

    recognition.onstart = () => {

      console.log('Voice recognition started')

      setListening(true)
    }

    // END

    recognition.onend = () => {

      console.log('Voice recognition ended')

      setListening(false)
    }

    // ERROR

    recognition.onerror = (event) => {

      console.log('Speech Error:', event.error)

      setListening(false)

      setLoading(false)

      if (event.error === 'not-allowed') {

        alert(
          'Please allow microphone permission.'
        )
      }
    }

    // RESULT

    recognition.onresult = async (event) => {

      const text =
        event.results[0][0].transcript

      console.log('You said:', text)

      setTranscript(text)

      try {

        setLoading(true)

        const formData = new FormData()

        formData.append('message', text)

        const res = await fetch(
          'http://127.0.0.1:5000/chat',
          {
            method: 'POST',
            body: formData
          }
        )

        const data = await res.json()

        setResponse(data.response)

        // AI SPEAKS BACK

        const speech =
          new SpeechSynthesisUtterance(
            data.response
          )

        speech.rate = 1

        speech.pitch = 1

        speech.volume = 1

        window.speechSynthesis.speak(speech)

      } catch (error) {

        console.log(error)

      } finally {

        setLoading(false)
      }
    }

    recognitionRef.current = recognition

  }, [])

  // START LISTENING

  const startListening = async () => {

    try {

      // REQUEST MICROPHONE ACCESS

      await navigator.mediaDevices.getUserMedia({
        audio: true
      })

      setTranscript('')

      setResponse('')

      recognitionRef.current.start()

    } catch (error) {

      console.log(error)

      alert(
        'Microphone permission denied'
      )
    }
  }

  // STOP LISTENING

  const stopListening = () => {

    if (recognitionRef.current) {

      recognitionRef.current.stop()
    }

    window.speechSynthesis.cancel()

    setListening(false)
  }

  // BROWSER NOT SUPPORTED

  if (!supported) {

    return (

      <div className="card">

        <h2>🎙️ Voice Assistant</h2>

        <p>
          Speech Recognition is not supported
          in this browser.
        </p>

      </div>
    )
  }

  return (

    <div className="card">

      <h2>Voice Assistant</h2>

      {/* ANIMATED VOICE CIRCLE */}

      <div className="voice-visualizer">

        <div
          className={
            listening
              ? 'voice-circle active'
              : 'voice-circle'
          }
        >

          🎤

        </div>

      </div>

      {/* BUTTONS */}

      <div className="voice-buttons">

        <button onClick={startListening}>

          Start Voice

        </button>

        <button onClick={stopListening}>

          Stop Voice

        </button>

      </div>

      {/* USER SPEECH */}

      <div className="response-box">

        <strong>You Said:</strong>

        <br /><br />

        {
          transcript
            ? transcript
            : 'Speak something...'
        }

      </div>

      {/* AI RESPONSE */}

      <div className="response-box">

        <strong>AI Response:</strong>

        <br /><br />

        {
          loading
            ? 'AI is thinking...'
            : response || 'Waiting for AI...'
        }

      </div>

    </div>
  )
}

export default VoiceInput