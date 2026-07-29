import { NavLink, Outlet } from 'react-router-dom';

const navClassName = ({ isActive }: { isActive: boolean }) =>
  `nav-link${isActive ? ' active' : ''}`;

export function Layout() {
  return (
    <div className="app-shell">
      <header className="header">
        <h1>Treasury Liquidity Stress Intelligence</h1>
        <nav>
          <NavLink className={navClassName} to="/">
            Forecast
          </NavLink>
          <NavLink className={navClassName} to="/stress">
            Stress Testing
          </NavLink>
          <NavLink className={navClassName} to="/anomalies">
            Anomalies
          </NavLink>
        </nav>
      </header>
      <main className="content">
        <Outlet />
      </main>
    </div>
  );
}
