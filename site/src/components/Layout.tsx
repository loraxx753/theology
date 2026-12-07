import { Link, Outlet } from 'react-router-dom'

export function Layout() {
  return (
    <div className="shell">
      <header className="top">
        <Link to="/" className="brand">
          Filthy Dirty, Ritually Clean
        </Link>
        <nav>
          <Link to="/series/father-mother-child">Series</Link>
          <Link to="/bookshelf">Bookshelf</Link>
        </nav>
      </header>
      <main>
        <Outlet />
      </main>
      <footer className="foot">
        <p>A model, not a verdict. Sources and kill switches ride with every claim.</p>
        <p>
          Newsletter:{' '}
          <a href="https://ritualfilth.substack.com" target="_blank" rel="noreferrer">
            ritualfilth
          </a>{' '}
          (manual cross-post)
        </p>
      </footer>
    </div>
  )
}
