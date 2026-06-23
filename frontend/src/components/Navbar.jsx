import { NavLink } from "react-router-dom";

function Navbar() {
  const navItems = [
    { path: "/", label: "Dashboard" },
    { path: "/flood", label: "Flood" },
    { path: "/drought", label: "Drought" },
    { path: "/heatwave", label: "Heatwave" },
    { path: "/aqi", label: "AQI" },
    { path: "/reports", label: "Reports" },
    { path: "/chatbot", label: "AI Assistant" }
  ];

  return (
    <header className="navbar">
      <div className="navbar-brand">
        <h2>ClimateTwin-Bharat</h2>
      </div>

      <nav className="navbar-links">
        {navItems.map((item) => (
          <NavLink
            key={item.path}
            to={item.path}
            className={({ isActive }) =>
              isActive
                ? "nav-link active"
                : "nav-link"
            }
          >
            {item.label}
          </NavLink>
        ))}
      </nav>
    </header>
  );
}

export default Navbar;