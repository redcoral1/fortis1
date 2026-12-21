import { useEffect, useState } from 'react';
import { getPreferences, recordSearchClick, searchCatalog } from '../services/api.js';
import SearchResults from '../components/SearchResults.jsx';

const INITIAL_FORM = {
  q: '',
  preferred_unit_id: '',
  include_content: true
};

export default function SearchPage() {
  const [formData, setFormData] = useState(INITIAL_FORM);
  const [results, setResults] = useState(null);
  const [loading, setLoading] = useState(false);
  const [preferencesLoading, setPreferencesLoading] = useState(true);
  const [error, setError] = useState('');
  const [validationError, setValidationError] = useState('');
  const [clickPendingId, setClickPendingId] = useState(null);
  const [clickError, setClickError] = useState('');
  const [clickMessage, setClickMessage] = useState('');

  useEffect(() => {
    let active = true;
    getPreferences()
      .then((preferences) => {
        if (active && preferences?.preferred_unit_id != null) {
          setFormData((prev) => ({
            ...prev,
            preferred_unit_id: String(preferences.preferred_unit_id)
          }));
        }
      })
      .catch(() => {
        // Search remains available if preference lookup is unavailable.
      })
      .finally(() => {
        if (active) setPreferencesLoading(false);
      });
    return () => {
      active = false;
    };
  }, []);

  const handleChange = (e) => {
    const { name, value, type, checked } = e.target;
    setFormData((prev) => ({
      ...prev,
      [name]: type === "checkbox" ? checked : value,
    }));
    setValidationError('');
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError('');
    setValidationError('');
    setClickError('');
    setClickMessage('');
    const query = formData.q.trim();
    if (!query || query.length > 500) {
      setValidationError('Enter a search term between 1 and 500 characters.');
      return;
    }

    const unitText = formData.preferred_unit_id.trim();
    const preferredUnitId = unitText === '' ? null : Number(unitText);
    if (preferredUnitId !== null && (!Number.isInteger(preferredUnitId) || preferredUnitId < 1)) {
      setValidationError('Enter a valid positive preferred unit ID, or leave the field blank.');
      return;
    }

    setLoading(true);
    setResults(null);
    try {
      const response = await searchCatalog({
        q: query,
        preferred_unit_id: preferredUnitId,
        include_content: formData.include_content
      });
      setResults(response ?? null);
    } catch (requestError) {
      setError(requestError?.message || 'Search is temporarily unavailable. Please try again.');
    } finally {
      setLoading(false);
    }
  };

  const handleResultClick = async (item, category) => {
    if (results?.search_id == null) return;
    const pendingKey = `${category}:${item.id}`;
    setClickPendingId(pendingKey);
    setClickError('');
    setClickMessage('');
    try {
      await recordSearchClick(results.search_id, {
        entity_type: category,
        entity_id: item.id
      });
      setClickMessage(`Selection recorded for ${item.name ?? 'this result'}.`);
    } catch (requestError) {
      setClickError(requestError?.message || 'This selection could not be recorded. Please try again.');
    } finally {
      setClickPendingId(null);
    }
  };

  return (
    <section className="page-content search-page" data-testid="search-page">
      <header className="page-header">
        <div>
          <p className="eyebrow">Find care</p>
          <h1 className="page-title">Search</h1>
          <p className="page-intro">Search doctors, departments, services, packages, and Fortis health content.</p>
        </div>
      </header>

      <form className="search-form" onSubmit={handleSubmit} data-testid="catalog-search-form" noValidate>
        <div className="search-form-main">
          <label className="field-label" htmlFor="catalog-search-query">What care are you looking for?</label>
          <div className="search-input-row">
            <input
              className="text-input search-query-input"
              id="catalog-search-query"
              data-testid="catalog-search-query"
              type="search"
              name="q"
              value={formData.q}
              onChange={handleChange}
              placeholder="Try cardiology or heart pain"
              maxLength={500}
              autoComplete="off"
              required
            />
            <button className="primary-button search-submit" type="submit" data-testid="catalog-search-submit" disabled={loading}>
              {loading ? 'Searching…' : 'Search'}
            </button>
          </div>
        </div>
        <div className="search-options">
          <div className="search-location-field">
            <label className="field-label" htmlFor="catalog-preferred-unit">Preferred unit ID</label>
            <input
              className="text-input unit-input"
              id="catalog-preferred-unit"
              data-testid="catalog-preferred-unit"
              type="number"
              min="1"
              step="1"
              name="preferred_unit_id"
              value={formData.preferred_unit_id}
              onChange={handleChange}
              inputMode="numeric"
              aria-describedby="catalog-preferred-unit-help"
            />
            <p className="field-help" id="catalog-preferred-unit-help">
              {preferencesLoading ? 'Loading your saved preference…' : 'Results use this unit preference when available.'}
            </p>
          </div>
          <label className="setting-row search-content-toggle" htmlFor="catalog-include-content">
            <span className="setting-copy">
              <strong>Include health content</strong>
              <span>Search Fortis articles and videos too.</span>
            </span>
            <input
              className="setting-checkbox"
              id="catalog-include-content"
              data-testid="catalog-include-content"
              type="checkbox"
              name="include_content"
              checked={formData.include_content}
              onChange={handleChange}
            />
          </label>
        </div>
        {validationError && <p className="inline-error" role="alert" data-testid="catalog-search-validation">{validationError}</p>}
      </form>

      {loading && <div className="page-state" role="status" data-testid="catalog-search-loading">Searching the Fortis catalog…</div>}
      {!loading && error && (
        <section className="state-panel page-state" aria-labelledby="catalog-search-error-title">
          <h2 id="catalog-search-error-title">Search unavailable</h2>
          <p className="inline-error" role="alert" data-testid="catalog-search-error">{error}</p>
          <button className="secondary-button" type="button" data-testid="catalog-search-retry" onClick={handleSubmit}>
            Try again
          </button>
        </section>
      )}
      {!loading && !error && clickMessage && (
        <p className="success-message" role="status" data-testid="search-click-success">{clickMessage}</p>
      )}
      {!loading && !error && results && (
        <section className="search-output" aria-label="Catalog search results" data-testid="catalog-search-output">
          <div className="section-heading">
            <div>
              <h2>Results for “{results.query ?? formData.q.trim()}”</h2>
              <p className="section-description">Care options are grouped by category and prioritized by available location relevance.</p>
            </div>
          </div>
          <SearchResults
            groups={results.groups}
            searchId={results.search_id}
            sampleData={Boolean(results.sample_data)}
            onResultClick={handleResultClick}
            clickPendingId={clickPendingId}
            clickError={clickError}
          />
        </section>
      )}
      {!loading && !error && !results && (
        <div className="search-intro state-panel" data-testid="catalog-search-prompt">
          <h2>Start with a symptom, specialty, or service</h2>
          <p>For example, search “heart pain” to explore relevant departments and care options.</p>
        </div>
      )}
    </section>
  );
}
