import clsx from "clsx";

const Filters = ({
  filter,
  setFilter,
  searchTerm,
  setSearchTerm,
  sortBy,
  setSortBy,
}) => {
  return (
    <div className="filters-container">
      <div className="filters-row">
        <button
          className={clsx("filter-btn", { active: filter === "ALL" })}
          onClick={() => setFilter("ALL")}
        >
          All
        </button>
        <button
          className={clsx("filter-btn", { active: filter === "CONFLICT" })}
          onClick={() => setFilter("CONFLICT")}
        >
          🚨 Conflicts
        </button>
        <button
          className={clsx("filter-btn", { active: filter === "MERGED" })}
          onClick={() => setFilter("MERGED")}
        >
          🔗 Merged
        </button>
      </div>

      <div className="filters-row filters-bottom-row">
        <input
          type="text"
          placeholder="🔍 Search events by title..."
          value={searchTerm}
          onChange={(e) => setSearchTerm(e.target.value)}
          className="search-input"
        />

        <select
          value={sortBy}
          onChange={(e) => setSortBy(e.target.value)}
          className="sort-select"
        >
          <option value="date">📅 Sort by date</option>
          <option value="confidence">⭐ Sort by confidence</option>
        </select>
      </div>
    </div>
  );
};

export default Filters;