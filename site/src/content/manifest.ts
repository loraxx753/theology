export type ChapterMeta = {
  part: number
  slug: string
  title: string
  path: string
}

export const SERIES = {
  id: 'father-mother-child',
  title: 'Father → Mother → Child',
  tagline:
    'A well-sourced model: Trinity as Father, Mother, Child; Ba\'al and Anat stay separate; Jesus submits where storm gods dominate — from Ur toward Samaria and Judah.',
  stance:
    'This is a seating of the pieces, not a scholarly verdict. Kill switches live with every claim.',
} as const

export const CHAPTERS: ChapterMeta[] = [
  { part: 1, slug: '01-this-is-a-model', title: 'This is a model', path: '/content/father-mother-child/01-this-is-a-model.md' },
  { part: 2, slug: '02-father-mother-child', title: 'Father, Mother, Child', path: '/content/father-mother-child/02-father-mother-child.md' },
  { part: 3, slug: '03-mother-asherah', title: 'The Mother and Asherah', path: '/content/father-mother-child/03-mother-asherah.md' },
  { part: 4, slug: '04-baal-and-anat', title: "Ba'al and Anat stay separate", path: '/content/father-mother-child/04-baal-and-anat.md' },
  { part: 5, slug: '05-ur-to-hebron', title: 'From Ur toward Hebron', path: '/content/father-mother-child/05-ur-to-hebron.md' },
  { part: 6, slug: '06-egypt-and-hyksos', title: 'Egypt and the Hyksos wave', path: '/content/father-mother-child/06-egypt-and-hyksos.md' },
  { part: 7, slug: '07-seth-baal-to-yahweh', title: "Seth-Ba'al to Yahweh", path: '/content/father-mother-child/07-seth-baal-to-yahweh.md' },
  { part: 8, slug: '08-samaria-and-the-hills', title: 'Samaria and the hills', path: '/content/father-mother-child/08-samaria-and-the-hills.md' },
  { part: 9, slug: '09-judah-and-the-merge', title: 'Judah and the merge', path: '/content/father-mother-child/09-judah-and-the-merge.md' },
  { part: 10, slug: '10-child-who-submits', title: 'The Child who submits', path: '/content/father-mother-child/10-child-who-submits.md' },
]

export function parseFrontmatter(raw: string): { meta: Record<string, string>; body: string } {
  if (!raw.startsWith('---')) return { meta: {}, body: raw }
  const end = raw.indexOf('\n---', 3)
  if (end < 0) return { meta: {}, body: raw }
  const fm = raw.slice(3, end).trim()
  const body = raw.slice(end + 4).replace(/^\n/, '')
  const meta: Record<string, string> = {}
  for (const line of fm.split('\n')) {
    const i = line.indexOf(':')
    if (i < 0) continue
    meta[line.slice(0, i).trim()] = line.slice(i + 1).trim().replace(/^"|"$/g, '')
  }
  return { meta, body }
}

/** Minimal markdown → HTML for stubs (headings, paragraphs, code, bold, italic, links). */
export function mdToHtml(md: string): string {
  const escaped = md
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
  const blocks = escaped.split(/\n\n+/)
  return blocks
    .map((block) => {
      const t = block.trim()
      if (!t) return ''
      if (t.startsWith('### ')) return `<h3>${inline(t.slice(4))}</h3>`
      if (t.startsWith('## ')) return `<h2>${inline(t.slice(3))}</h2>`
      if (t.startsWith('# ')) return `<h1>${inline(t.slice(2))}</h1>`
      if (t.startsWith('&gt; ')) {
        return `<blockquote><p>${inline(t.replace(/^&gt; /gm, ''))}</p></blockquote>`
      }
      return `<p>${inline(t.replace(/\n/g, '<br />'))}</p>`
    })
    .join('\n')
}

function inline(s: string): string {
  return s
    .replace(/`([^`]+)`/g, '<code>$1</code>')
    .replace(/\*\*([^*]+)\*\*/g, '<strong>$1</strong>')
    .replace(/\*([^*]+)\*/g, '<em>$1</em>')
    .replace(/\[([^\]]+)\]\(([^)]+)\)/g, '<a href="$2">$1</a>')
}
