import { useCallback, useEffect, useState } from 'react';
import { getNotifications } from '../services/api.js';
import SampleDataLabel from '../components/SampleDataLabel.jsx';

function formatDate(value) {
  if (!value) return 'Date unavailable';
  const date = new Date(value);
  if (Number.isNaN(date.getTime())) return 'Date unavailable';
  return new Intl.DateTimeFormat(undefined, {
    dateStyle: 'medium',
    timeStyle: 'short'
  }).format(date);
}

export default function NotificationsPage() {
  const [notifications, setNotifications] = useState([]);
  const [total, setTotal] = useState(0);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  const loadNotifications = useCallback(async () => {
    setLoading(true);
    setError('');
    try {
      const response = await getNotifications(20);
      setNotifications(Array.isArray(response?.items) ? response.items : []);
      setTotal(Number.isFinite(response?.total) ? response.total : 0);
    } catch (requestError) {
      setError(requestError?.message || 'Notifications could not be loaded. Please try again.');
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    loadNotifications();
  }, [loadNotifications]);

  return (
    <section className="page-content notifications-page" data-testid="notifications-page">
      <header className="page-header">
        <div>
          <p className="eyebrow">Your care updates</p>
          <h1 className="page-title">Notifications</h1>
          <p className="page-intro">Review notification history and eligible candidates.</p>
        </div>
      </header>

      {loading && (
        <div className="page-state" role="status" data-testid="notifications-loading">
          Loading notifications…
        </div>
      )}

      {!loading && error && (
        <section className="state-panel page-state" aria-labelledby="notifications-error-title">
          <h2 id="notifications-error-title">Notifications unavailable</h2>
          <p className="inline-error" role="alert" data-testid="notifications-error">{error}</p>
          <button className="secondary-button" type="button" data-testid="notifications-retry" onClick={loadNotifications}>
            Try again
          </button>
        </section>
      )}

      {!loading && !error && (
        <section className="notifications-section" aria-labelledby="notifications-list-title">
          <div className="section-heading">
            <div>
              <h2 id="notifications-list-title">Recent activity</h2>
              <p className="section-description">{total} notification{total === 1 ? '' : 's'} in your history.</p>
            </div>
          </div>

          {notifications.length > 0 ? (
            <ul className="notification-list" data-testid="notifications-list">
              {notifications.map((item) => (
                <li className="notification-row" key={item.id} data-testid="notification-row">
                  <div className="notification-copy">
                    <div className="notification-title-line">
                      <h3>{item.category ?? 'Care update'}</h3>
                      <span className="notification-status">{item.status ?? 'Status unavailable'}</span>
                    </div>
                    <p>{item.message ?? 'No message provided.'}</p>
                    <time dateTime={item.created_at ?? undefined}>{formatDate(item.created_at)}</time>
                  </div>
                  <SampleDataLabel isSample={item.is_sample} />
                </li>
              ))}
            </ul>
          ) : (
            <div className="state-panel empty-state" role="status" data-testid="notifications-empty">
              No notifications to show yet.
            </div>
          )}
          <p className="section-footnote">Candidate records indicate eligibility only; they do not mean a notification was delivered.</p>
        </section>
      )}
    </section>
  );
}
