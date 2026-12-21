import { useCallback, useEffect, useState } from 'react';
import { getHome } from '../services/api.js';
import SampleDataLabel from '../components/SampleDataLabel.jsx';

export default function HomePage() {
  const [home, setHome] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  const loadHome = useCallback(async () => {
    setLoading(true);
    setError('');
    try {
      const response = await getHome();
      setHome(response ?? null);
    } catch (requestError) {
      setError(requestError?.message || 'We could not load your home content. Please try again.');
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    loadHome();
  }, [loadHome]);

  const recommendations = Array.isArray(home?.recommendations) ? home.recommendations : [];
  const blogs = Array.isArray(home?.blogs) ? home.blogs : [];
  const videos = Array.isArray(home?.videos) ? home.videos : [];
  const healthTips = Array.isArray(home?.health_tips) ? home.health_tips : [];

  return (
    <section className="page-content home-page" data-testid="home-page">
      <header className="page-header">
        <div>
          <p className="eyebrow">Your Fortis</p>
          <h1 className="page-title">Home</h1>
          <p className="page-intro">Care options and health content for your next step.</p>
        </div>
        {home?.sample_data && <SampleDataLabel />}
      </header>

      {loading && (
        <div className="page-state" role="status" data-testid="home-loading">
          Loading your home content…
        </div>
      )}

      {!loading && error && (
        <section className="state-panel page-state" aria-labelledby="home-error-title">
          <h2 id="home-error-title">Home content unavailable</h2>
          <p className="inline-error" role="alert" data-testid="home-error">{error}</p>
          <button className="secondary-button" type="button" data-testid="home-retry" onClick={loadHome}>
            Try again
          </button>
        </section>
      )}

      {!loading && !error && home && (
        <div className="home-content" data-testid="home-content">
          <section className="home-overview" aria-label="Personalization status">
            <div className="home-overview-copy">
              <h2>{home.personalization_enabled ? 'Recommendations tailored to you' : 'Explore Fortis care'}</h2>
              <p>
                {home.personalization_enabled
                  ? 'Your recommendations reflect the preferences and consent you have chosen.'
                  : 'Personalized recommendations are off. You can still explore care and health information.'}
              </p>
            </div>
            {home.persona && <p className="persona-note">Care profile: <strong>{home.persona}</strong></p>}
          </section>

          <section className="home-section" aria-labelledby="home-recommendations-title" data-testid="home-recommendations">
            <div className="section-heading">
              <div>
                <h2 id="home-recommendations-title">Recommended for you</h2>
                <p className="section-description">Suggestions based on available care information.</p>
              </div>
            </div>
            {recommendations.length > 0 ? (
              <ul className="home-item-list">
                {recommendations.map((item) => (
                  <li className="home-item" key={item.id} data-testid="home-recommendation">
                    <div className="home-item-copy">
                      <h3>{item.title ?? 'Care recommendation'}</h3>
                      <p>{item.reason ?? 'A suggestion selected for you.'}</p>
                      <span className="item-category">{item.entity_type ?? 'Care option'}</span>
                    </div>
                    <SampleDataLabel isSample={item.is_sample} />
                  </li>
                ))}
              </ul>
            ) : (
              <p className="empty-inline" data-testid="home-recommendations-empty">No recommendations are available right now.</p>
            )}
          </section>

          <div className="home-content-grid">
            <section className="home-section" aria-labelledby="home-articles-title" data-testid="home-blogs">
              <div className="section-heading">
                <div>
                  <h2 id="home-articles-title">Health articles</h2>
                  <p className="section-description">Helpful reading from Fortis.</p>
                </div>
              </div>
              {blogs.length > 0 ? (
                <ul className="home-item-list">
                  {blogs.map((item) => (
                    <li className="home-item" key={item.id} data-testid="home-blog">
                      <div className="home-item-copy">
                        <h3>{item.name ?? 'Health article'}</h3>
                        <p>{item.description ?? 'Article details are not available.'}</p>
                      </div>
                      <SampleDataLabel isSample={item.is_sample} />
                    </li>
                  ))}
                </ul>
              ) : (
                <p className="empty-inline" data-testid="home-blogs-empty">No health articles are available.</p>
              )}
            </section>

            <section className="home-section" aria-labelledby="home-videos-title" data-testid="home-videos">
              <div className="section-heading">
                <div>
                  <h2 id="home-videos-title">Videos</h2>
                  <p className="section-description">Watch health and care explainers.</p>
                </div>
              </div>
              {videos.length > 0 ? (
                <ul className="home-item-list">
                  {videos.map((item) => (
                    <li className="home-item" key={item.id} data-testid="home-video">
                      <div className="home-item-copy">
                        <h3>{item.name ?? 'Health video'}</h3>
                        <p>{item.description ?? 'Video details are not available.'}</p>
                      </div>
                      <SampleDataLabel isSample={item.is_sample} />
                    </li>
                  ))}
                </ul>
              ) : (
                <p className="empty-inline" data-testid="home-videos-empty">No videos are available.</p>
              )}
            </section>
          </div>

          <section className="home-section" aria-labelledby="home-tips-title" data-testid="home-health-tips">
            <div className="section-heading">
              <div>
                <h2 id="home-tips-title">Health tips</h2>
                <p className="section-description">General information to support your wellbeing.</p>
              </div>
            </div>
            {healthTips.length > 0 ? (
              <ul className="home-item-list tips-list">
                {healthTips.map((tip) => (
                  <li className="home-item" key={tip.id} data-testid="home-health-tip">
                    <div className="home-item-copy">
                      <h3>{tip.title ?? 'Health tip'}</h3>
                      <p>{tip.body ?? 'Tip details are not available.'}</p>
                      <span className="item-category">{tip.topic ?? 'Wellbeing'}</span>
                    </div>
                    <SampleDataLabel isSample={tip.is_sample} />
                  </li>
                ))}
              </ul>
            ) : (
              <p className="empty-inline" data-testid="home-tips-empty">No health tips are available.</p>
            )}
          </section>
        </div>
      )}

      {!loading && !error && !home && (
        <div className="state-panel page-state" role="status" data-testid="home-empty">
          Home content is not available yet.
        </div>
      )}
    </section>
  );
}
