// What to complete at the caret, from the text of the line before it, and
// what the role under the pointer is. The answers come from the Doctools
// backend, which knows the roles, the directives and the targets of the
// project.

const LIMIT = 50

// The targets of a role, of an inventory for an external one
function targets(role, partial, skip, closing) {
  const external = /^external\+([^\s:]+):(\S+)$/.exec(role)
  return {
    request: external
      ? { completion: 'inventory_targets', inventory: external[1], role: external[2] }
      : { completion: 'local_targets', role },
    partial,
    skip,
    item: entry => entry.name + closing,
    // What an entry points to is shown beside it. A page of the project
    // is named from the top of the documentation.
    preview: entry => ({ role, target: role === 'doc' ? `/${entry.name}` : String(entry.name) })
  }
}

// The completion at the end of 'prefix', 'suffix' is the rest of the line:
// { request, partial, skip, item } or undefined. request is the question for
// the backend, partial the text already typed, skip the characters after the
// caret that the completion replaces, item(entry) the text to insert.
export function completionAt(prefix, suffix = '', markdown = false) {
  if (markdown) return markdownCompletionAt(prefix, suffix)
  const skipOf = (...closings) => closings.find(c => suffix.startsWith(c))?.length ?? 0

  // :role:`title <[caret]
  let match = /:(\S+):`[^`]*<([^>]*)$/.exec(prefix)
  if (match) return targets(match[1], match[2], skipOf('>`', '>'), '>`')

  // :role:`[caret]
  match = /:(\S+):`([^`]*)$/.exec(prefix)
  if (match) return targets(match[1], match[2], skipOf('`'), '`')

  // :external+inventory:[caret]
  match = /:external\+([^\s:]+):(\w*)$/.exec(prefix)
  if (match) {
    return {
      request: { completion: 'inventory_types', inventory: match[1] },
      partial: match[2],
      skip: skipOf(':`', ':'),
      item: entry => entry.name + ':`'
    }
  }

  // :external+[caret]
  match = /:external\+(\S*)$/.exec(prefix)
  if (match)
    return { request: { completion: 'inventory' }, partial: match[1], skip: skipOf(':'), item: entry => entry.name + ':' }

  // :[caret], :py:[caret]
  match = /(?:^|\s):((?:[\w+-]+:)?[\w+-]*)$/.exec(prefix)
  if (match) {
    return {
      request: { completion: 'roles' },
      partial: match[1],
      skip: 0,
      item: entry => entry.partial ? entry.name : entry.name + ':`'
    }
  }

  // .. [caret]
  match = /^\s*\.\.\s+([\w:-]*)$/.exec(prefix)
  if (match && !match[1].endsWith('::'))
    return { request: { completion: 'directives' }, partial: match[1], skip: 0, item: entry => entry.name + '::' }

  return undefined
}

// The same in Markdown: {role}`target`, {external+inventory:role}`target`,
// and the directives after the fence that opens them, '```{name}'
function markdownCompletionAt(prefix, suffix) {
  const skipOf = (...closings) => closings.find(c => suffix.startsWith(c))?.length ?? 0

  // {role}`title <[caret]
  let match = /\{([^\s{}]+)\}`[^`]*<([^>]*)$/.exec(prefix)
  if (match) return targets(match[1], match[2], skipOf('>`', '>'), '>`')

  // {role}`[caret]
  match = /\{([^\s{}]+)\}`([^`]*)$/.exec(prefix)
  if (match) return targets(match[1], match[2], skipOf('`'), '`')

  // The directives, right after the fence: ```[caret], ```{[caret]. Without
  // the brace, code comes first: it goes to its content, the fence is its own
  match = /^([\s>]*)(`{3,}|:{3,})(\{?)([\w:-]*)$/.exec(prefix)
  if (match && (match[3] || !match[4])) {
    const brace = match[3] ? '' : '{'
    return {
      request: { completion: 'directives' },
      partial: match[4],
      skip: skipOf('}'),
      first: brace && match[2][0] === '`' ? [{ name: 'code-block', text: `\n${match[1]}`, label: 'code-block', display: 'code' }] : [],
      item: entry => entry.text ?? `${brace}${entry.name}}`
    }
  }

  // {external+inventory:[caret]
  match = /\{external\+([^\s:]+):(\w*)$/.exec(prefix)
  if (match) {
    return {
      request: { completion: 'inventory_types', inventory: match[1] },
      partial: match[2],
      skip: skipOf('}`', '}'),
      item: entry => entry.name + '}`'
    }
  }

  // {external+[caret]
  match = /\{external\+(\S*)$/.exec(prefix)
  if (match)
    return { request: { completion: 'inventory' }, partial: match[1], skip: skipOf(':'), item: entry => entry.name + ':' }

  // {[caret], {py:[caret]
  match = /(?:^|[\s(])\{((?:[\w+-]+:)?[\w+-]*)$/.exec(prefix)
  if (match) {
    return {
      request: { completion: 'roles' },
      partial: match[1],
      skip: skipOf('}'),
      item: entry => entry.partial ? entry.name : entry.name + '}`'
    }
  }
  return undefined
}

// The entries that match what is typed, the ones that start with it first:
// [{ label, text, detail }]
export function matching(list, context) {
  const typed = context.partial.toLowerCase()
  const starts = []
  const contains = []
  for (const entry of [...(context.first ?? []), ...list]) {
    const name = String(entry.name).toLowerCase()
    const at = name.indexOf(typed)
    if (at === -1) continue
    const text = context.item(entry)
    const detail = entry.display ?? entry.project ?? entry.domain ?? ''
    const item = { label: entry.label ?? text, text, detail: String(detail ?? '') }
    if (context.preview) {
      item.preview = context.preview(entry)
      item.uri = entry.uri
    }
    ;(at === 0 ? starts : contains).push(item)
  }
  return [...starts, ...contains].slice(0, LIMIT)
}

// Whether a role points into a documentation, the one of the project or the
// one of an inventory, where there is text to show of its target: not a role
// that makes the address of a site. target: what the role resolved to;
// inventory: the one it was found in, when it is not in what is built.
export function hasPreview(role, target, inventory) {
  return role.startsWith('external+') || Boolean(inventory) || !/^[a-z][\w+.-]*:\/\//i.test(target ?? '')
}

// What is shown of where a reference points to, short: the address without
// its scheme
export const shortTarget = target => String(target ?? '').replace(/^https?:\/\/(www\.)?/, '')

// The question for the backend about the role written as 'source'
export function roleQuestion(source) {
  const match = /^:([^`\s]+):`([^`]+)`$/.exec(source) ?? /^\{([^`\s{}]+)\}`([^`]+)`$/.exec(source)
  if (!match) return undefined
  const titled = /^\s*(.+?)\s*<\s*([^<>]+?)\s*>\s*$/.exec(match[2])
  return titled
    ? { role: match[1], title: titled[1], target: titled[2] }
    : { role: match[1], target: match[2].trim() }
}
