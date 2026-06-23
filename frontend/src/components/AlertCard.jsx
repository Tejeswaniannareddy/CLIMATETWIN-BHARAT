function AlertCard({
  title,
  severity,
  message,
  timestamp
}) {
  const severityColor = {
    low: "#22c55e",
    moderate: "#eab308",
    high: "#f97316",
    critical: "#dc2626"
  };

  return (
    <div
      className="alert-card"
      style={{
        borderLeft: `6px solid ${
          severityColor[
            severity?.toLowerCase()
          ] || "#64748b"
        }`
      }}
    >
      <div className="alert-header">
        <h3>{title}</h3>
        <span className="alert-severity">
          {severity}
        </span>
      </div>

      <p className="alert-message">
        {message}
      </p>

      <small className="alert-time">
        {timestamp}
      </small>
    </div>
  );
}

export default AlertCard;