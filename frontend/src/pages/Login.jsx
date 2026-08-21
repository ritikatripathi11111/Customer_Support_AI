import { useState } from "react";
import "./Login.css";

const API_URL = "http://localhost:8000";

function Login({ onLogin }) {
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [showPassword, setShowPassword] = useState(false);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const handleLogin = async (e) => {
    e.preventDefault();

    if (!email.trim() || !password.trim()) {
      setError("Please enter your email and password.");
      return;
    }

    setError("");
    setLoading(true);

    try {
      const response = await fetch(`${API_URL}/auth/login`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          email: email.trim(),
          password,
        }),
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || data.message || "Login failed.");
      }

      if (!data.access_token) {
        throw new Error("Authentication token was not received.");
      }

      localStorage.setItem("access_token", data.access_token);

      if (data.user_id) {
        localStorage.setItem("user_id", data.user_id);
      }

      onLogin();
    } catch (err) {
      console.error("Login error:", err);
      setError(err.message || "Unable to connect to the server.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="login-page">
      {/* Background */}
      <div className="background-grid"></div>
      <div className="glow glow-one"></div>
      <div className="glow glow-two"></div>

      {/* Main Layout */}
      <div className="login-layout">
        {/* ================= LEFT SIDE ================= */}
        <section className="login-showcase">
          <div className="showcase-top">
            <div className="nexa-logo">
              <span>N</span>
            </div>

            <div>
              <h2>NexaHome</h2>
              <p>AI Customer Support</p>
            </div>
          </div>

          <div className="showcase-content">
            <div className="eyebrow">
              <span className="status-dot"></span>
              AI SUPPORT PLATFORM
            </div>

            <h1>
              Support that
              <br />
              <span>thinks ahead.</span>
            </h1>

            <p className="showcase-description">
              Resolve customer questions faster with an intelligent multi-agent
              support system powered by AI and your organization&apos;s
              knowledge base.
            </p>

            <div className="feature-list">
              <div className="feature-item">
                <div className="feature-icon">✦</div>
                <div>
                  <strong>Intelligent Routing</strong>
                  <span>
                    Every query is automatically sent to the right AI agent.
                  </span>
                </div>
              </div>

              <div className="feature-item">
                <div className="feature-icon">⌁</div>
                <div>
                  <strong>Knowledge-Aware Answers</strong>
                  <span>
                    Responses grounded in your trusted support documents.
                  </span>
                </div>
              </div>

              <div className="feature-item">
                <div className="feature-icon">◉</div>
                <div>
                  <strong>Secure by Design</strong>
                  <span>Protected authentication with token-based access.</span>
                </div>
              </div>
            </div>
          </div>

          <div className="showcase-footer">
            <span>© 2026 NexaHome AI</span>
            <span className="footer-line"></span>
            <span>Intelligent. Secure. Human-centered.</span>
          </div>
        </section>

        {/* ================= RIGHT SIDE ================= */}
        <section className="login-panel">
          <div className="login-card">
            <div className="mobile-brand">
              <div className="nexa-logo small">
                <span>N</span>
              </div>

              <div>
                <strong>NexaHome</strong>
                <span>AI Customer Support</span>
              </div>
            </div>

            <div className="card-header">
              <div className="welcome-badge">
                <span>✦</span>
                Welcome back
              </div>

              <h2>Sign in to NexaHome</h2>

              <p>Access your intelligent customer support workspace.</p>
            </div>

            <form onSubmit={handleLogin}>
              <div className="form-group">
                <label htmlFor="email">Email address</label>

                <div className="input-container">
                  <span className="input-icon">@</span>

                  <input
                    id="email"
                    type="email"
                    placeholder="you@example.com"
                    value={email}
                    onChange={(e) => setEmail(e.target.value)}
                    autoComplete="email"
                  />
                </div>
              </div>

              <div className="form-group">
                <div className="password-label">
                  <label htmlFor="password">Password</label>

                  <button
                    type="button"
                    className="forgot-btn"
                    onClick={() =>
                      setError("Password recovery will be available soon.")
                    }
                  >
                    Forgot password?
                  </button>
                </div>

                <div className="input-container">
                  <span className="input-icon">●</span>

                  <input
                    id="password"
                    type={showPassword ? "text" : "password"}
                    placeholder="Enter your password"
                    value={password}
                    onChange={(e) => setPassword(e.target.value)}
                    autoComplete="current-password"
                  />

                  <button
                    type="button"
                    className="password-toggle"
                    onClick={() => setShowPassword(!showPassword)}
                    aria-label="Toggle password visibility"
                  >
                    {showPassword ? "Hide" : "Show"}
                  </button>
                </div>
              </div>

              {error && (
                <div className="login-error">
                  <span>!</span>
                  {error}
                </div>
              )}

              <button type="submit" className="login-button" disabled={loading}>
                {loading ? (
                  <>
                    <span className="spinner"></span>
                    Signing you in...
                  </>
                ) : (
                  <>
                    Sign in
                    <span className="arrow">→</span>
                  </>
                )}
              </button>
            </form>

            <div className="secure-note">
              <span className="lock-icon">⌾</span>

              <div>
                <strong>Secure authentication</strong>
                <span>Your session is protected with JWT.</span>
              </div>
            </div>

            <div className="login-divider">
              <span>POWERED BY NEXAHOME AI</span>
            </div>
          </div>
        </section>
      </div>
    </div>
  );
}

export default Login;
