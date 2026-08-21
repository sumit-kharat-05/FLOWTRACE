import React from "react";

function StatCard({
  title,
  value,
  type = ""
}) {
  return (
    <div className="stat-card">

      <span>
        {title}
      </span>

      <strong className={type}>
        {value}
      </strong>

    </div>
  );
}

export default StatCard;