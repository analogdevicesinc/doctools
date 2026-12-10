// The edits of ops.js that Markdown, as MyST reads it, writes in its own way:
// a directive is a fence, '```{name} argument', closed by a fence as long,
// its content is not indented; a heading starts with '#'; a label is
// '(label)='; a role is '{name}`target`'; a link is '[text](address)'.
//
// A fence of a directive that holds another one is longer than the fence of
// that one: when a directive is added in another one, the fences around it
// are made longer as needed.

import { ancestor } from './model.js'
import { addBlock, isBlank, lineStart, lineEnd, lineOf, edit } from './ops.js'

// The directives with a fence of backticks that hold an offset, the
// innermost first
function fencesAround(model, offset) {
  const out = []
  const walk = block => {
    for (const child of block.children ?? []) {
      if (child.s > offset || child.e < offset) continue
      if (child.kind === 'directive' && child.fence?.mark[0] === '`' && offset > child.headEnd &&
          (!child.fence.close || offset < child.fence.close.s)) out.unshift(child)
      walk(child)
    }
  }
  walk(model.root)
  return out
}

// The longest fence of backticks of a text
const longest = text => Math.max(0, ...[...text.matchAll(/^[ \t]*(`{3,})/gm)].map(match => match[1].length))

// One edit from the change and other pieces of the source that it does not
// touch: [{ s, e, text }]
function merged(model, change, pieces) {
  if (!pieces.length) return change
  const all = [...pieces, { s: change.start, e: change.end, text: change.text, change: true }].sort((x, y) => x.s - y.s)
  const start = all[0].s
  const end = Math.max(...all.map(piece => piece.e))
  let text = ''
  let at = start
  let shift = 0
  for (const piece of all) {
    text += model.source.slice(at, piece.s) + piece.text
    at = piece.e
    if (!piece.change && piece.s < change.start) shift += piece.text.length - (piece.e - piece.s)
  }
  text += model.source.slice(at, end)
  const result = { start, end, text, caret: change.caret + shift }
  if (change.anchor !== undefined) result.anchor = change.anchor + shift
  return result
}

// The change, with the fences of the directives around it made longer than
// the ones it writes
export function fenced(model, change) {
  if (!change) return change
  let need = longest(change.text) + 1
  if (need <= 1) return change
  const pieces = []
  for (const directive of fencesAround(model, change.start)) {
    const { open, close, mark } = directive.fence
    if (mark.length < need) {
      const longer = '`'.repeat(need)
      pieces.push({ s: open.s, e: open.e, text: longer })
      if (close) pieces.push({ s: close.s, e: close.e, text: longer })
    }
    need = Math.max(mark.length, need) + 1
  }
  return merged(model, change, pieces)
}

// A directive written as it is in reStructuredText, '.. name:: argument'
// with its options and its content indented, as the templates of the
// directives are: the lines of it in Markdown
function fromTemplate(lines) {
  const out = []
  for (let i = 0; i < lines.length; i++) {
    const head = /^\.\. ([\w:-]+)::[ \t]*(.*)$/.exec(lines[i])
    if (!head) {
      out.push(lines[i])
      continue
    }
    const inner = []
    while (i + 1 < lines.length && (lines[i + 1] === '' || lines[i + 1].startsWith('   '))) inner.push(lines[++i].slice(3))
    while (inner.length && inner[inner.length - 1] === '') inner.pop()
    const body = fromTemplate(inner)
    while (body.length && body[0] === '') body.shift()
    const mark = '`'.repeat(Math.max(3, longest(body.join('\n')) + 1))
    out.push(`${mark}{${head[1]}}${head[2] ? ` ${head[2]}` : ''}`, ...body, mark)
  }
  return out
}

// A new directive after the block of the caret: its fence, its options and
// its content, the fence that closes it. The caret goes after its name, to
// write its argument.
export function addDirective(model, offset, name, lines = []) {
  const body = fromTemplate(lines)
  while (body.length && body[0] === '' && !(body[1] ?? '').startsWith(':')) body.shift()
  const mark = '`'.repeat(Math.max(3, longest(body.join('\n')) + 1))
  return fenced(model, tight(model, addBlock(model, offset, indent => {
    const head = `${indent}${mark}{${name}}`
    // The options come right after the line of the name
    const options = body.filter(line => line.startsWith(':'))
    const content = body.filter(line => !line.startsWith(':'))
    while (content.length && content[0] === '') content.shift()
    const rest = [...options, ...(options.length && content.length ? [''] : []), ...content]
    const text = [head, ...rest.map(line => line ? indent + line : ''), indent + mark].join('\n')
    return { text, caret: head.length }
  })))
}

// No empty line between a new block and the fence that closes what holds it
function tight(model, change) {
  if (!change?.text.endsWith('\n') || change.start !== change.end) return change
  const next = lineOf(model.source, change.end + 1)
  if (!/^[ \t]*(`{3,}|~{3,}|:{3,})[ \t]*$/.test(next)) return change
  return { ...change, text: change.text.slice(0, -1) }
}

// Go to the content of a directive that has none yet: the empty line below
// its head when there is one, else a new line
export function openContent(model, directive, text = '') {
  const { source } = model
  const indent = ' '.repeat(directive.s - lineStart(source, directive.s))
  const at = lineEnd(source, directive.headEnd)
  const close = directive.fence.close && lineStart(source, directive.fence.close.s)
  if (!text && close !== undefined && at + 1 < close) {
    const line = at + 1
    const missing = indent.length - (lineEnd(source, line) - line)
    return missing > 0 ? edit(lineEnd(source, line), lineEnd(source, line), ' '.repeat(missing)) : edit(line + indent.length, line + indent.length, '')
  }
  return fenced(model, edit(at, at, `\n${indent}${text}`))
}

// A new option for a directive, after the ones it has. Its name is selected.
// Not in a block of options between '---' lines.
export function addOption(model, directive) {
  if (directive.children.some(c => c.kind === 'raw' && c.type === 'options')) return undefined
  const { source } = model
  const indent = ' '.repeat(directive.s - lineStart(source, directive.s))
  const at = directive.headEnd
  const name = 'option'
  const start = at + 1 + indent.length + 1
  return { start: at, end: at, text: `\n${indent}:${name}:`, anchor: start, caret: start + name.length }
}

// A new label before a heading, its name is selected
export function addLabel(model, heading) {
  const { source } = model
  const at = lineStart(source, heading.s)
  const indent = source.slice(at, heading.s).replace(/[^>\s]/g, ' ')
  const head = at > 0 && !isBlank(lineOf(source, at - 1)) ? '\n' : ''
  const name = 'label'
  const start = at + head.length + indent.length + 1
  return { start: at, end: at, text: `${head}${indent}(${name})=\n\n`, anchor: start, caret: start + name.length }
}

// A new tab at the end of a tab set, the caret goes to its empty title
export function addTab(model, tabSet) {
  const { source } = model
  const items = tabSet.children.filter(c => c.kind === 'directive' && c.name === 'tab-item')
  const last = items[items.length - 1]
  const indent = ' '.repeat(tabSet.s - lineStart(source, tabSet.s))
  const mark = last?.fence.mark ?? '```'
  const head = `${indent}${mark}{tab-item}`
  if (last) {
    const at = last.e
    const text = `\n\n${head}\n${indent}${mark}`
    return fenced(model, edit(at, at, text, at + 2 + head.length))
  }
  const at = tabSet.headEnd
  return fenced(model, edit(at, at, `\n${head}\n${indent}${mark}`, at + 1 + head.length))
}

// Leave a directive from the end of its content: an empty line after the
// fence that closes it, where the caret goes
export function leaveDirective(model, directive) {
  const { source } = model
  const column = directive.s - lineStart(source, directive.s)
  const { close } = directive.fence
  const end = close ? close.e : directive.e
  // The empty lines at the end of the content are not kept
  let from = close ? lineStart(source, close.s) - 1 : end
  while (from > directive.headEnd && isBlank(source.slice(lineStart(source, from), from))) from = lineStart(source, from) - 1
  let to = lineEnd(source, end)
  while (to < source.length && isBlank(lineOf(source, to + 1))) to = lineEnd(source, to + 1)
  const fence = close ? `\n${source.slice(lineStart(source, close.s), close.e)}` : ''
  const text = `${fence}\n\n${' '.repeat(column)}` + (to < source.length ? '\n' : '')
  return edit(from, to, text, from + fence.length + 2 + column)
}

// Enter on the empty line at the end of the content of a directive: out of
// it, after the fence that closes it. undefined when it is not there.
export function leaveAtEnd(model, offset) {
  const { source } = model
  if (!isBlank(lineOf(source, offset))) return undefined
  const directive = fencesAround(model, offset)[0]
  if (!directive?.fence.close) return undefined
  const close = lineStart(source, directive.fence.close.s)
  if (source.slice(lineEnd(source, offset), close).trim()) return undefined
  return leaveDirective(model, directive)
}

// What the block of the caret is, as a heading: see headingAt of ops.js.
// The levels are '#' to '######'.
export function headingAt(model, offset, owner) {
  const { source } = model
  const heading = ancestor(owner, 'heading')
  const block = heading ?? owner
  const before = (block?.parent?.children ?? []).filter(other => other.kind === 'heading' && other.s < block.s).pop()
  const max = Math.min((before?.level ?? 0) + 1, 6)
  if (heading) return { level: heading.level, max: Math.max(max, heading.level), block: heading }
  if (owner?.kind !== 'paragraph' || owner.parent?.kind !== 'document') return undefined
  if (source.slice(owner.s, owner.e).includes('\n')) return undefined
  if (!source.slice(owner.s, lineEnd(source, owner.s)).trim()) return undefined
  return { level: 0, max, block: owner }
}

// Make the block a heading of a level, '#' as many times; 0 makes it text
export function setHeading(model, offset, at, level) {
  const { source } = model
  const { block } = at
  const title = block.title ?? { s: block.s, e: lineEnd(source, block.s) }
  const start = lineStart(source, block.s)
  const end = block.setext ? block.setext.e : lineEnd(source, title.s)
  const text = source.slice(title.s, block.setext ? title.e : lineEnd(source, title.s)).trimEnd()
  const caret = Math.min(Math.max(offset, title.s), title.s + text.length) - title.s
  const head = level ? `${'#'.repeat(level)} ` : ''
  return edit(start, end, head + text, start + head.length + caret)
}

// A role at the caret, around the text that is selected
export function addRole(model, a, b, name) {
  if (/[+-]$/.test(name)) return edit(a, b, `{${name}`)
  const selected = model.source.slice(a, b)
  if (selected.includes('\n') || selected.includes('`')) return undefined
  const text = `{${name}}\`${selected}\``
  return edit(a, b, text, a + text.length - 1)
}

// A new table after the block of the caret: a table of bars, or the
// list-table directive
export function addTable(model, offset, kind, rows, columns) {
  if (kind !== 'grid') {
    const lines = [':header-rows: 1', '']
    for (let r = 0; r < rows; r++)
      for (let c = 0; c < columns; c++) lines.push(c ? '  - ' : '* - ')
    const made = addDirective(model, offset, 'list-table', lines)
    if (!made) return made
    // The caret goes to the first cell
    const first = made.text.indexOf('* - ')
    return { ...made, caret: made.start + first + 4 }
  }
  return tight(model, addBlock(model, offset, indent => {
    const width = 6
    const line = cell => `${indent}|${` ${cell.padEnd(width)} |`.repeat(columns)}`
    const lines = [line(''), `${indent}|${`${'-'.repeat(width + 2)}|`.repeat(columns)}`]
    for (let row = 1; row < rows; row++) lines.push(line(''))
    // A table of one row has its head only
    return { text: lines.join('\n'), caret: indent.length + 2 }
  }))
}
