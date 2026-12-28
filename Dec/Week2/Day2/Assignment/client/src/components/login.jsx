
import { useState } from "react";
import "./login.css";

function Login({ onSignup }) {
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [showPassword, setShowPassword] = useState(false);
  const [message, setMessage] = useState("");
  const [loading, setLoading] = useState(false);

  const handleLogin = async (e) => {
    e.preventDefault();
    setMessage("");
    setLoading(true);

    try {
      const response = await fetch("http://127.0.0.1:8000/api/login/", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({ email, password }),
      });

      const data = await response.json();

      if (!response.ok) {
        setMessage(data.error || "Invalid email or password.");
        return;
      }

      localStorage.setItem("token", data.token);
      localStorage.setItem("username", data.username);

      setMessage("Welcome back, " + data.username + "!");
    } catch {
      setMessage("Server connection failed. Please start Django server.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="sprout-page">

      <section className="sprout-left">
        <div className="sprout-brand">Sprout</div>

        <div className="sprout-heading">
          <h1>
            Every big thing
            <br />
            starts small
          </h1>

          <p>Log in and continue growing.</p>
        </div>
      </section>

      <section className="sprout-right">
        <div className="sprout-card">

          <h2>Log in to your account</h2>

          <form onSubmit={handleLogin}>

            <div className="sprout-field">
              <label>Email address</label>

              <div className="sprout-input">
                <span>✉</span>

                <input
                  type="email"
                  placeholder="Enter your email"
                  value={email}
                  onChange={(e) => setEmail(e.target.value)}
                  required
                />
              </div>
            </div>

            <div className="sprout-field">
              <label>Password</label>

              <div className="sprout-input">
                <span>♙</span>

                <input
                  type={showPassword ? "text" : "password"}
                  placeholder="Enter your password"
                  value={password}
                  onChange={(e) => setPassword(e.target.value)}
                  required
                />

                <button
                  type="button"
                  className="show-password"
                  onClick={() => setShowPassword(!showPassword)}
                >
                  {showPassword ? "Hide" : "Show"}
                </button>
              </div>

              <div className="forgot-password">
                <button
                  type="button"
                  onClick={() =>
                    setMessage("Please contact support to reset your password.")
                  }
                >
                  Forgot your password?
                </button>
              </div>
            </div>

            <button
              type="submit"
              className="sprout-login-btn"
              disabled={loading}
            >
              {loading ? "Logging in..." : "Log in"}
            </button>

            {message && (
              <p className="sprout-message">{message}</p>
            )}

          </form>

          <div className="sprout-divider">
            <span></span>
            <p>or</p>
            <span></span>
          </div>

          <button
            type="button"
            className="sprout-google-btn"
            onClick={() => setMessage("Google login is not configured yet.")}
          >
            <strong>G</strong>
            Continue with Google
          </button>

          <p className="sprout-signup">
            Don't have an account?{" "}
            <button type="button" onClick={onSignup}>
              Sign up
            </button>
          </p>

        </div>
      </section>

    </div>
  );
}

export default Login;



