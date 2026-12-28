
import { useState } from "react";
import "./login.css";

function Register({ onLogin }) {
  const [username, setUsername] = useState("");
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [confirmPassword, setConfirmPassword] = useState("");
  const [showPassword, setShowPassword] = useState(false);
  const [message, setMessage] = useState("");
  const [loading, setLoading] = useState(false);

  const handleRegister = async (e) => {
    e.preventDefault();
    setMessage("");

    if (password !== confirmPassword) {
      setMessage("Passwords do not match!");
      return;
    }

    if (password.length < 8) {
      setMessage("Password must be at least 8 characters.");
      return;
    }

    setLoading(true);

    try {
      const response = await fetch("http://127.0.0.1:8000/api/register/", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          username,
          email,
          password,
        }),
      });

      const data = await response.json();

      if (!response.ok) {
        const errorMessage = Object.values(data).flat().join(" ");
        setMessage(errorMessage || "Registration failed.");
        return;
      }

      setMessage("Registration successful! Please log in.");

      setUsername("");
      setEmail("");
      setPassword("");
      setConfirmPassword("");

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

          <p>Create an account and start growing.</p>
        </div>
      </section>

      <section className="sprout-right">
        <div className="sprout-card">

          <h2>Create your account</h2>

          <form onSubmit={handleRegister}>

            <div className="sprout-field">
              <label>Username</label>
              <div className="sprout-input">
                <span>♙</span>
                <input
                  type="text"
                  placeholder="Enter your username"
                  value={username}
                  onChange={(e) => setUsername(e.target.value)}
                  required
                />
              </div>
            </div>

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
                  placeholder="Create a password"
                  value={password}
                  onChange={(e) => setPassword(e.target.value)}
                  required
                  minLength={8}
                />
                <button
                  type="button"
                  className="show-password"
                  onClick={() => setShowPassword(!showPassword)}
                >
                  {showPassword ? "Hide" : "Show"}
                </button>
              </div>
            </div>

            <div className="sprout-field">
              <label>Confirm password</label>
              <div className="sprout-input">
                <span>🔒</span>
                <input
                  type={showPassword ? "text" : "password"}
                  placeholder="Confirm your password"
                  value={confirmPassword}
                  onChange={(e) => setConfirmPassword(e.target.value)}
                  required
                />
              </div>
            </div>

            <button
              type="submit"
              className="sprout-login-btn"
              disabled={loading}
            >
              {loading ? "Creating account..." : "Create account"}
            </button>

            {message && (
              <p className="sprout-message">{message}</p>
            )}

          </form>

          <p className="sprout-signup">
            Already have an account?{" "}
            <button type="button" onClick={onLogin}>
              Log in
            </button>
          </p>

        </div>
      </section>

    </div>
  );
}

export default Register;

