export default function SampleDataLabel({ isSample = true }) {
  if (!isSample) return null;

  return (
    <span className="sample-label" data-testid="sample-data-label">
      Sample data
    </span>
  );
}
