import { useEffect, useState } from "react";
import { fetchEvents } from "../services/api";
import EventList from "../components/EventList";
import Header from "../components/Header";
import Filters from "../components/Filters";

const Dashboard = () => {
  const [events, setEvents] = useState([]);
  const [filter, setFilter] = useState("ALL");
  const [searchTerm, setSearchTerm] = useState("");
  const [sortBy, setSortBy] = useState("date");

  useEffect(() => {
    const load = async () => {
      const data = await fetchEvents();
      setEvents(data);
    };
    load();
  }, []);

  let filteredEvents = events.filter((event) => {
    const matchesFilter =
      filter === "ALL" ||
      (filter === "CONFLICT" && event.location.conflict) ||
      (filter === "MERGED" && event.sources.length > 1);
    
    const matchesSearch = event.title
      .toLowerCase()
      .includes(searchTerm.toLowerCase());
    
    return matchesFilter && matchesSearch;
  });

  filteredEvents = [...filteredEvents].sort((a, b) => {
    if (sortBy === "date") {
      return new Date(a.start_time) - new Date(b.start_time);
    } else if (sortBy === "confidence") {
      return b.match_confidence - a.match_confidence;
    }
    return 0;
  });

  return (
    <div className="container">
      <Header />
      <Filters 
        filter={filter}
        setFilter={setFilter} 
        searchTerm={searchTerm}
        setSearchTerm={setSearchTerm}
        sortBy={sortBy}
        setSortBy={setSortBy}
      />
      <EventList events={filteredEvents} />
    </div>
  );
};

export default Dashboard;