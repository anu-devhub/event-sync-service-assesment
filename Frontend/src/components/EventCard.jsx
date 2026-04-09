import { formatDate } from "../utils/format";
import clsx from "clsx";
import { useState } from "react";

const EventCard = ({ event }) => {
  const { title, start_time, location, attendees, sources, match_confidence } = event;
  const [showTooltip, setShowTooltip] = useState(false);

  const getConfidenceBadgeColor = (confidence) => {
    if (confidence >= 0.9) return "#22c55e";
    if (confidence >= 0.7) return "#f59e0b";
    return "#ef4444";
  };

  return (
    <article className={clsx("card", { conflict: location.conflict })}>
      <header className="card-top">
        <div>
          <h3>{title}</h3>
          <div className="card-tags">
            <span className="tag-pill">
              <span className="tag-icon">📅</span>
              {formatDate(start_time)}
            </span>
            <span className="tag-pill">
              <span className="tag-icon">📍</span>
              {location.value || "No location"}
            </span>
          </div>
        </div>

        {match_confidence != null && (
          <span
            className="confidence-badge"
            style={{ backgroundColor: getConfidenceBadgeColor(match_confidence) }}
            title={`Match confidence: ${(match_confidence * 100).toFixed(0)}%`}
          >
            {(match_confidence * 100).toFixed(0)}%
          </span>
        )}
      </header>

      <div className="card-content">
        <section className="detail-panel">
          <div className="detail-title">Attendees</div>
          <p>{attendees.length ? attendees.join(", ") : "No attendees"}</p>
        </section>

        <section className="detail-panel">
          <div className="detail-title">Location</div>
          <div className="location-row">
            <p
              className="location-text"
              onMouseEnter={() => setShowTooltip(true)}
              onMouseLeave={() => setShowTooltip(false)}
            >
              {location.value || "No location"}
              {location.conflict && <span className="conflict-pill">CONFLICT</span>}
            </p>
            {location.conflict && showTooltip && (
              <div className="tooltip">
                <div className="tooltip-row">
                  <strong>CRM:</strong> {location.sources.CRM || "N/A"}
                </div>
                <div className="tooltip-row">
                  <strong>Calendar:</strong> {location.sources.CALENDAR || "N/A"}
                </div>
              </div>
            )}
          </div>
        </section>

        <section className="detail-panel source-panel">
          <div className="detail-title">Sources</div>
          <div className="source-chips">
            {sources.map((source) => (
              <span key={source} className="source-chip">
                {source}
              </span>
            ))}
          </div>
        </section>
      </div>
    </article>
  );
};

export default EventCard;