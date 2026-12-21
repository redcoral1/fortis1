import SampleDataLabel from './SampleDataLabel.jsx';

const RESULT_GROUPS = [
  { key: 'doctors', label: 'Doctors', category: 'doctor' },
  { key: 'specialties', label: 'Departments & specialties', category: 'specialty' },
  { key: 'services', label: 'Services', category: 'service' },
  { key: 'packages', label: 'Packages', category: 'package' },
  { key: 'blogs', label: 'Health articles', category: 'blog' },
  { key: 'videos', label: 'Videos', category: 'video' }
];

export default function SearchResults({
  groups,
  searchId,
  sampleData = false,
  onResultClick = () => {},
  clickPendingId = null,
  clickError = ''
}) {
  const safeGroups = groups && typeof groups === 'object' ? groups : {};
  const populatedGroups = RESULT_GROUPS
    .map((group) => ({
      ...group,
      items: Array.isArray(safeGroups[group.key]) ? safeGroups[group.key] : []
    }))
    .filter((group) => group.items.length > 0);

  if (populatedGroups.length === 0) {
    return (
      <div className="search-empty state-panel" role="status" data-testid="search-empty">
        <h2>No matching care options</h2>
        <p>Try a different keyword or check the spelling of your search.</p>
      </div>
    );
  }

  return (
    <div className="search-results" data-testid="search-results">
      {sampleData && (
        <p className="sample-data-note">
          Results use generated catalog records. <SampleDataLabel />
        </p>
      )}
      {clickError && (
        <p className="inline-error" role="alert" data-testid="search-click-error">
          {clickError}
        </p>
      )}
      {populatedGroups.map((group) => (
        <section
          className="result-group"
          aria-labelledby={`result-heading-${group.key}`}
          data-testid={`result-group-${group.key}`}
          key={group.key}
        >
          <div className="result-group-heading">
            <h2 id={`result-heading-${group.key}`}>{group.label}</h2>
            <span className="result-count" aria-label={`${group.items.length} results`}>
              {group.items.length}
            </span>
          </div>
          <ul className="result-list">
            {group.items.map((item) => {
              const pendingKey = `${group.category}:${item.id}`;
              const isPending = clickPendingId === item.id || clickPendingId === pendingKey;
              const itemName = item.name ?? 'Unnamed result';
              const locationName = item.location_name ?? '';
              const description = item.description ?? '';

              return (
                <li
                  className="result-row"
                  key={`${group.category}-${item.id}`}
                  data-testid="search-result-row"
                >
                  <div className="result-copy">
                    <div className="result-title-line">
                      <h3>{itemName}</h3>
                      <SampleDataLabel isSample={item.is_sample ?? sampleData} />
                    </div>
                    {item.designation && <p className="result-designation">{item.designation}</p>}
                    {description && <p className="result-description">{description}</p>}
                    {locationName && <p className="result-location">{locationName}</p>}
                  </div>
                  <button
                    className="result-open-button"
                    type="button"
                    data-testid="search-result-open"
                    aria-label={`View ${itemName}`}
                    disabled={searchId == null || isPending}
                    onClick={() => onResultClick(item, group.category)}
                  >
                    {isPending ? 'Recording…' : 'View'}
                  </button>
                </li>
              );
            })}
          </ul>
        </section>
      ))}
    </div>
  );
}
