import EventCard from "./EventCard";

const EventList = ({ events }) => {
  return (
    <div className="grid">
      {events.map((event) => (
        <EventCard key={event.id} event={event} />
      ))}
    </div>
  );
};

export default EventList;