import { useState } from "react";

function Home() {

  const [message, setMessage] = useState("");
  const [response, setResponse] = useState("");

  const sendMessage = async () => {

    const formData = new FormData();

    formData.append("message", message);

    const res = await fetch("http://127.0.0.1:5000/chat", {
      method: "POST",
      body: formData
    });

    const data = await res.json();

    setResponse(data.response);
  };

  return (
    <div style={{ padding: "20px" }}>

      <h1>Multimodal AI System</h1>

      <textarea
        rows="5"
        cols="50"
        placeholder="Ask something..."
        value={message}
        onChange={(e) => setMessage(e.target.value)}
      />

      <br /><br />

      <button onClick={sendMessage}>
        Send
      </button>

      <h3>Response:</h3>

      <p>{response}</p>

    </div>
  );
}

export default Home;