import { Link } from 'react-router-dom'
import { CHAPTERS, SERIES } from '../content/manifest'

export function SeriesIndex() {
  return (
    <section className="series">
      <p className="eyebrow">Deep dive</p>
      <h1>{SERIES.title}</h1>
      <p className="lede">{SERIES.stance}</p>
      <p>{SERIES.tagline}</p>
      <ol className="chapter-list">
        {CHAPTERS.map((ch) => (
          <li key={ch.slug}>
            <Link to={`/series/father-mother-child/${ch.slug}`}>
              <span className="part">Part {ch.part}</span>
              <span className="title">{ch.title}</span>
            </Link>
          </li>
        ))}
      </ol>
    </section>
  )
}
