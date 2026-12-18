import { useState } from "react";
import "./App.css";

function App() {
  const [message, setMessage] = useState("");

  return (
    <div className="app">
      <header>
        <h2>🛡️ Scam Shield AI</h2>
        <p>AI Powered Scam Detection Platform</p>
      </header>

      <main>
        <h1>Stay Safe From Online Scams</h1>
        <p>
          Analyze suspicious messages using AI
          and protect yourself from fraud.
        </p>

        <textarea
          placeholder="Paste your suspicious message here..."
          value={message}
          onChange={(e) => setMessage(e.target.value)}
        />

        <button
          disabled={!message.trim()}
          onClick={async () => {
  try {
    const response = await fetch("http://127.0.0.1:8000/analyze", {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify({ message: message })
    });

    const data = await response.json();

    if (!response.ok) {
      throw new Error(data.detail || "Analysis failed");
    }

    alert(JSON.stringify(data, null, 2));

  } catch (error) {
    alert("Backend Error: " + error.message);
  }
}}
        >
          Analyze Message
        </button>
      </main>

      <footer>
        Scam Shield AI © 2026
      </footer>
    </div>
  );
}

export default App;