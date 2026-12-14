"use strict"

/* Technical documents of the docling branch, found from its index.json. */

const RAW = 'https://raw.githubusercontent.com/analogdevicesinc/doctools/docling'
const PDF = 'https://www.analog.com'
const BLOB = 'https://github.com/analogdevicesinc/doctools/blob/docling'
const CACHE = 'llm-technical-docs'
const MEMORY_MAX = 200 // documents
const READ_MAX = 12000 // characters

let index = null
const memory = new Map()

const loadIndex = () => index ??= fetch(`${RAW}/index.json`).then(async response => {
  if (!response.ok)
    throw new Error(`HTTP ${response.status}`)
  const {columns, docs} = await response.json()
  return new Map(docs.map(row => {
    const doc = Object.fromEntries(columns.map((column, i) => [column, row[i]]))
    doc.name = doc.path.split('/').pop().replace(/\.md$/, '')
    doc.words = [doc.name, ...doc.parts].map(word => word.toLowerCase())
    return [doc.path, doc]
  }))
}).catch(err => {
  index = null
  throw err
})

async function fetchText (doc) {
  const url = `${RAW}/${doc.path.split('/').map(encodeURIComponent).join('/')}`
  const key = `${url}?lastmod=${doc.lastmod}`
  const cache = await globalThis.caches?.open(CACHE).catch(() => null)
  const cached = await cache?.match(key)
  if (cached)
    return cached.text()
  const response = await fetch(url)
  if (!response.ok)
    throw new Error(`HTTP ${response.status}`)
  const text = await response.text()
  await cache?.delete(url, {ignoreSearch: true})
  await cache?.put(key, new Response(text))
  return text
}

async function open (path) {
  const doc = (await loadIndex()).get(path)
  if (!doc)
    throw new Error('Unknown document, use search_technical_docs for its path.')
  const key = `${path}?${doc.lastmod}`
  const lines = memory.get(key) ?? fetchText(doc).then(text => text.split('\n'))
  memory.delete(key)
  memory.set(key, lines)
  if (memory.size > MEMORY_MAX)
    memory.delete(memory.keys().next().value)
  lines.catch(() => memory.delete(key))
  return {doc, lines: await lines, url: `${PDF}/${doc.path.replace(/\.md$/, '.pdf')}`,
          trace: `${BLOB}/${doc.path.split('/').map(encodeURIComponent).join('/')}?plain=1`}
}

const score = (doc, terms) => terms.reduce((points, term) => points +
  (doc.words.includes(term) ? 10 :
   term.length > 3 && doc.words.some(word => word.startsWith(term)) ? 6 :
   term.length > 3 && doc.name.includes(term) ? 4 :
   doc.title.toLowerCase().includes(term) ? 1 : 0), 0)

const tool = (name, description, properties, required, run) =>
  ({name, description, parameters: {type: 'object', properties, required}, run})
const path = {type: 'string', description: 'Document path, from search_technical_docs.'}

export function technicalDocsTools () {
  return [
    tool('search_technical_docs', 'Search the technical documentation of analog.com, like datasheets, ' +
      'user guides, processor manuals and anomaly lists, by part number or title words. Not for drivers or software, use search_docs.', {
      query: {type: 'string', description: 'Part numbers or title words, like "ad9081" or "buck converter 1.2A".'},
    }, ['query'], async ({query}) => {
      const terms = String(query).toLowerCase().split(/[^a-z0-9.-]+/).filter(Boolean)
      const found = [...(await loadIndex()).values()].map(doc => [score(doc, terms), doc])
        .filter(([points]) => points).sort((a, b) => b[0] - a[0] || a[1].name.length - b[1].name.length)
      return {
        output: {total: found.length, results: found.slice(0, 10).map(([, {path, title, parts, lines}]) =>
          ({path, title, parts, lines}))},
        display: {count: found.length},
      }
    }),
    tool('read_technical_doc', 'Read lines of a technical document. Without start, returns its outline ' +
      'of headings with their line numbers and its first lines.', {
      path,
      start: {type: 'integer', description: 'First line, from 1.'},
      end: {type: 'integer', description: 'Last line.'},
    }, ['path'], async ({path, start, end}) => {
      const {doc, lines, url, trace} = await open(path)
      const from = Math.max(1, Math.floor(start) || 1)
      let to = from - 1
      let text = ''
      while (to < Math.min(lines.length, end || Infinity) && text.length + lines[to].length < READ_MAX)
        text += lines[to++] + '\n'
      const outline = start ? {} :
        {outline: lines.flatMap((line, i) => line.startsWith('#') ? [`${i + 1}: ${line}`] : []).slice(0, 200)}
      return {
        output: {title: doc.title, url, lines: lines.length, from, to, text, ...outline,
                 ...to < lines.length ? {next: to + 1} : {}},
        display: {url, trace: `${trace}#L${from}-L${to}`, title: doc.title, name: doc.name, from, to},
      }
    }),
    tool('grep_technical_doc', 'Find lines of a technical document matching a pattern, with the line ' +
      'numbers and some context, to read around them.', {
      path,
      pattern: {type: 'string', description: 'Regular expression, case insensitive, like "SYSREF|LMFC".'},
    }, ['path', 'pattern'], async ({path, pattern}) => {
      const {doc, lines, url, trace} = await open(path)
      let regexp
      try {
        regexp = new RegExp(pattern, 'i')
      } catch {
        regexp = new RegExp(String(pattern).replace(/[.*+?^${}()|[\]\\]/g, '\\$&'), 'i')
      }
      const hits = lines.flatMap((line, i) => regexp.test(line) ? [i] : [])
      return {
        output: {title: doc.title, url, total: hits.length, matches: hits.slice(0, 30).map(i =>
          ({line: i + 1, text: lines.slice(Math.max(0, i - 2), i + 3).join('\n')}))},
        display: {url, trace: hits.length ? `${trace}#L${hits[0] + 1}` : trace, name: doc.name, count: hits.length},
      }
    }),
  ]
}
