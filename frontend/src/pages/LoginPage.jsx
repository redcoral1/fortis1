import { useState } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { login, setAccessToken } from '../services/api.js';

const INITIAL_FORM = {
  email: '',
  password: ''
};

export default function LoginPage({ onAuthenticated }) {
  const [formData, setFormData] = useState(INITIAL_FORM);
  const [error, setError] = useState('');
  const [submitting, setSubmitting] = useState(false);
  const navigate = useNavigate();

  const handleChange = (e) => {
    const { name, value, type, checked } = e.target;
    setFormData((prev) => ({
      ...prev,
      [name]: type === "checkbox" ? checked : value,
    }));
    setError('');
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError('');

    const email = formData.email.trim();
    if (!email || email.length > 320 || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) {
      setError('Enter a valid email address.');
      return;
    }
    if (!formData.password || formData.password.length > 128) {
      setError('Enter your password.');
      return;
    }

    setSubmitting(true);
    try {
      const response = await login({ email, password: formData.password });
      if (!response || typeof response.access_token !== 'string') {
        throw new Error('We could not sign you in. Please try again.');
      }
      setAccessToken(response.access_token);
      if (typeof onAuthenticated === 'function') {
        onAuthenticated(response);
      }
      navigate('/', { replace: true });
    } catch (requestError) {
      setError(requestError?.message || 'Sign in failed. Check your details and try again.');
    } finally {
      setSubmitting(false);
    }
  };

  return (
    <section className="page-content auth-page" data-testid="login-page">
      <header className="page-header">
        <div>
          <p className="eyebrow">Welcome back</p>
          <h1 className="page-title">Login</h1>
          <p className="page-intro">Sign in to continue to your Fortis care experience.</p>
        </div>
      </header>

      <form className="auth-form" onSubmit={handleSubmit} data-testid="login-form" noValidate>
        {error && <p className="inline-error" role="alert" data-testid="login-error">{error}</p>}
        <div className="form-field">
          <label className="field-label" htmlFor="login-email">Email address</label>
          <input
            className="text-input"
            id="login-email"
            data-testid="login-email"
            type="email"
            name="email"
            value={formData.email}
            onChange={handleChange}
            autoComplete="email"
            maxLength={320}
            required
          />
        </div>
        <div className="form-field">
          <label className="field-label" htmlFor="login-password">Password</label>
          <input
            className="text-input"
            id="login-password"
            data-testid="login-password"
            type="password"
            name="password"
            value={formData.password}
            onChange={handleChange}
            autoComplete="current-password"
            maxLength={128}
            required
          />
        </div>
        <div className="auth-form-actions">
          <button className="primary-button" type="submit" data-testid="login-submit" disabled={submitting}>
            {submitting ? 'Signing in…' : 'Sign in'}
          </button>
          <Link className="text-link" to="/password-reset">Forgot password?</Link>
        </div>
      </form>

      <p className="auth-secondary" data-testid="login-signup-prompt">
        New to Fortis? <Link className="text-link" to="/signup">Create an account</Link>
      </p>
    </section>
  );
}
