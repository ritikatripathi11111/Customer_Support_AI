import { useState } from "react";
import Login from "./pages/Login";
import { sendMessage } from "./services/api";
import "./App.css";
import nexahomeAiLogo from "./assets/nexahome-ai-logo.png";

function App() {
  const [token, setToken] = useState(localStorage.getItem("access_token"));

  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState("");
  const [loading, setLoading] = useState(false);

  const handleLogin = () => {
    const savedToken = localStorage.getItem("access_token");
    setToken(savedToken);
  };

  const handleLogout = () => {
    localStorage.removeItem("access_token");
    localStorage.removeItem("user_id");
    localStorage.removeItem("session_id");

    setToken(null);
    setMessages([]);
    setInput("");
  };

  const handleSend = async (customMessage = null) => {
    const userMessage = customMessage || input;

    if (!userMessage.trim() || loading) return;

    setMessages((prev) => [
      ...prev,
      {
        role: "user",
        text: userMessage,
      },
    ]);

    setInput("");
    setLoading(true);

    try {
      const data = await sendMessage(userMessage);

      setMessages((prev) => [
        ...prev,
        {
          role: "assistant",
          text: data.response || "Sorry, I could not generate a response.",
          escalated: data.escalated === true,
          sources: data.sources || [],
        },
      ]);
    } catch (error) {
      console.error(error);

      setMessages((prev) => [
        ...prev,
        {
          role: "assistant",
          text: error.message || "Something went wrong. Please try again.",
        },
      ]);
    } finally {
      setLoading(false);
    }
  };

  const handleQuickAction = (message) => {
    handleSend(message);
  };

  if (!token) {
    return <Login onLogin={handleLogin} />;
  }

  return (
    <div className="app">
      {/* ================= HEADER ================= */}

      <header className="header">
        <div className="brand">
          <div className="brand-icon">N</div>

          <div className="brand-info">
            <h2>NexaHome</h2>

            <div className="brand-status">
              <span className="online-dot"></span>
              AI Customer Support
            </div>
          </div>
        </div>

        <button className="logout-btn" onClick={handleLogout}>
          Logout ↗
        </button>
      </header>

      {/* ================= MAIN ================= */}

      <main className="chat-container">
        {messages.length === 0 ? (
          <section className="welcome">
            {/* AI Badge */}

            <div className="assistant-badge">
              <span>✦</span>
              NEXAHOME AI ASSISTANT
            </div>

            {/* Logo */}

            <div className="welcome-logo">
              <img src={nexahomeAiLogo} alt="NexaHome AI Assistant" />
            </div>

            {/* Heading */}

            <h1>
              How can we
              <span> help you today?</span>
            </h1>

            {/* Description */}

            <p className="welcome-description">
              Ask NexaHome AI about products, orders, payments, refunds, or
              technical support.
            </p>

            {/* ================= QUICK ACTIONS ================= */}

            <div className="quick-actions">
              <button
                className="quick-card"
                onClick={() =>
                  handleQuickAction("How much does NexaCam 360 cost?")
                }
              >
                <div className="quick-icon blue">₹</div>

                <div className="quick-content">
                  <strong>Product pricing</strong>
                  <span>Check product prices</span>
                </div>

                <div className="quick-arrow">→</div>
              </button>

              <button
                className="quick-card"
                onClick={() =>
                  handleQuickAction("How long does delivery take?")
                }
              >
                <div className="quick-icon blue">▱</div>

                <div className="quick-content">
                  <strong>Delivery information</strong>
                  <span>Track shipping & delivery</span>
                </div>

                <div className="quick-arrow">→</div>
              </button>

              <button
                className="quick-card"
                onClick={() => handleQuickAction("I want a refund")}
              >
                <div className="quick-icon blue">↻</div>

                <div className="quick-content">
                  <strong>Refund request</strong>
                  <span>Get refund assistance</span>
                </div>

                <div className="quick-arrow">→</div>
              </button>

              <button
                className="quick-card"
                onClick={() =>
                  handleQuickAction("My NexaBulb Pro cannot connect")
                }
              >
                <div className="quick-icon orange">⚡</div>

                <div className="quick-content">
                  <strong>Technical support</strong>
                  <span>Troubleshoot your device</span>
                </div>

                <div className="quick-arrow">→</div>
              </button>
            </div>
          </section>
        ) : (
          /* ================= CHAT MESSAGES ================= */

          <section className="messages">
            {messages.map((message, index) => (
              <div
                key={index}
                className={`message-row ${
                  message.role === "user" ? "user" : "assistant"
                }`}
              >
                <div className="avatar">
                  {message.role === "user" ? "U" : "N"}
                </div>

                <div className="message-content">
                  <div className="message-name">
                    {message.role === "user" ? "You" : "NexaHome AI"}
                  </div>

                  <div className="message-bubble">{message.text}</div>
                  {message.sources && message.sources.length > 0 && (
                    <div className="sources">
                      <div className="sources-title">Sources</div>

                      {message.sources.map((source, sourceIndex) => (
                        <span className="source-tag" key={sourceIndex}>
                          {source.source}
                        </span>
                      ))}
                    </div>
                  )}

                  {message.escalated && (
                    <div className="escalation-badge">
                      <span>●</span>
                      Escalated to NexaHome Customer Support
                    </div>
                  )}
                </div>
              </div>
            ))}

            {loading && (
              <div className="message-row assistant">
                <div className="avatar">N</div>

                <div className="message-content">
                  <div className="message-name">NexaHome AI</div>

                  <div className="message-bubble typing">
                    <span></span>
                    <span></span>
                    <span></span>
                  </div>
                </div>
              </div>
            )}
          </section>
        )}
      </main>

      {/* ================= CHAT INPUT ================= */}

      <div className="chat-input-area">
        <div className="chat-input-box">
          <input
            type="text"
            value={input}
            placeholder="Ask NexaHome AI anything..."
            onChange={(e) => setInput(e.target.value)}
            onKeyDown={(e) => {
              if (e.key === "Enter") {
                handleSend();
              }
            }}
          />

          <button
            className="send-button"
            onClick={() => handleSend()}
            disabled={!input.trim() || loading}
          >
            ➤
          </button>
        </div>

        {/* ================= FOOTER ================= */}

        <div className="chat-footer">
          <span>
            NexaHome AI can make mistakes. Verify important information.
          </span>

          <span className="footer-divider">|</span>

          <span>🔒 Secure session</span>
        </div>
      </div>
    </div>
  );
}

export default App;
