import { useEffect, useMemo, useState } from 'react'
import { Link, useParams } from 'react-router-dom'
import { ListenButton } from '../components/ListenButton'
import { CHAPTERS, mdToHtml, parseFrontmatter } from '../content/manifest'

export function Chapter() {
  const { slug } = useParams()
  const index = CHAPTERS.findIndex((c) => c.slug === slug)
  const chapter = index >= 0 ? CHAPTERS[index] : undefined
  const prev = index > 0 ? CHAPTERS[index - 1] : undefined
  const next = index >= 0 && index < CHAPTERS.length - 1 ? CHAPTERS[index + 1] : undefined

  const [raw, setRaw] = useState('')
  const [error, setError] = useState('')

  useEffect(() => {
    if (!chapter) return
    setRaw('')
    setError('')
    fetch(chapter.path)
      .then((r) => {
        if (!r.ok) throw new Error(`Could not load ${chapter.path}`)
        return r.text()
      })
      .then(setRaw)
      .catch((e: Error) => setError(e.message))
  }, [chapter])

  const { meta, body } = useMemo(() => parseFrontmatter(raw), [raw])
  const html = useMemo(() => mdToHtml(body), [body])
  const claims = meta.claims || ''

  if (!chapter) {
    return (
      <section>
        <h1>Missing chapter</h1>
        <Link to="/series/father-mother-child">Back to series</Link>
      </section>
    )
  }

  return (
    <article className="chapter">
      <p className="eyebrow">
        Part {chapter.part} of {CHAPTERS.length}
      </p>
      <div className="chapter-tools">
        <ListenButton text={body || chapter.title} />
        <Link to="/series/father-mother-child">All parts</Link>
      </div>
      {error && <p className="error">{error}</p>}
      {!raw && !error && <p>Loading…</p>}
      {raw && (
        <>
          <div className="prose" dangerouslySetInnerHTML={{ __html: html }} />
          <aside className="sources" id="sources">
            <h2>Sources</h2>
            <p>
              Claim ids for this chapter:{' '}
              <code>{claims || 'see canon/claims.md'}</code>
            </p>
            <p>
              Full registry and Bookshelf live in the{' '}
              <a href="https://github.com/loraxx753/theology">theology repo</a>. Quiet receipts
              only — this is a model.
            </p>
          </aside>
        </>
      )}
      <nav className="pager">
        {prev ? (
          <Link to={`/series/father-mother-child/${prev.slug}`}>← {prev.title}</Link>
        ) : (
          <span />
        )}
        {next ? (
          <Link to={`/series/father-mother-child/${next.slug}`}>{next.title} →</Link>
        ) : (
          <span />
        )}
      </nav>
    </article>
  )
}
