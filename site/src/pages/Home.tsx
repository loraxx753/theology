import { Link } from 'react-router-dom'
import { SERIES } from '../content/manifest'

export function Home() {
  return (
    <section className="hero">
      <p className="eyebrow">Faith lane</p>
      <h1>Filthy Dirty, Ritually Clean</h1>
      <p className="lede">Nobody gets to control you.</p>
      <p className="support">{SERIES.tagline}</p>
      <div className="cta">
        <Link className="btn" to="/series/father-mother-child">
          Read the series
        </Link>
        <Link className="btn ghost" to="/bookshelf">
          Bookshelf
        </Link>
      </div>
    </section>
  )
}
