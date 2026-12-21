import { useState } from 'react';
import { Link } from 'react-router-dom';
import { confirmPasswordReset, requestPasswordReset } from '../services/api.js';

const INITIAL_FORM = {
  email: '',
  token: '',
  new_password: ''
};

export default function PasswordResetPage() {
  const [formData, setFormData] = useState(INITIAL_FORM);
  const [mode, setMode] = useState('request');
  const [submitting, setSubmitting] = useState(false);
  const [error, setError] = useState('');
  const [success, setSuccess] = useState('');
  const [deliveryAvailable, setDeliveryAvailable] = useState(null);

  const handleChange = (e) => {
    const { name, value, type, checked } = e.target;
    setFormData((prev) => ({
      ...prev,
      [name]: type === "checkbox" ? checked : value,
    }));
    setError('');
    setSuccess('');
  };

  const handleModeChange = (nextMode) => {
    setMode(nextMode);
    setError('');
    setSuccess('');
    setDeliveryAvailable(null);
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError('');
    setSuccess('');

    if (mode === 'request') {
      const email = formData.email.trim();
      if (!email || email.length > 320 || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) {
        setError('Enter a valid email address.');
        return;
      }

      setSubmitting(true);
      try {
        const response = await requestPasswordReset({ email });
        setSuccess(response?.message ?? 'If an account with that email exists, reset instructions will be sent.');
        setDeliveryAvailable(Boolean(response?.delivery_available));
      } catch (requestError) {
        setError(requestError?.message || 'We could not process your request. Please try again.');
      } finally {
        setSubmitting(false);
      }
      return;
    }

    const token = formData.token.trim();
    if (token.length < 32 || token.length > 512) {
      setError('Enter a valid reset token.');
      return;
    }
    if (formData.new_password.length < 12 || formData.new_password.length > 128) {
      setError('Your new password must be between 12 and 128 characters.');
      return;
    }

    setSubmitting(true);
    try {
      const response = await confirmPasswordReset({
        token,
        new_password: formData.new_password
      });
      setSuccess(response?.message ?? 'Your password has been updated.');
      setFormData((prev) => ({ ...prev, token: '', new_password: '' }));
    } catch (requestError) {
      setError(requestError?.message || 'We could not update your password. Check the token and try again.');
    } finally {
      setSubmitting(false);
    }
  };

  return (
    <section className="page-content auth-page password-reset-page" data-testid="password-reset-page">
      <header className="page-header">
        <div>
          <p className="eyebrow">Account access</p>
          <h1 className="page-title">Password reset</h1>
          <p className="page-intro">Request reset instructions or set a new password with your single-use token.</p>
        </div>
      </header>

      <div className="mode-tabs" role="group" aria-label="Password reset action">
        <button
          className={`mode-tab${mode === 'request' ? ' is-active' : ''}`}
          type="button"
          data-testid="password-reset-request-mode"
          aria-pressed={mode === 'request'}
          onClick={() => handleModeChange('request')}
        >
          Request instructions
        </button>
        <button
          className={`mode-tab${mode === 'confirm' ? ' is-active' : ''}`}
          type="button"
          data-testid="password-reset-confirm-mode"
          aria-pressed={mode === 'confirm'}
          onClick={() => handleModeChange('confirm')}
        >
          Set a new password
        </button>
      </div>

      <form className="auth-form" onSubmit={handleSubmit} data-testid="password-reset-form" noValidate>
        {error && <p className="inline-error" role="alert" data-testid="password-reset-error">{error}</p>}
        {success && <p className="success-message" role="status" data-testid="password-reset-success">{success}</p>}

        {mode === 'request' ? (
          <div className="form-field">
            <label className="field-label" htmlFor="reset-email">Email address</label>
            <input
              className="text-input"
              id="reset-email"
              data-testid="password-reset-email"
              type="email"
              name="email"
              value={formData.email}
              onChange={handleChange}
              autoComplete="email"
              maxLength={320}
              required
            />
            {deliveryAvailable === false && (
              <p className="section-description" data-testid="password-reset-delivery-note">
                Email delivery is not configured. For privacy, the response does not indicate whether an account exists.
              </p>
            )}
          </div>
        ) : (
          <>
            <div className="form-field">
              <label className="field-label" htmlFor="reset-token">Reset token</label>
              <input
                className="text-input"
                id="reset-token"
                data-testid="password-reset-token"
                type="text"
                name="token"
                value={formData.token}
                onChange={handleChange}
                minLength={32}
                maxLength={512}
                autoComplete="one-time-code"
                required
              />
            </div>
            <div className="form-field">
              <label className="field-label" htmlFor="reset-new-password">New password</label>
              <input
                className="text-input"
                id="reset-new-password"
                data-testid="password-reset-new-password"
                type="password"
                name="new_password"
                value={formData.new_password}
                onChange={handleChange}
                minLength={12}
                maxLength={128}
                autoComplete="new-password"
                required
              />
              <p className="field-help">Use 12–128 characters.</p>
            </div>
          </>
        )}

        <div className="auth-form-actions">
          <button className="primary-button" type="submit" data-testid="password-reset-submit" disabled={submitting}>
            {submitting ? 'Please wait…' : mode === 'request' ? 'Request reset' : 'Update password'}
          </button>
          <Link className="text-link" to="/login">Return to sign in</Link>
        </div>
      </form>
    </section>
  );
}
