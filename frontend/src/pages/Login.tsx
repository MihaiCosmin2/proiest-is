import React, { useState } from "react";
import { Box, Button, TextField, Typography, Paper } from "@mui/material";
import { useNavigate } from "react-router-dom";
import { useAuth } from "../context/AuthContext";
import ReCaptcha from "../components/ReCaptcha";

const Login: React.FC = () => {
  const [formData, setFormData] = useState({ email: "", password: "" });
  const [error, setError] = useState<string | null>(null);
  const navigate = useNavigate();
  const [captchaToken, setCaptchaToken] = useState<string | null>(null);
  const { setAccessToken } = useAuth(); // 🔑 update access token in context

  const handleChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    setFormData({ ...formData, [e.target.name]: e.target.value });
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setError(null);
    
    if (!captchaToken) {
      alert("Please verify you are not a robot.");
      return;
    }
    
    try {
      const body = new URLSearchParams();
      body.append("username", formData.email);
      body.append("password", formData.password);

      const res = await fetch("/api/login", {
        method: "POST",
        headers: { 
          "Content-Type": "application/x-www-form-urlencoded", 
          "X-Captcha-Token": captchaToken
        },
        body,
        credentials: "include", // 🔑 refresh cookie comes from backend
      });

      if (res.ok) {
        const data = await res.json();
        setAccessToken(data.access_token); // 🔑 save access token in context
        navigate("/"); // redirect to home (or dashboard)
      } else {
        const err = await res.json();
        setError(err.detail || "Login failed");
      }
    } catch (err) {
      setError("Network error");
    }
  };

  return (
    <Box display="flex" justifyContent="center" alignItems="center" minHeight="80vh">
      <Paper sx={{ p: 4, maxWidth: 400, width: "100%" }}>
        <Typography variant="h5" gutterBottom>
          Login
        </Typography>
        <form onSubmit={handleSubmit}>
          <TextField
            label="Email"
            name="email"
            type="email"
            fullWidth
            margin="normal"
            value={formData.email}
            onChange={handleChange}
            required
          />
          <TextField
            label="Password"
            name="password"
            type="password"
            fullWidth
            margin="normal"
            value={formData.password}
            onChange={handleChange}
            required
          />
          <Box sx={{ mt: 2, mb: 2 }}>
            <ReCaptcha onChange={(token) => setCaptchaToken(token)} />
          </Box>
          {error && (
            <Typography color="error" variant="body2" sx={{ mt: 1 }}>
              {error}
            </Typography>
          )}
          <Button
            type="submit"
            variant="contained"
            color="primary"
            fullWidth
            sx={{ mt: 2 }}
            disabled={!captchaToken} // ✅ only enabled if captcha solved
          >
            Login
          </Button>
        </form>
      </Paper>
    </Box>
  );
};

export default Login;
