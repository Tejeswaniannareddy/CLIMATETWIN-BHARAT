import { NavLink } from "react-router-dom";

function Sidebar() {
  const links = [
    { path: "/", label: "Dashboard" },
    { path: "/flood", label: "Flood Risk" },
    { path: "/drought", label: "Drought Risk" },
    { path: "/heatwave", label: "Heatwave Risk" },
    { path: "/aqi", label: "Air Quality" },
    { path: "/reports", label: "Reports" },
    { path: "/chatbot", label: "AI Assistant" }
  ];

  return (
    <aside className="sidebar">
      <h3 className="sidebar-title">
        Climate Modules
      </h3>

      <nav className="sidebar-nav">
        {links.map((link) => (
          <NavLink
            key={link.path}
            to={link.path}
            className={({ isActive }) =>
              isActive
                ? "sidebar-link active"
                : "sidebar-link"
            }
          >
            {link.label}
          </NavLink>
        ))}
      </nav>
    </aside>
  );
}

export default Sidebar;