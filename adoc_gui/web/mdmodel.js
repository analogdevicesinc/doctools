// Turn a Markdown source, as MyST reads it, into the blocks and leaves of the
// model of model.js: the view and the edits work on them as they do for
// reStructuredText.
//
// Markdown has no tree-sitter grammar here: the blocks are read from the
// lines, the inline markup from the text of a block. A line of a block is
// { s, e }: s is where its text starts, after what holds it (the '> ' of a
// quote, the indentation of a list item), e where the line ends. What the
// model does not understand is shown as its source, nothing is dropped.
//
//     # Title                 heading (also 'Title' over '===' or '---')
//     (label)=                target
//     ```{name} argument      directive, also ':::{name}', with ':option:'
//     :option: value          lines or a '---' block of options after it
//     ```
//     ```python               code, as the code-block directive
//     - item  1. item         lists
//     > quote                 quote
//     | a | b |               table, with the line of '---' below its head
//     % comment               comment
//
// Inline: **strong**, *emphasis*, `literal`, {role}`target`, [text](address),
// <address>; images, footnotes and math are shown as their source.

import { directiveSpec, optionSpec, optionHint, takesOptions, FLAG } from './directives.js'
import { lineStartsOf } from './model.js'

const TITLED = /^(\s*)(.+?)\s*<[^<>]+>\s*$/

const FENCE = /^( {0,3})(`{3,}|~{3,})(.*)$/
const COLON_FENCE = /^( {0,3})(:{3,})(\{[^}\s]+\}.*)$/
const ATX = /^( {0,3})(#{1,6})(?=[ \t]|$)[ \t]*/
const SETEXT = /^ {0,3}(=+|-+)[ \t]*$/
const THEMATIC = /^ {0,3}([-*_])(?:[ \t]*\1){2,}[ \t]*$/
const TARGET = /^( {0,3})\(([^()\n]*[^()\s][^()\n]*)\)=[ \t]*$/
const COMMENT = /^ {0,3}%/
const QUOTE = /^( {0,3})>( ?)/
const BULLET = /^( {0,3})([-+*])([ \t]+|$)/
const ORDERED = /^( {0,3})(\d{1,9})([.)])([ \t]+|$)/
const HTML = /^ {0,3}<(?:[a-zA-Z][\w-]*(?:[\s/>]|$)|\/[a-zA-Z]|!--|\?|![A-Z])/
const MATH = /^ {0,3}\$\$/
const DELIMITER_ROW = /^ *\|? *:?-+:? *(?:\| *:?-+:? *)*\|? *$/
const OPTION = /^:([^:\s][^:]*):(?:[ \t]+(.*?))?[ \t]*$/

export function buildMarkdownModel(source) {
  const lineStarts = lineStartsOf(source)
  const leaves = []
  const hidden = []
  const levels = []

  const lineEnd = index => {
    const at = source.indexOf('\n', index)
    return at === -1 ? source.length : at
  }
  const lineStart = index => source.lastIndexOf('\n', index - 1) + 1
  const textOf = line => source.slice(line.s, line.e)
  const blank = line => /^[ \t]*$/.test(textOf(line))
  const indentOf = line => textOf(line).match(/^ */)[0].length
  // The line without up to n spaces of indentation
  const strip = (line, n) => ({ s: line.s + Math.min(n, indentOf(line)), e: line.e })

  const leaf = (owner, kind, s, e, os = s, oe = e, extra = {}) => {
    const item = { kind, s, e, os, oe, block: owner, ...extra }
    if (os < s) hidden.push([os, s])
    if (e < oe) hidden.push([e, oe])
    leaves.push(item)
    return item
  }

  // Inline ------------------------------------------------------------------

  // The text of lines as one string, with the source offset of each of its
  // characters: a line break of it is the end of a line, the text of the next
  // line starts after its prefix
  const flatten = lines => {
    let text = ''
    const at = []
    lines.forEach((line, i) => {
      if (i > 0) {
        text += '\n'
        at.push(lines[i - 1].e)
      }
      for (let k = line.s; k < line.e; k++) {
        text += source[k]
        at.push(k)
      }
    })
    at.push(lines.length ? lines[lines.length - 1].e : 0)
    return { text, at }
  }

  // The end of a run of 'char' that starts at i
  const runEnd = (text, i, char) => {
    let j = i
    while (text[j] === char) j++
    return j
  }

  // The closing bracket of the one at i, or -1
  const closing = (text, i, open, close) => {
    let depth = 0
    for (let j = i; j < text.length; j++) {
      if (text[j] === '\\') { j++; continue }
      if (text[j] === '`') {
        const end = runEnd(text, j, '`')
        const found = text.indexOf(text.slice(j, end), end)
        if (found !== -1) { j = found + end - j - 1; continue }
      }
      if (text[j] === open) depth++
      else if (text[j] === close && --depth === 0) return j
    }
    return -1
  }

  const space = c => c === undefined || /\s/.test(c)
  const punctuation = c => c !== undefined && /[\p{P}\p{S}]/u.test(c)

  // The spans of inline markup of a text: [{ kind, s, e, os, oe, ... }] as
  // indexes of the text; s..e is what is shown, os..oe all of it
  const spansOf = text => {
    const spans = []
    let i = 0
    while (i < text.length) {
      const c = text[i]
      if (c === '\\') { i += 2; continue }

      // `literal`, {role}`target`
      if (c === '`' || (c === '{' && /^\{[\w:+.-]+\}`/.test(text.slice(i)))) {
        const role = c === '{' ? /^\{([\w:+.-]+)\}/.exec(text.slice(i)) : null
        const tick = role ? i + role[0].length : i
        const end = runEnd(text, tick, '`')
        const mark = text.slice(tick, end)
        let close = text.indexOf(mark, end)
        while (close !== -1 && text[close + mark.length] === '`') close = text.indexOf(mark, runEnd(text, close, '`'))
        if (close === -1) { i = end; continue }
        if (role) spans.push({ kind: 'role', role: role[1], os: i, oe: close + mark.length, from: end, to: close })
        else if (close > end) {
          let s = end, e = close
          if (text[s] === ' ' && text[e - 1] === ' ' && e - s > 2) { s++; e-- }
          spans.push({ kind: 'literal', s, e, os: i, oe: close + mark.length })
        } else spans.push({ kind: 'markup', s: i, e: close + mark.length, os: i, oe: close + mark.length })
        i = close + mark.length
        continue
      }

      // <address>
      if (c === '<') {
        const auto = /^<((?:[a-zA-Z][a-zA-Z0-9+.-]{1,31}:[^\s<>]*)|(?:[^\s@<>]+@[^\s@<>]+\.[^\s@<>]+))>/.exec(text.slice(i))
        if (auto) {
          spans.push({ kind: 'link', s: i + 1, e: i + auto[0].length - 1, os: i, oe: i + auto[0].length })
          i += auto[0].length
          continue
        }
      }

      // [text](address), [text][name], ![alt](path), [^note]
      if (c === '[' || (c === '!' && text[i + 1] === '[')) {
        const open = c === '!' ? i + 1 : i
        const close = closing(text, open, '[', ']')
        if (close !== -1) {
          if (text[open + 1] === '^' && c === '[') {
            spans.push({ kind: 'markup', s: i, e: close + 1, os: i, oe: close + 1 })
            i = close + 1
            continue
          }
          let end = -1
          if (text[close + 1] === '(') {
            const paren = closing(text, close + 1, '(', ')')
            if (paren !== -1) end = paren + 1
          } else if (text[close + 1] === '[') {
            const bracket = closing(text, close + 1, '[', ']')
            if (bracket !== -1) end = bracket + 1
          }
          if (end !== -1) {
            if (c === '!') spans.push({ kind: 'markup', s: i, e: end, os: i, oe: end })
            else if (close > open + 1) spans.push({ kind: 'link', s: open + 1, e: close, os: i, oe: end })
            else spans.push({ kind: 'link', s: i, e: end, os: i, oe: end, bare: true })
            i = end
            continue
          }
        }
      }

      // **strong**, __strong__, *emphasis*, _emphasis_
      if (c === '*' || c === '_') {
        const end = runEnd(text, i, c)
        const width = end - i >= 2 ? 2 : 1
        const before = text[i - 1]
        const opens = !space(text[end]) && (c === '*' || space(before) || punctuation(before)) &&
          !(punctuation(text[end]) && !space(before) && !punctuation(before))
        if (opens && end - i <= 3) {
          const mark = c.repeat(width)
          let found = -1
          for (let j = end; j < text.length; j++) {
            if (text[j] === '\\') { j++; continue }
            if (text[j] === '`') {
              const tickEnd = runEnd(text, j, '`')
              const shut = text.indexOf(text.slice(j, tickEnd), tickEnd)
              if (shut !== -1) { j = shut + tickEnd - j - 1; continue }
            }
            if (!text.startsWith(mark, j) || space(text[j - 1])) continue
            const after = text[j + width]
            if (c === '_' && !(space(after) || punctuation(after))) continue
            // Not a part of a longer run, as the stars of strong in emphasis
            const run = runEnd(text, j, c) - j
            if (width === 1 && run === 2) { j += 1; continue }
            found = j + (run > width && width === 1 ? run - 1 : 0)
            break
          }
          if (found !== -1 && found > i + width) {
            const from = i + (end - i) - width
            spans.push({ kind: width === 2 ? 'strong' : 'emphasis', s: from + width, e: found, os: from, oe: found + width })
            i = found + width
            continue
          }
        }
        i = end
        continue
      }
      i++
    }
    return spans
  }

  // The leaves of lines of text, for the block owner
  const inlines = (owner, lines) => {
    const out = []
    if (!lines.length) return out
    // Typed spaces at the end of the line belong to the text
    const last = lines[lines.length - 1]
    const { text, at } = flatten(lines)
    const map = index => at[index]
    const end = last.e
    owner.e = Math.max(owner.e, end)

    const plain = (a, b) => {
      const pattern = /\n/g
      let from = a
      let match
      const piece = text.slice(a, b)
      while ((match = pattern.exec(piece)) !== null) {
        const k = a + match.index
        if (k > from) out.push(leaf(owner, 'text', map(from), map(k)))
        const s = map(k)
        const e = map(k + 1)
        const soft = { kind: 'soft', s, e, os: s, oe: e, block: owner }
        hidden.push([s, e])
        leaves.push(soft)
        out.push(soft)
        from = k + 1
      }
      if (b > from) out.push(leaf(owner, 'text', map(from), map(b)))
    }

    let from = 0
    for (const span of spansOf(text)) {
      plain(from, span.os)
      const os = map(span.os), oe = map(span.oe)
      if (span.kind === 'role') {
        const name = span.role
        if (span.to <= span.from) out.push(leaf(owner, 'role', os, oe, os, oe, { role: name, bare: true }))
        else {
          const inner = text.slice(span.from, span.to)
          const titled = TITLED.exec(inner)
          const s = titled ? span.from + titled[1].length : span.from
          const e = titled ? s + titled[2].length : span.to
          out.push(leaf(owner, 'role', map(s), map(e), os, oe, { role: name }))
        }
      } else {
        out.push(leaf(owner, span.kind, map(span.s), map(span.e), os, oe, span.bare ? { bare: true } : {}))
      }
      from = span.oe
    }
    plain(from, text.length)

    // Hidden markup at the start or the end: an empty text gives the caret
    // a place outside of it
    const first = out[0]
    if (first && first.os < first.s) out.unshift(leaf(owner, 'text', first.os, first.os))
    const final = out[out.length - 1]
    if (final && final.kind !== 'soft' && final.oe > final.e && final.oe === end) out.push(leaf(owner, 'text', end, end))
    if (!out.length) out.push(leaf(owner, 'text', lines[0].s, lines[0].s))
    return out
  }

  // One line of text: a caption, a cell, the value of an option
  const textLine = (kind, range, parent) => {
    const b = { kind, type: kind, s: range.s, e: range.e, parent }
    b.inlines = inlines(b, [range])
    b.e = range.e
    return b
  }

  // Blocks -------------------------------------------------------------------

  const raw = (type, lines, parent, extra = {}) => {
    const s = lines[0].s, e = lines[lines.length - 1].e
    const b = { kind: 'raw', type, s, e, parent, ...extra }
    b.inlines = [leaf(b, 'raw', s, e)]
    return b
  }

  // Lines shown as they are written, as code: a leaf per line, without the
  // indentation that all its lines share
  const code = (type, lines, parent) => {
    const filled = lines.filter(line => !blank(line))
    const indent = filled.length ? Math.min(...filled.map(indentOf)) : 0
    const s = lines[0].s
    const e = lines[lines.length - 1].e
    const b = { kind: 'raw', type, s, e, parent, code: true, indent }
    b.inlines = []
    let hiddenFrom = s
    lines.forEach((line, i) => {
      const start = Math.min(line.s + indent, line.e)
      if (i === 0) {
        if (start > s) hidden.push([s, start])
      } else {
        const soft = { kind: 'soft', newline: true, s: hiddenFrom, e: start, os: hiddenFrom, oe: start, block: b }
        hidden.push([soft.s, soft.e])
        leaves.push(soft)
        b.inlines.push(soft)
      }
      b.inlines.push(leaf(b, 'raw', start, line.e))
      hiddenFrom = line.e
    })
    return b
  }

  const levelOf = level => {
    const key = `#${level}`
    if (!levels.includes(key)) levels.push(key)
    return level
  }

  const atxHeading = (line, parent) => {
    const text = textOf(line)
    const open = ATX.exec(text)
    let titleEnd = line.e
    while (titleEnd > line.s + open[0].length && /[ \t]/.test(source[titleEnd - 1])) titleEnd--
    const closing = /[ \t]+#+$/.exec(source.slice(line.s + open[0].length, titleEnd))
    const kept = titleEnd
    if (closing) titleEnd -= closing[0].length
    const titleStart = line.s + open[0].length
    const b = { kind: 'heading', type: 'atx', s: line.s, e: line.e, parent, level: levelOf(open[2].length) }
    b.title = { s: titleStart, e: Math.max(titleEnd, titleStart) }
    hidden.push([line.s, titleStart])
    if (closing) hidden.push([titleEnd, kept])
    b.inlines = inlines(b, [{ s: titleStart, e: closing ? titleEnd : line.e }])
    return b
  }

  const setextHeading = (lines, underline, parent) => {
    const level = textOf(underline).trim()[0] === '=' ? 1 : 2
    const b = { kind: 'heading', type: 'setext', s: lines[0].s, e: underline.e, parent, level: levelOf(level) }
    b.title = { s: lines[0].s, e: lines[lines.length - 1].e }
    b.setext = { s: underline.s, e: underline.e }
    hidden.push([lines[lines.length - 1].e, underline.e])
    b.inlines = inlines(b, lines)
    b.e = underline.e
    return b
  }

  // '(label)=', the label is shown
  const target = (line, parent) => {
    const match = TARGET.exec(textOf(line))
    const b = { kind: 'target', type: 'target', s: line.s, e: line.e, parent }
    const s = line.s + match[1].length + 1
    b.inlines = [leaf(b, 'label', s, s + match[2].length, line.s, line.e)]
    return b
  }

  // The list of lists of a list-table directive, as a table
  const listTable = (kids, parent, head) => {
    const outer = kids.length === 1 && kids[0].kind === 'list' ? kids[0] : undefined
    if (!outer || !outer.children.length) return undefined
    if (!outer.children.every(item => item.children.length === 1 && item.children[0].kind === 'list'))
      return undefined
    const headers = Number(/:header-rows:\s*(\d+)/.exec(head)?.[1] ?? 0)
    const b = { kind: 'table', type: 'list-table', format: 'list', s: outer.s, e: outer.e, parent, headers }
    b.children = outer.children.map((item, r) => {
      const row = { kind: 'row', type: 'row', s: item.s, e: item.e, parent: b, marker: item.marker, header: r < headers }
      row.children = item.children[0].children.map(inner => {
        const c = { kind: 'cell', type: 'cell', s: inner.s, e: inner.e, parent: row, marker: inner.marker, header: row.header }
        c.children = inner.children
        for (const child of c.children) child.parent = c
        return c
      })
      return row
    })
    return b
  }

  // The cells of a line of a table: [{ s, e }], what is between the bars,
  // without the space after a bar. The bars at its ends can be left out.
  const cellsOf = line => {
    const text = textOf(line)
    const bars = []
    let tick = 0
    for (let i = 0; i < text.length; i++) {
      if (text[i] === '\\') { i++; continue }
      if (text[i] === '`') tick ^= 1
      else if (text[i] === '|' && !tick) bars.push(i)
    }
    if (!bars.length) return undefined
    const indent = text.match(/^ */)[0].length
    const trimmed = text.replace(/[ \t]+$/, '').length
    const edges = [...bars]
    if (edges[0] !== indent) edges.unshift(indent - 1)
    if (edges[edges.length - 1] !== trimmed - 1) edges.push(text.length)
    if (edges.length < 2 || (edges.length === 2 && bars.length < 2)) return undefined
    const cells = []
    for (let k = 0; k + 1 < edges.length; k++) {
      const from = edges[k] + 1
      const s = text[from] === ' ' ? from + 1 : from
      const to = edges[k + 1]
      const e = Math.max(text[to - 1] === ' ' && to - 1 >= s && to < text.length ? to - 1 : to, s)
      cells.push({ s: line.s + s, e: line.s + e })
    }
    return cells
  }

  // A table of lines with bars: its head, the line of
  // '---', its rows. undefined for another one, shown as it is written.
  const pipeTable = (lines, parent) => {
    const rows = lines.map((line, i) => i === 1 ? null : cellsOf(line))
    if (rows.some((row, i) => i !== 1 && !row)) return undefined
    const columns = rows[0].length
    if (rows.some(row => row && row.length !== columns)) return undefined
    const delimiter = textOf(lines[1]).trim().replace(/^\|/, '').replace(/\|$/, '').split('|').map(cell => cell.trim())
    if (delimiter.length !== columns) return undefined
    const s = lines[0].s + indentOf(lines[0]), e = lines[lines.length - 1].e
    // Written again with the indentation of its first line: only spaces,
    // not the '>' of a quote
    const column = s - lineStart(s)
    if (lines.some(line => source.slice(lineStart(line.s), line.s + indentOf(line)) !== ' '.repeat(column))) return undefined
    hidden.push([s, e])
    const b = {
      kind: 'table', type: 'pipe-table', format: 'pipe', s, e, parent, headers: 1, indent: column,
      align: delimiter.map(cell => cell.startsWith(':') && cell.endsWith(':') ? 'center' : cell.endsWith(':') ? 'right' : cell.startsWith(':') ? 'left' : '')
    }
    b.children = rows.filter(Boolean).map((cells, r) => {
      const row = { kind: 'row', type: 'row', parent: b, header: r === 0 }
      row.children = cells.map(range => {
        const c = { kind: 'cell', type: 'cell', parent: row, header: row.header }
        c.children = [textLine('line', range, c)]
        c.s = range.s
        c.e = range.e
        return c
      })
      row.s = Math.min(...row.children.map(c => c.s))
      row.e = Math.max(...row.children.map(c => c.e))
      return row
    })
    return b
  }

  // The mark of the fence that closes a directive
  const closeMark = line => {
    const text = textOf(line)
    const s = line.s + text.match(/^ */)[0].length
    return { s, e: s + text.trim().length }
  }

  // '```{name} argument', its options and its content, up to the fence that
  // closes it; also a fence of code, as the code-block directive
  const directive = (lines, i, parent) => {
    const first = lines[i]
    const text = textOf(first)
    const fence = FENCE.exec(text) ?? COLON_FENCE.exec(text)
    const mark = fence[2]
    const info = fence[3]
    // The fence that closes it, else the end of what holds it
    const closer = new RegExp(`^ {0,3}${mark[0] === '`' ? '`' : mark[0] === '~' ? '~' : ':'}{${mark.length},}[ \\t]*$`)
    let close = i + 1
    while (close < lines.length && !closer.test(textOf(lines[close]))) close++
    const closed = close < lines.length
    const inner = lines.slice(i + 1, close)
    const last = closed ? lines[close] : inner[inner.length - 1] ?? first

    const head = /^\{([^}\s]+)\}/.exec(info.trimStart())
    const at = first.s + fence[1].length + mark.length
    // A fence closed on the next line is still being typed, as '```{gr': it
    // is text until Enter gives it a line of content
    if (!head && closed && close === i + 1) {
      const s = first.s + fence[1].length
      const b = { kind: 'paragraph', type: 'fence-open', s, e: first.e, parent }
      b.fence = { open: { s, e: at }, close: closeMark(lines[close]) }
      b.inlines = [leaf(b, 'text', s, first.e)]
      hidden.push([lines[close].s, lines[close].e])
      return { block: b, next: close + 1 }
    }
    let name, nameEnd, args
    if (head) {
      name = head[1]
      nameEnd = at + (info.length - info.trimStart().length) + head[0].length
    } else {
      // Code: its language is its argument
      name = 'code-block'
      nameEnd = at
    }
    const rest = source.slice(nameEnd, first.e)
    if (rest.trim()) {
      const s = nameEnd + rest.match(/^[ \t]*/)[0].length
      args = { s, e: nameEnd + rest.replace(/[ \t]+$/, '').length }
      // The language of a fence of code is its first word
      if (!head) args.e = args.s + source.slice(args.s, args.e).split(/\s/)[0].length
    }
    const spec = directiveSpec(name)
    const b = {
      kind: 'directive', type: head ? 'directive' : 'fence', s: first.s, e: last.e, parent, name,
      card: spec.card, takesOptions: head ? takesOptions(name) : false,
      fence: { mark, open: { s: at - mark.length, e: at }, close: closed ? closeMark(lines[close]) : undefined }
    }
    b.head = { s: first.s, e: nameEnd }
    hidden.push([first.s, nameEnd])
    if (closed) hidden.push([lines[close].s, lines[close].e])
    b.children = []
    b.headEnd = first.e
    b.takesContent = spec.content !== false
    b.content = spec.content

    if (args) {
      b.children.push(textLine('caption', args, b))
      if (args.e < first.e) hidden.push([args.e, first.e])
    } else if (spec.argument) {
      // An empty caption, to type the argument in
      const slot = textLine('caption', { s: first.e, e: first.e }, b)
      slot.empty = true
      b.children.push(slot)
    }
    if (b.children[0]) b.children[0].hint = spec.argument || 'argument'

    // ':option: value' lines, or a '---' block of them
    let k = 0
    let optionText = ''
    if (head) {
      if (inner[0] && /^---[ \t]*$/.test(textOf(inner[0]))) {
        let end = 1
        while (end < inner.length && !/^---[ \t]*$/.test(textOf(inner[end]))) end++
        if (end < inner.length) {
          const block = raw('options', inner.slice(0, end + 1), b)
          b.children.push(block)
          optionText = source.slice(block.s, block.e).replace(/^(\s*)([\w-]+):/gm, '$1:$2:')
          b.headEnd = block.e
          k = end + 1
        }
      } else {
        const found = []
        while (k < inner.length && OPTION.test(textOf(inner[k]))) found.push(inner[k++])
        if (found.length) {
          const list = { kind: 'options', type: 'options', s: found[0].s, e: found[found.length - 1].e, parent: b }
          list.children = found.map(line => option(line, list, name))
          b.children.push(list)
          optionText = source.slice(list.s, list.e)
          b.headEnd = list.e
        }
      }
    }
    while (k < inner.length && blank(inner[k])) k++
    let content = inner.slice(k)
    while (content.length && blank(content[content.length - 1])) content.pop()
    if (!content.length) return { block: b, next: close + 1 }

    if (spec.content === 'rst') {
      const kids = blocks(content, b)
      const table = name === 'list-table' ? listTable(kids, b, optionText) : undefined
      b.children.push(...(table ? [table] : kids))
    } else if (spec.content === 'table') {
      const kids = blocks(content, b)
      b.children.push(...(kids.length === 1 && kids[0].kind === 'table' ? kids : [code('content', content, b)]))
    } else {
      b.children.push(code('content', content, b))
    }
    return { block: b, next: close + 1 }
  }

  // ':name: value' of a directive: a flag has no value
  const option = (line, parent, directive) => {
    const text = textOf(line)
    const match = OPTION.exec(text)
    const label = match[1]
    const b = { kind: 'option', type: 'field', s: line.s, e: line.e, parent, name: label }
    const nameS = line.s + 1
    const nameE = nameS + label.length
    if (optionSpec(directive, label) === FLAG) b.flag = true
    else b.hint = optionHint(directive, label)
    const valueS = match[2] ? line.s + text.indexOf(match[2], label.length + 2) : undefined
    b.inlines = [leaf(b, 'name', nameS, nameE, line.s, valueS ?? nameE + 1)]
    if (valueS !== undefined) {
      b.inlines.push(leaf(b, 'text', valueS, line.e))
    } else {
      b.inlines.push(leaf(b, 'text', line.e, line.e))
      b.empty = true
    }
    return b
  }

  // Whether a line starts a block that ends a paragraph before it
  const interrupts = (line, inList) => {
    const text = textOf(line)
    if (ATX.test(text) || FENCE.test(text) || COLON_FENCE.test(text) || THEMATIC.test(text) || QUOTE.test(text)) return true
    if (HTML.test(text) || MATH.test(text) || TARGET.test(text)) return true
    if (BULLET.test(text) && (inList || !/^[ \t]*$/.test(text.slice(BULLET.exec(text)[0].length)))) return true
    const ordered = ORDERED.exec(text)
    return Boolean(ordered && (inList || ordered[2] === '1') && !/^[ \t]*$/.test(text.slice(ordered[0].length)))
  }

  // A list from line i: its items, while they are of the same kind
  const list = (lines, i, parent) => {
    const kindOf = text => {
      const bullet = BULLET.exec(text)
      if (bullet) return { match: bullet, key: bullet[2], width: bullet[1].length + 1, gap: bullet[3] }
      const ordered = ORDERED.exec(text)
      if (ordered) return { match: ordered, key: ordered[3], width: ordered[1].length + ordered[2].length + 1, gap: ordered[4] }
      return undefined
    }
    const start = kindOf(textOf(lines[i]))
    const b = { kind: 'list', type: 'list', s: lines[i].s, e: lines[i].e, parent, ordered: !/[-+*]/.test(start.key) }
    b.children = []
    let k = i
    while (k < lines.length) {
      const line = lines[k]
      const marker = kindOf(textOf(line))
      if (!marker || marker.key !== start.key) break
      const gap = marker.gap.length > 4 || !marker.gap ? 1 : marker.gap.length
      const column = marker.width + gap
      const markerS = line.s + marker.match[1].length
      const item = { kind: 'item', type: 'item', s: markerS, e: line.e, parent: b, marker: { s: markerS, e: line.s + marker.width } }
      hidden.push([item.marker.s, item.marker.e])
      const body = [{ s: Math.min(line.s + column, line.e), e: line.e }]
      if (blank(body[0])) body[0] = { s: line.e, e: line.e }
      let j = k + 1
      let lazy = !blank(body[0])
      while (j < lines.length) {
        const next = lines[j]
        if (blank(next)) {
          // A blank line, the item goes on when what follows is indented
          let m = j
          while (m < lines.length && blank(lines[m])) m++
          if (m < lines.length && indentOf(lines[m]) >= column) {
            for (; j < m; j++) body.push({ s: lines[j].e, e: lines[j].e })
            lazy = false
            continue
          }
          break
        }
        if (indentOf(next) >= column) {
          body.push(strip(next, column))
          lazy = true
        } else if (lazy && !interrupts(next, true) && !kindOf(textOf(next))) {
          body.push(strip(next, indentOf(next)))
        } else break
        j++
      }
      const filled = body.filter(l => !blank(l))
      item.children = filled.length ? blocks(body, item) : []
      item.e = Math.max(item.marker.e, ...item.children.map(c => c.e), filled.length ? filled[filled.length - 1].e : 0)
      b.children.push(item)
      b.e = item.e
      k = j
      // The next item of the list, after blank lines
      let m = k
      while (m < lines.length && blank(lines[m])) m++
      const after = m < lines.length ? kindOf(textOf(lines[m])) : undefined
      if (!after || after.key !== start.key) break
      k = m
    }
    return { block: b, next: k }
  }

  function blocks(lines, parent) {
    const out = []
    let i = 0
    while (i < lines.length) {
      const line = lines[i]
      const text = textOf(line)
      if (blank(line)) { i++; continue }

      // Front matter
      if (parent.kind === 'document' && line.s === 0 && /^---[ \t]*$/.test(text)) {
        let end = 1
        while (end < lines.length && !/^(---|\.\.\.)[ \t]*$/.test(textOf(lines[end]))) end++
        if (end < lines.length) {
          out.push(code('frontmatter', lines.slice(0, end + 1), parent))
          i = end + 1
          continue
        }
      }

      if (indentOf(line) >= 4) {
        let end = i + 1
        while (end < lines.length && (blank(lines[end]) || indentOf(lines[end]) >= 4)) end++
        while (end > i && blank(lines[end - 1])) end--
        out.push(code('indented', lines.slice(i, end), parent))
        i = end
        continue
      }
      if (FENCE.test(text) || COLON_FENCE.test(text)) {
        const { block, next } = directive(lines, i, parent)
        out.push(block)
        i = next
        continue
      }
      if (MATH.test(text)) {
        let end = i
        if (!/\$\$[ \t]*$/.test(text.trim().slice(2)) || text.trim() === '$$')
          while (++end < lines.length && !/\$\$[ \t]*$/.test(textOf(lines[end])));
        end = Math.min(end, lines.length - 1)
        out.push(code('math', lines.slice(i, end + 1), parent))
        i = end + 1
        continue
      }
      if (ATX.test(text)) {
        out.push(atxHeading(line, parent))
        i++
        continue
      }
      if (TARGET.test(text)) {
        out.push(target(line, parent))
        i++
        continue
      }
      if (COMMENT.test(text)) {
        let end = i
        while (end + 1 < lines.length && COMMENT.test(textOf(lines[end + 1]))) end++
        out.push(raw('comment', lines.slice(i, end + 1), parent))
        i = end + 1
        continue
      }
      if (THEMATIC.test(text)) {
        out.push(raw('rule', [line], parent))
        i++
        continue
      }
      if (QUOTE.test(text)) {
        const inner = []
        let end = i
        while (end < lines.length && QUOTE.test(textOf(lines[end]))) {
          const match = QUOTE.exec(textOf(lines[end]))
          inner.push({ s: lines[end].s + match[0].length, e: lines[end].e })
          end++
        }
        const b = { kind: 'quote', type: 'quote', s: line.s, e: lines[end - 1].e, parent }
        for (let k = i; k < end; k++) hidden.push([lines[k].s, inner[k - i].s])
        b.children = blocks(inner, b)
        out.push(b)
        i = end
        continue
      }
      if (BULLET.test(text) || ORDERED.test(text)) {
        const { block, next } = list(lines, i, parent)
        out.push(block)
        i = next
        continue
      }
      if (HTML.test(text)) {
        let end = i
        while (end + 1 < lines.length && !blank(lines[end + 1])) end++
        out.push(raw('html', lines.slice(i, end + 1), parent))
        i = end + 1
        continue
      }
      // A table: a line with bars, then the line of its columns
      if (text.includes('|') && i + 1 < lines.length && DELIMITER_ROW.test(textOf(lines[i + 1])) && textOf(lines[i + 1]).includes('-')) {
        let end = i + 2
        while (end < lines.length && !blank(lines[end]) && textOf(lines[end]).includes('|') && !interrupts(lines[end], false)) end++
        const rows = lines.slice(i, end)
        out.push(pipeTable(rows, parent) ?? code('table', rows, parent))
        i = end
        continue
      }

      // A paragraph, or the title of a heading over its underline
      let end = i + 1
      let underline
      while (end < lines.length && !blank(lines[end])) {
        if (SETEXT.test(textOf(lines[end]))) {
          underline = lines[end]
          break
        }
        if (interrupts(lines[end], false)) break
        end++
      }
      const own = lines.slice(i, end).map(l => strip(l, 3))
      if (underline) {
        out.push(setextHeading(own, underline, parent))
        i = end + 1
        continue
      }
      const b = { kind: 'paragraph', type: 'paragraph', s: own[0].s, e: own[own.length - 1].e, parent }
      b.inlines = inlines(b, own)
      out.push(b)
      i = end
    }
    return out
  }

  const root = { kind: 'document', type: 'document', s: 0, e: source.length, parent: null }
  const lines = lineStarts.map((s, i) => ({ s, e: i + 1 < lineStarts.length ? lineStarts[i + 1] - 1 : source.length }))
  root.children = blocks(lines, root)
  leaves.sort((a, b) => a.s - b.s)
  return { root, leaves, hidden, source, lineStarts, levels, format: 'md' }
}
