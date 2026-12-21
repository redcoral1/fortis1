import { useEffect, useState } from 'react';
import { getConsent, getPreferences, updateConsent, updatePreferences } from '../services/api.js';

const INITIAL_FORM = {
  personalization_allowed: false,
  notification_targeting_allowed: false,
  preferred_unit_id: '',
  online_consultation_preferred: false
};

export default function ConsentPage() {
  const [formData, setFormData] = useState(INITIAL_FORM);
  const [loading, setLoading] = useState(true);
  const [saving, setSaving] = useState(false);
  const [error, setError] = useState('');
  const [success, setSuccess] = useState('');

  const loadSettings = async () => {
    setLoading(true);
    setError('');
    try {
      const [consent, preferences] = await Promise.all([getConsent(), getPreferences()]);
      setFormData({
        personalization_allowed: Boolean(consent?.personalization_allowed),
        notification_targeting_allowed: Boolean(consent?.notification_targeting_allowed),
        preferred_unit_id: preferences?.preferred_unit_id == null ? '' : String(preferences.preferred_unit_id),
        online_consultation_preferred: Boolean(preferences?.online_consultation_preferred)
      });
    } catch (requestError) {
      setError(requestError?.message || 'We could not load your privacy settings. Please try again.');
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    loadSettings();
  }, []);

  const handleChange = (e) => {
    const { name, value, type, checked } = e.target;
    setFormData((prev) => ({
      ...prev,
      [name]: type === "checkbox" ? checked : value,
    }));
    setSuccess('');
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError('');
    setSuccess('');
    const unitText = formData.preferred_unit_id.trim();
    const unitId = unitText === '' ? null : Number(unitText);
    if (unitId !== null && (!Number.isInteger(unitId) || unitId < 1)) {
      setError('Enter a valid positive unit ID, or leave the field blank.');
      return;
    }

    setSaving(true);
    try {
      await updateConsent({
        personalization_allowed: formData.personalization_allowed,
        notification_targeting_allowed: formData.notification_targeting_allowed
      });
      await updatePreferences({
        preferred_unit_id: unitId,
        online_consultation_preferred: formData.online_consultation_preferred
      });
      setSuccess('Your consent and search preferences have been saved.');
    } catch (requestError) {
      setError(requestError?.message || 'We could not save all of your settings. Please try again.');
    } finally {
      setSaving(false);
    }
  };

  if (loading) {
    return <div className="page-state" role="status" data-testid="consent-loading">Loading your settings…</div>;
  }

  if (error && !formData) {
    return (
      <section className="page-state state-panel" aria-labelledby="consent-error-title">
        <h2 id="consent-error-title">Settings unavailable</h2>
        <p role="alert">{error}</p>
        <button className="secondary-button" type="button" data-testid="consent-retry" onClick={loadSettings}>Try again</button>
      </section>
    );
  }

  return (
    <section className="page-content consent-page" data-testid="consent-page">
      <header className="page-header">
        <div>
          <p className="eyebrow">Privacy &amp; preferences</p>
          <h1 className="page-title">Consent</h1>
          <p className="page-intro">Choose whether your activity can be used to tailor your Fortis experience.</p>
        </div>
      </header>
      {error && <p className="inline-error" role="alert" data-testid="consent-error">{error}</p>}
      {success && <p className="success-message" role="status" data-testid="consent-success">{success}</p>}
      <form className="settings-form" onSubmit={handleSubmit} data-testid="consent-form">
        <section className="settings-section" aria-labelledby="consent-controls-title">
          <h2 id="consent-controls-title">Data use controls</h2>
          <p className="section-description">These choices control personalization and notification targeting.</p>
          <label className="setting-row" htmlFor="personalization-allowed">
            <span className="setting-copy">
              <strong>Personalized recommendations</strong>
              <span>Allow relevant services and content to be suggested using your activity.</span>
            </span>
            <input
              className="setting-checkbox"
              id="personalization-allowed"
              data-testid="consent-personalization"
              type="checkbox"
              name="personalization_allowed"
              checked={formData.personalization_allowed}
              onChange={handleChange}
            />
          </label>
          <label className="setting-row" htmlFor="notification-targeting-allowed">
            <span className="setting-copy">
              <strong>Notification targeting</strong>
              <span>Allow eligible, consent-controlled notifications to be tailored to your interests.</span>
            </span>
            <input
              className="setting-checkbox"
              id="notification-targeting-allowed"
              data-testid="consent-notifications"
              type="checkbox"
              name="notification_targeting_allowed"
              checked={formData.notification_targeting_allowed}
              onChange={handleChange}
            />
          </label>
        </section>
        <section className="settings-section" aria-labelledby="search-preferences-title">
          <h2 id="search-preferences-title">Search preferences</h2>
          <p className="section-description">Use a preferred unit to help prioritize nearby catalog results.</p>
          <label className="field-label" htmlFor="preferred-unit-id">Preferred unit ID <span className="optional-label">Optional</span></label>
          <input
            className="text-input unit-input"
            id="preferred-unit-id"
            data-testid="consent-preferred-unit"
            type="number"
            min="1"
            step="1"
            name="preferred_unit_id"
            value={formData.preferred_unit_id}
            onChange={handleChange}
            inputMode="numeric"
          />
          <label className="setting-row" htmlFor="online-consultation-preferred">
            <span className="setting-copy">
              <strong>Prefer online consultations</strong>
              <span>Keep online consultation options in mind when available.</span>
            </span>
            <input
              className="setting-checkbox"
              id="online-consultation-preferred"
              data-testid="consent-online-preference"
              type="checkbox"
              name="online_consultation_preferred"
              checked={formData.online_consultation_preferred}
              onChange={handleChange}
            />
          </label>
        </section>
        <div className="form-actions">
          <button className="primary-button" type="submit" data-testid="consent-save" disabled={saving}>
            {saving ? 'Saving…' : 'Save preferences'}
          </button>
        </div>
      </form>
    </section>
  );
}
