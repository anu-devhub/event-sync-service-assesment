import axios from "axios";

const VITE_API_BASE_URL = import.meta.env.VITE_API_BASE_URL || "/api";
const EVENTS_URL = `${VITE_API_BASE_URL.replace(/\/$/, "")}/meetings`;

export const fetchEvents = async () => {
  const res = await axios.get(EVENTS_URL);
  return res.data?.data || [];
};