function StatusMessage({ loading, error, empty, loadingText, errorText, emptyText }) {
  if (loading) return <p className="status">{loadingText ?? 'Loading...'}</p>
  if (error)   return <p className="status error">{errorText ?? 'Failed to load data. Is the backend running?'}</p>
  if (empty)   return <p className="status">{emptyText ?? 'No data available.'}</p>
  return null
}

export default StatusMessage
