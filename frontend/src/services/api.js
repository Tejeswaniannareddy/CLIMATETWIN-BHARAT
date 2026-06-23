import axios from "axios";

const api = axios.create({
  baseURL:
    import.meta.env.VITE_API_URL ||
    "http://localhost:8000/api",
  headers: {
    "Content-Type": "application/json"
  }
});

api.interceptors.response.use(
  (response) => response,
  (error) => {
    console.error(
      "API Error:",
      error.response?.data || error.message
    );

    return Promise.reject(error);
  }
);

export const getClimateData = () =>
  api.get("/climate");

export const getPredictions = () =>
  api.get("/predictions");

export const getAlerts = () =>
  api.get("/alerts");

export const generateReport = (payload) =>
  api.post("/reports/generate", payload);

export default api;