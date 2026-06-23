import { Routes, Route } from "react-router-dom";

import Navbar from "./components/Navbar";
import Footer from "./components/Footer";

import Dashboard from "./pages/Dashboard";
import FloodPage from "./pages/FloodPage";
import DroughtPage from "./pages/DroughtPage";
import HeatwavePage from "./pages/HeatwavePage";
import AQIPage from "./pages/AQIPage";
import ReportsPage from "./pages/ReportsPage";
import ChatbotPage from "./pages/ChatbotPage";

function App() {
  return (
    <div className="app-container">
      <Navbar />

      <main className="main-content">
        <Routes>
          <Route path="/" element={<Dashboard />} />
          <Route path="/flood" element={<FloodPage />} />
          <Route path="/drought" element={<DroughtPage />} />
          <Route path="/heatwave" element={<HeatwavePage />} />
          <Route path="/aqi" element={<AQIPage />} />
          <Route path="/reports" element={<ReportsPage />} />
          <Route path="/chatbot" element={<ChatbotPage />} />
        </Routes>
      </main>

      <Footer />
    </div>
  );
}

export default App;