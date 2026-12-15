
import { useState } from "react";
import api from "../services/api";
import { useNavigate } from "react-router-dom";

export default function Register() {
  const [user, setUser] = useState({
    name: "",
    email: "",
    password: ""
  });

  const [message, setMessage] = useState("");
  const [error, setError] = useState("");
  const [saving, setSaving] = useState(false);

  const navigate = useNavigate();

  function handleChange(e) {
    setUser({
      ...user,
      [e.target.name]: e.target.value
    });
  }

  async function handleSubmit(e) {
    e.preventDefault();

    setMessage("");
    setError("");
    setSaving(true);

    try {
      await api.post("/auth/register", user);

      setMessage("Account created successfully!");

      setUser({
        name: "",
        email: "",
        password: ""
      });

      navigate("/login");

    } catch (err) {
      const detail = err.response?.data?.detail;

      if (Array.isArray(detail)) {
        setError(detail.map((item) => item.msg).join(" "));
      } else {
        setError(
          typeof detail === "string"
            ? detail
            : "Registration failed. Please try again."
        );
      }
    } finally {
      setSaving(false);
    }
  }

  return (
    <div className="auth-container">
      <div className="auth-card">

        <form onSubmit={handleSubmit}>
          <h1>Create an account</h1>

          <label>Name</label>
          <input
            type="text"
            name="name"
            placeholder="Enter your name"
            value={user.name}
            onChange={handleChange}
            required
            minLength={2}
          />

          <label>Email</label>
          <input
            type="email"
            name="email"
            placeholder="Enter your email"
            value={user.email}
            onChange={handleChange}
            required
          />

          <label>Password</label>
          <input
            type="password"
            name="password"
            placeholder="Enter your password"
            value={user.password}
            onChange={handleChange}
            required
            minLength={8}
          />

          <button
            type="submit"
            className="submit-btn"
            disabled={saving}
          >
            {saving ? "Registering..." : "Register"}
          </button>

          {message && <p role="status">{message}</p>}
          {error && <p role="alert">{error}</p>}

        </form>

      </div>
    </div>
  );
}
