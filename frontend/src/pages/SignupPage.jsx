import { useState } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { setAccessToken, signup } from '../services/api.js';

const INITIAL_FORM = {
  email: '',
  password: ''
};

export default function SignupPage({ onAuthenticated }) {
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
    if (formData.password.length < 12 || formData.password.length > 128) {
      setError('Your password must be between 12 and 128 characters.');
      return;
    }

    setSubmitting(true);
    try {
      const response = await signup({ email, password: formData.password });
      if (!response || typeof response.access_token !== 'string') {
        throw new Error('We could not create your account. Please try again.');
      }
      setAccessToken(response.access_token);
      if (typeof onAuthenticated === 'function') {
        onAuthenticated(response);
      }
      navigate('/', { replace: true });
    } catch (requestError) {
      setError(requestError?.message || 'Sign up failed. Please try again.');
    } finally {
      setSubmitting(false);
    }
  };

  return (
    <section className="page-content auth-page signup-page" data-testid="signup-page">
      <header className="page-header">
        <div>
          <p className="eyebrow">Create your account</p>
          <h1 className="page-title">Sign up</h1>
          <p className="page-intro">Create an account to save your preferences and explore your Fortis care experience.</p>
        </div>
      </header>

      <form className="auth-form" onSubmit={handleSubmit} data-testid="signup-form" noValidate>
        {error && <p className="inline-error" role="alert" data-testid="signup-error">{error}</p>}
        <div className="form-field">
          <label className="field-label" htmlFor="signup-email">Email address</label>
          <input
            className="text-input"
            id="signup-email"
            data-testid="signup-email"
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
          <label className="field-label" htmlFor="signup-password">Password</label>
          <input
            className="text-input"
            id="signup-password"
            data-testid="signup-password"
            type="password"
            name="password"
            value={formData.password}
            onChange={handleChange}
            autoComplete="new-password"
            minLength={12}
            maxLength={128}
            required
            aria-describedby="signup-password-help"
          />
          <p className="field-help" id="signup-password-help">Use 12–128 characters.</p>
        </div>
        <div className="auth-form-actions">
          <button className="primary-button" type="submit" data-testid="signup-submit" disabled={submitting}>
            {submitting ? 'Creating account…' : 'Create account'}
          </button>
        </div>
      </form>

      <p className="auth-secondary" data-testid="signup-login-prompt">
        Already have an account? <Link className="text-link" to="/login">Sign in</Link>
      </p>
    </section>
  );
}
