import React, { useState } from 'react';
import { useHistory } from 'react-router-dom';
import './login.css';

interface LoginFormProps {
  onLoginSuccess: () => void;
}

const LoginForm: React.FC<LoginFormProps> = ({ onLoginSuccess }) => {
  const [username, setUsername] = useState<string>('');
  const [password, setPassword] = useState<string>('');
  const [rememberMe, setRememberMe] = useState<boolean>(false);
  const [errors, setErrors] = useState<{ [key: string]: string }>({});
  const history = useHistory();

  const handleSubmit = async (event: React.FormEvent<HTMLFormElement>) => {
    event.preventDefault();
    setErrors({});

    const response = await fetch('/api/auth/login', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({ username, password, rememberMe }),
    });

    const data = await response.json();

    if (response.ok) {
      onLoginSuccess();
      history.push('/dashboard');
    } else {
      if (data.errors) {
        setErrors(data.errors);
      } else {
        setErrors({ general: 'Unauthorized. Please check your credentials.' });
      }
    }
  };

  return (
    <form onSubmit={handleSubmit}>
      <div className={`form-group ${errors.username ? 'error' : ''}`}>
        <label htmlFor="username">Username</label>
        <input
          type="text"
          id="username"
          value={username}
          onChange={(e) => setUsername(e.target.value)}
        />
        {errors.username && <span className="error-message">{errors.username}</span>}
      </div>
      <div className={`form-group ${errors.password ? 'error' : ''}`}>
        <label htmlFor="password">Password</label>
        <input
          type="password"
          id="password"
          value={password}
          onChange={(e) => setPassword(e.target.value)}
        />
        {errors.password && <span className="error-message">{errors.password}</span>}
      </div>
      <div className={`form-group ${errors.rememberMe ? 'error' : ''}`}>
        <label>
          <input
            type="checkbox"
            checked={rememberMe}
            onChange={(e) => setRememberMe(e.target.checked)}
          />
          Remember Me
        </label>
      </div>
      {errors.general && <div className="error-message">{errors.general}</div>}
      <button type="submit">Login</button>
    </form>
  );
};

export default LoginForm;