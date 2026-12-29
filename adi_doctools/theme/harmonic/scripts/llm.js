"use strict"

import {DOM} from './dom.js'
import {HTMLToMarkdown} from './html2md.js'
import {animateIn, createPresence, createLink, createLineStream,
        createPlainRenderer, createMarkdownRenderer} from './llm-markdown.js'
import {responsesStream, mockStream, kapaStream} from './llm-stream.js'
import {createModelSelector} from './llm-model.js'
import {githubTools} from './llm-github.js'
import {technicalDocsTools} from './llm-technical-docs.js'
import {hasKapaConsent, requestKapaConsent} from './llm-cookie.js'

/**
 * AI assistant chat.
 * A composer floats at the bottom of the page and opens the chat when focused.
 * From $screen-1 up, both sit on the localtoc column, below on the full width.
 */

const SCREEN_1 = '(min-width: 65em)'
const SIDEBAR_DELAY = 150 // ms
const STORE_KEY = 'llm:sessions'

function currentPage () {
  if (state.landing_page)
    return null
  const headings = document.querySelectorAll('.documentwrapper .body :is(h1, h2, h3)')
  const sections = [...headings].map(h => '  '.repeat(h.tagName[1] - 1) + '- ' + [...h.childNodes]
    .filter(n => !n.classList?.contains('headerlink')).map(n => n.textContent).join('').trim())
  return {
    title: document.title,
    url: location.href,
    description: document.querySelector('meta[name="description"]')?.content || '',
    sections: sections.join('\n'),
  }
}

/* An attachment chip, removable when onRemove is given. */
function createChip (kind, label, title, onRemove) {
  const el = DOM.new('span', {className: `chat-attachment ${kind}`, title})
  el.append(DOM.new('span', {className: 'chat-attachment-label', textContent: label}))
  if (onRemove) {
    const remove = createButton('chat-attachment-remove', `Remove ${label}`)
    remove.addEventListener('click', onRemove)
    el.append(remove)
  }
  return el
}

/**
 * Composer attachments, sent with the next question: pictures picked or pasted,
 * and the current page, again after each page load.
 */
function createAttachments (container) {
  let page = true
  let images = []
  const render = () => {
    container.replaceChildren(
      ...images.map(image => createChip('image', image.name, image.name, () => {
        images = images.filter(i => i !== image)
        render()
      })))
  }
  render()
  return {
    add: files => {
      images.push(...[...files].filter(f => f.type.startsWith('image/'))
        .map(file => ({file, name: file.name || 'Pasted image'})))
      render()
    },
    restorePage: () => { page = true },
    take: () => {
      const taken = {page, images}
      page = false
      images = []
      render()
      return taken
    },
  }
}

let state = null // app.state, for the metadata

/**
 * A docs URL as on this site.
 * The replies link both the canonical remote_doc and the remote_alt mirror,
 * which renames some repositories (repotoc .alt).
 */
function docUrl (href) {
  let url
  try {
    url = new URL(href, location.href)
  } catch {
    return href
  }
  const metadata = state.metadata
  if (!metadata?.repotoc || !metadata.remote_doc || !metadata.remote_alt)
    return url.href
  const repotoc = metadata.repotoc
  const full = url.origin + url.pathname
  const base = [metadata.remote_alt, metadata.remote_doc].find(b => full.startsWith(b))
  if (!base)
    return url.href
  const [name, ...rest] = full.slice(base.length).split('/')
  const repo = Object.keys(repotoc).find(k => k === name || repotoc[k].alt === name)
  if (!repo)
    return url.href
  const path = rest.join('/')
  const alt = location.hostname === new URL(metadata.remote_alt).hostname
  const target = alt ? new URL(`${repotoc[repo].alt || repo}/${path}`, metadata.remote_alt) :
                       new URL(`${repo}/${path}`, metadata.remote_doc)
  target.search = url.search
  target.hash = url.hash
  return target.href
}

const STORE_VERSION = 1
const TITLE_MAX = 60

const SUGGESTION_FIRST = 'What is on this page?'
const SUGGESTIONS = [
  'What is libiio?',
  'How do I build a HDL design?',
  'How do I build the Linux kernel?',
  'What is Kuiper Linux?',
  'How do I stream data?',
  'How do I add a device tree overlay?',
  'Do I need a Linux or no-OS driver?',
  'Where do I report an issue?',
  'What is JESD204?',
]
const SUGGESTIONS_SHOWN = 2

function sample (items, n) {
  const pool = [...items]
  for (let i = 0; i < Math.min(n, pool.length); i++) {
    const j = i + Math.floor(Math.random() * (pool.length - i))
    ;[pool[i], pool[j]] = [pool[j], pool[i]]
  }
  return pool.slice(0, n)
}

/* Button named by its tooltip. */
function createButton (className, label, tags) {
  return DOM.new('button', {className, type: 'button', title: label, ariaLabel: label, ...tags})
}

function setLabel (button, label) {
  button.title = button.ariaLabel = label
}

/**
 * Keep the scroller at the bottom while linked; scrolling up unlinks it, and
 * scrolling back down to the bottom, or a fling, links it again.
 */
function createBottomStick (scroller, observed, onStuck) {
  const STICK_MARGIN = 12 // px
  const FLING_WINDOW = 120 // ms
  const FLING_MIN_PX = 200 // px, or FLING_VIEW_FRACTION of the viewport
  const FLING_VIEW_FRACTION = 0.5
  const LEAVE_MS = 300 // ms, after an upward gesture, before it may link again
  const SLIDE_MS = 70 // ms, time constant, settles in about four

  let stuck = true
  const setStuck = next => {
    if (next === stuck)
      return
    stuck = next
    onStuck(stuck)
  }
  let lastTop = scroller.scrollTop
  let samples = [] // recent downward scrolls while unlinked
  let holding = false // touch on the scroller, or mouse down on its scrollbar
  let leaving = 0

  const distance = () => scroller.scrollHeight - scroller.clientHeight - scroller.scrollTop

  /* jump: go to the bottom at once, instead of the CSS scroll-behavior */
  const pin = jump => {
    if (!stuck || holding)
      return
    scroller.scrollTo({top: scroller.scrollHeight, behavior: jump ? 'instant' : 'auto'})
    lastTop = scroller.scrollTop
  }

  const isFling = top => {
    const now = performance.now()
    samples.push({t: now, top})
    while (now - samples[0].t > FLING_WINDOW)
      samples.shift()
    return top - samples[0].top >= Math.max(FLING_MIN_PX, scroller.clientHeight * FLING_VIEW_FRACTION)
  }

  scroller.addEventListener('scroll', () => {
    const top = scroller.scrollTop
    const dist = distance()
    const up = top < lastTop
    const down = top > lastTop
    const was = stuck
    lastTop = top

    const mayLink = !leaving
    if (mayLink && (dist <= 1 || (down && dist <= STICK_MARGIN)))
      setStuck(true)
    else if (up)
      setStuck(false)
    else if (mayLink && down && !stuck && isFling(top))
      setStuck(true)

    if (stuck || up)
      samples = []
    if (stuck && !was)
      pin()
  }, {passive: true})

  /*
   * A smooth follow in flight hides a small upward move from the scroll
   * handler, so an upward gesture unlinks directly.
   * force: even at the very top, where nothing would link it again later.
   */
  const unlink = (force = false) => {
    if (!stuck || (!force && scroller.scrollTop <= 0))
      return
    setStuck(false)
    samples = []
    scroller.scrollTo({top: scroller.scrollTop, behavior: 'instant'})
    lastTop = scroller.scrollTop
    clearTimeout(leaving)
    leaving = setTimeout(() => {
      leaving = 0
      if (distance() <= 1) {
        setStuck(true)
        pin()
      }
    }, LEAVE_MS)
  }
  const hold = on => () => {
    if (holding === on)
      return
    holding = on
    if (!on)
      pin()
  }
  scroller.addEventListener('wheel', e => {
    if (e.deltaY < 0)
      unlink()
  }, {passive: true})
  scroller.addEventListener('keydown', e => {
    if (e.target === scroller && ['ArrowUp', 'PageUp', 'Home'].includes(e.key))
      unlink()
  })
  scroller.addEventListener('touchstart', hold(true), {passive: true})
  scroller.addEventListener('touchend', hold(false))
  scroller.addEventListener('touchcancel', hold(false))
  scroller.addEventListener('mousedown', e => {
    if (e.target === scroller)
      hold(true)()
  })
  window.addEventListener('mouseup', hold(false))

  /* Slide the grown in */
  const reduced_motion = window.matchMedia('(prefers-reduced-motion: reduce)')
  let height = scroller.clientHeight
  let jumped = false
  let offset = 0
  let frame = 0
  let before = 0
  const shift = () => {
    scroller.style.transform = offset ? `translateY(${Math.round(offset)}px)` : ''
  }
  const ease = now => {
    offset *= Math.exp((before - now) / SLIDE_MS)
    before = now
    if (offset < 0.5)
      offset = 0
    shift()
    frame = offset ? requestAnimationFrame(ease) : 0
  }
  const slide = () => {
    const grown = scroller.clientHeight - height
    height = scroller.clientHeight
    if (grown <= 0 || jumped || !stuck || reduced_motion.matches)
      return
    offset += grown
    shift()
    if (!frame) {
      before = performance.now()
      frame = requestAnimationFrame(ease)
    }
  }

  /*
   * Content growth, collapsibles and resizes all resize one of the two.
   * When the scroller itself resized, jump, so the bottom does not drift.
   */
  const ro = new ResizeObserver(entries => {
    const resized = entries.some(entry => entry.target === scroller)
    if (resized)
      slide()
    pin(resized)
  })
  ro.observe(scroller)
  ro.observe(observed)

  return {
    stick (jump) {
      setStuck(true)
      pin(jump)
      if (!jump)
        return
      offset = 0
      shift()
      jumped = true
      requestAnimationFrame(() => requestAnimationFrame(() => { jumped = false }))
    },
    unlink () {
      unlink(true)
    }
  }
}

/*
 * Session DOM:
 * thread > session > turn > msg[data-role] > msg-body > part[data-part]
 * The user message has a text part, the output has activities and text parts,
 * in arrival order. An activity holds thinking and tool parts.
 */
function createMessage (turn, role) {
  const root = DOM.new('article', {className: 'msg', state: 'streaming'})
  root.dataset.role = role
  const body = DOM.new('div', {className: 'msg-body'})
  root.append(DOM.new('div', {className: 'msg-role', textContent: role}), body)
  turn.append(root)
  return {
    el: root,
    body,
    end (state = 'done') {
      root.dataset.state = state
    }
  }
}

/* Streamed text, rendered line by line by renderer(root, options). */
function createStreamPart (parent, kind, renderer, options) {
  const root = DOM.new('div', {className: 'part', state: 'streaming'})
  root.dataset.part = kind
  parent.append(root)
  const stream = createLineStream(renderer(root, options))
  return {
    kind,
    write: chunk => stream.write(chunk),
    end () {
      stream.end()
      root.dataset.state = 'done'
    }
  }
}

function createUserMessage (turn, text, files = []) {
  const msg = createMessage(turn, 'user')
  if (files.length) {
    const names = files.map(f => f.name).join('\n')
    msg.el.append(DOM.new('div', {className: 'msg-files', role: 'img', title: names, ariaLabel: `Attached: ${names}`}))
  }
  const part = createStreamPart(msg.body, 'text', createPlainRenderer)
  part.write(text)
  part.end()
  msg.end()
  return msg
}

/* "query" in "repos", count results. */
function searched (query, repos, count) {
  const names = [...new Set(repos ?? [])].sort().join(', ')
  return `"${query}"` + (names ? ` in "${names}"` : '') + (count === undefined ? '' : `, ${count} results`)
}

function githubViews () {
  const target = label => (input, output) => output?.url ? createLink(output.url, label(input, output)) :
    DOM.new('span', {textContent: label(input, output)})
  const query = kind => (input, output) => `GitHub ${kind} ${searched(input.query, output?.repos, output?.count)}`
  const path = input => `${input.repo}/${input.path ?? ''}`
  const item = (input, output) => `${input.repo}#${input.number}` + (output ? ` ${output.title}` : '')
  return {
    search_issues: {running: 'Searching', done: 'Searched', target: target(query('issues'))},
    search_repos: {running: 'Searching', done: 'Searched', target: target(query('repositories'))},
    list_dir: {running: 'Listing', done: 'Listed', target: target(path)},
    read_file: {running: 'Reading', done: 'Read', target: target(path)},
    get_issue: {running: 'Reading', done: 'Read', target: target(item)},
    get_pull: {running: 'Reading', done: 'Read', target: target(item)},
  }
}

const TOOL_VIEWS = {
  read: {
    running: 'Reading',
    done: 'Read',
    target: (input, output) => createLink(docUrl(input.url), output?.title || docUrl(input.url)),
  },
  search_docs: {
    running: 'Searching',
    done: 'Searched',
    target: (input, output) => DOM.new('span', {
      textContent: searched(input.query,
        output?.results?.length ? output.results.map(r => r.repository).filter(Boolean) : input.repositories,
        output && (output.results?.length ?? 0)),
    }),
  },
  ...githubViews(),
  search_technical_docs: {
    running: 'Searching',
    done: 'Searched',
    target: (input, output) => DOM.new('span', {
      textContent: `technical docs "${input.query}"` + (output ? `, ${output.count} results` : ''),
    }),
  },
  read_technical_doc: {
    running: 'Reading',
    done: 'Read',
    target: (input, output) => output?.url ?
      createLink(output.trace, `${output.name}, lines ${output.from}-${output.to}`) :
      DOM.new('span', {textContent: input.path.split('/').pop()}),
  },
  grep_technical_doc: {
    running: 'Searching',
    done: 'Searched',
    target: (input, output) => output?.url ?
      createLink(output.trace, `${output.name} for "${input.pattern}", ${output.count} matches`) :
      DOM.new('span', {textContent: `${input.path.split('/').pop()} for "${input.pattern}"`}),
  },
}
const DEFAULT_TOOL_VIEW = {running: 'Calling', done: 'Called', target: () => null}

const SEARCH_TEXT_MAX = 600

function searchTool (search) {
  const keys = Object.keys(search.$.keyCheckbox)
  const repotoc = state.metadata?.repotoc ?? {}
  const fallback = state.landing_page && keys.includes('system-level') ? ['system-level'] : []
  const listed = keys.map(key => {
    const {name, description} = repotoc[key] ?? {}
    return `- ${key}` + (name ? `: ${name}` : '') + (description ? `, ${description}` : '')
  })
  return {
    name: 'search_docs',
    description: 'Search the documentation by keywords. Returns sections with title, url and an excerpt, read the url for the full page.',
    parameters: {
      type: 'object',
      properties: {
        query: {
          type: 'string',
          description: 'Few keywords, like part names. Avoid questions. Name repositories in repositories, not here: ' +
            '"ad1234" with ["linux", "no-OS"], not "ad1234 linux no-OS driver".',
        },
        repositories: {
          type: 'array',
          items: {type: 'string', enum: keys},
          description: `Documentation to search, empty for ${fallback.length ? 'system-level' : 'the current one'}. ` +
            'Pick the ones that fit the question: system-level for evaluation boards, solutions, and ' +
            'applications; linux and no-OS for drivers, hdl for FPGA-related, like AXI and DMA.' +
            `\n${listed.join('\n')}`,
        },
      },
      required: ['query'],
    },
    async run ({query = '', repositories = []}, signal) {
      const chosen = repositories.length > 0
      if (!chosen)
        repositories = fallback
      let results = await search.background_query(String(query), {repositories, signal})
      if (!results.length && !chosen)
        results = await search.background_query(String(query), {repositories: keys, signal})
      return {
        output: results.map(({repository, title, url, text}) =>
          ({repository, title, url, text: text.slice(0, SEARCH_TEXT_MAX)})),
        display: {results: results.map(({repository, title, url}) => ({repository, title, url}))},
      }
    },
  }
}

const READ_MAX = 12000

function readTool () {
  return {
    name: 'read',
    description: 'Read a documentation page by the full https url of a search_docs result, as markdown, from a character offset. Not for datasheets, use read_technical_doc.',
    parameters: {
      type: 'object',
      properties: {
        url: {type: 'string'},
        offset: {type: 'integer', description: 'First character, from 0.'},
      },
      required: ['url'],
    },
    async run ({url, offset = 0}, signal) {
      const target = new URL(url, location.href)
      const allowed = [location.href, state.metadata?.remote_doc, state.metadata?.remote_alt]
        .filter(Boolean).map(u => new URL(u, location.href).origin)
      if (!allowed.includes(target.origin))
        throw new Error('Only documentation pages can be read.')
      const response = await fetch(target, {signal})
      if (!response.ok)
        throw new Error(`HTTP ${response.status}`)
      const doc = new DOMParser().parseFromString(await response.text(), 'text/html')
      const body = doc.querySelector('.documentwrapper .body')
      if (!body)
        throw new Error('Not a documentation page.')
      const markdown = new HTMLToMarkdown(target.href).convert(body)
      const next = offset + READ_MAX
      const title = doc.title
      return {
        output: {title, url: target.href, length: markdown.length, text: markdown.slice(offset, next),
                 ...next < markdown.length ? {next} : {}},
        display: {title},
      }
    },
  }
}

function createToolPart (parent, call) {
  const view = Object.hasOwn(TOOL_VIEWS, call.name) ? TOOL_VIEWS[call.name] : DEFAULT_TOOL_VIEW
  const root = DOM.new('div', {className: 'part', tool: call.name, state: 'running'})
  root.dataset.part = 'tool'
  parent.append(root)
  const render = (state, output) => {
    root.dataset.state = state
    const verb = DOM.new('span', {
      className: 'tool-verb',
      textContent: state === 'done' ? view.done : view.running
    })
    root.replaceChildren(verb, ' ', view.target(call.input, output) || call.name)
  }
  render('running')
  return {
    result (output) {
      render('done', output)
    },
    abort () {
      if (root.dataset.state === 'running')
        root.dataset.state = 'aborted'
    }
  }
}

/** Button toggling a collapsible body. */
function createCollapsible (parent, state) {
  const root = DOM.new('div', {className: 'activity', state})
  const status = DOM.new('button', {className: 'activity-status', type: 'button', ariaExpanded: 'false'})
  const wrap = DOM.new('div', {className: 'activity-wrap'})
  const body = DOM.new('div', {className: 'activity-body'})
  wrap.append(body)
  root.append(status, wrap)
  parent.append(root)
  const toggle = open => {
    status.ariaExpanded = String(open)
    wrap.inert = !open
  }
  toggle(false)
  status.addEventListener('click', () => toggle(status.ariaExpanded !== 'true'))
  return {root, status, body, toggle}
}

/** Collapsible with the thinking and tool calls. */
function createActivity (parent) {
  const {root, status, body, toggle} = createCollapsible(parent, 'active')
  let tools = 0
  const render = () => {
    const active = root.dataset.state === 'active'
    const called = tools ? `, called ${tools} tool${tools === 1 ? '' : 's'}` : ''
    status.textContent = (active ? 'Thinking' : 'Thought') + called + (active ? '...' : '')
  }
  render()
  return {
    body,
    toolCalled () {
      tools++
      render()
    },
    finish () {
      root.dataset.state = 'done'
      toggle(false)
      render()
    }
  }
}

/** Error message, with the reason one click away. */
function createError (parent, ev) {
  if (!ev.detail) {
    parent.append(DOM.new('div', {className: 'part', textContent: ev.message}))
    return
  }
  const {status, body} = createCollapsible(parent, 'error')
  status.textContent = ev.message
  body.append(DOM.new('pre', {className: 'activity-detail', textContent: ev.detail}))
}

/**
 * Output message, consumes the stream events.
 * live: streaming.
 */
function createOutputMessage (turn, popup, live) {
  const msg = createMessage(turn, 'output')
  const button = DOM.new('button', {className: 'msg-sources', type: 'button', hidden: true, ariaExpanded: 'false', ariaHasPopup: 'dialog'})
  const sources = createSources(items => {
    button.hidden = !items.length
    button.textContent = `${items.length} ${items.length === 1 ? 'Source' : 'Sources'}`
    popup.refresh(button, items)
  })
  button.addEventListener('click', () => popup.toggle(button, sources.list()))
  msg.el.append(button)

  const working = DOM.new('div', {className: 'msg-working', role: 'status', textContent: 'Warming up...'})
  msg.el.append(working)
  msg.el.dataset.state = 'pending'
  const started = () => {
    if (msg.el.dataset.state !== 'pending')
      return
    working.remove()
    msg.el.dataset.state = 'streaming'
  }

  const calls = new Map() // id: {call, part}
  let activity = null
  let current = null // streaming thinking or text part

  const closeCurrent = () => {
    if (!current)
      return
    current.end()
    current = null
  }
  const closeActivity = () => {
    if (!activity)
      return
    closeCurrent()
    activity.finish()
    activity = null
  }
  const openActivity = () => {
    if (!activity) {
      closeCurrent()
      activity = createActivity(msg.body)
    }
    return activity
  }
  const streamInto = (parent, kind) => {
    if (!current || current.kind !== kind) {
      closeCurrent()
      const onLink = kind === 'text' ? (url, title) => sources.cite(url, title) : undefined
      current = createStreamPart(parent, kind, createMarkdownRenderer, {reveal: live, onLink, href: docUrl})
    }
    return current
  }

  return {
    el: msg.el,
    handle (ev) {
      started()
      switch (ev.type) {
        case 'thinking':
          streamInto(openActivity().body, 'thinking').write(ev.delta)
          break
        case 'tool_call': {
          const a = openActivity()
          closeCurrent()
          calls.set(ev.id, {call: ev, part: createToolPart(a.body, ev)})
          a.toolCalled()
          if (ev.name === 'read')
            sources.add(ev.input.url)
          break
        }
        case 'tool_result': {
          const entry = calls.get(ev.id)
          if (!entry)
            break
          entry.part.result(ev.output)
          if (entry.call.name === 'read' && ev.output.title)
            sources.setTitle(entry.call.input.url, ev.output.title)
          else if (entry.call.name === 'read_technical_doc' && ev.output.url)
            sources.cite(ev.output.url, ev.output.title || ev.output.name)
          break
        }
        case 'text':
          if (!ev.delta.trim() && current?.kind !== 'text')
            break
          closeActivity()
          streamInto(msg.body, 'text').write(ev.delta)
          break
        case 'source':
          sources.cite(ev.url, sourceTitle(ev.title))
          break
        case 'error':
          closeActivity()
          createError(msg.body, ev)
          break
      }
    },
    end (stopped) {
      started()
      closeCurrent()
      closeActivity()
      calls.forEach(entry => entry.part.abort())
      msg.end(stopped ? 'stopped' : 'done')
    }
  }
}

/* kapa.ai titles are "page|section", the section may be empty. */
const sourceTitle = title => (title || '').split('|').map(s => s.trim()).filter(Boolean).join(' - ')

/* Pages read or cited by a session, deduplicated, as on this site. */
function createSources (onChange) {
  const byUrl = new Map()
  const key = url => docUrl(url).replace(/#.*$/, '')
  const list = () => Array.from(byUrl.values())
  return {
    list,
    add (url) {
      const s = byUrl.get(key(url)) || {url: key(url), title: '', count: 0}
      s.count++
      byUrl.set(key(url), s)
      onChange(list())
    },
    setTitle (url, title) {
      const s = byUrl.get(key(url))
      if (!s)
        return
      s.title = title
      onChange(list())
    },
    /* A link on the reply, does not count as read. */
    cite (url, title) {
      const s = byUrl.get(key(url))
      if (s && (s.title || !title))
        return
      if (s)
        s.title = title
      else
        byUrl.set(key(url), {url: key(url), title, count: 0})
      onChange(list())
    }
  }
}

/**
 * Popup with the sources of a reply, anchored to its button, shared by all replies.
 */
function createSourcesPopup () {
  const popup = DOM.new('div', {className: 'chat-model-popup chat-sources-popup', role: 'dialog', ariaLabel: 'Sources'})
  const cancel = DOM.new('div', {className: 'chat-model-cancel', hidden: true})
  const list = DOM.new('div', {className: 'chat-model-list'})
  popup.append(list)
  document.body.append(cancel, popup)
  let anchor = null

  const render = items => {
    list.replaceChildren(...items.map(s => {
      const a = createLink(s.url, '')
      a.className = 'chat-sources-item'
      a.append(DOM.new('span', {className: 'chat-sources-title', textContent: s.title || s.url}))
      a.append(DOM.new('span', {className: 'chat-sources-url', textContent: s.url}))
      if (s.count > 1)
        a.firstChild.append(DOM.new('span', {className: 'chat-sources-count', textContent: `x${s.count}`}))
      return a
    }))
  }
  const place = () => {
    const rect = anchor.getBoundingClientRect()
    const below = window.innerHeight - rect.bottom
    const down = below >= rect.top || below >= 240
    popup.classList.toggle('down', down)
    popup.style.top = down ? `${rect.bottom + 8}px` : ''
    popup.style.bottom = down ? '' : `${window.innerHeight - rect.top + 8}px`
    popup.style.left = `${Math.max(8, Math.min(rect.left, window.innerWidth - popup.offsetWidth - 8))}px`
    popup.style.maxHeight = `min(${Math.max(0, (down ? below : rect.top) - 16)}px, 24rem)`
  }
  const close = () => {
    popup.classList.remove('on')
    cancel.hidden = true
    if (anchor)
      anchor.ariaExpanded = 'false'
    anchor = null
  }
  const open = (button, items) => {
    close()
    anchor = button
    render(items)
    cancel.hidden = false
    place()
    popup.classList.add('on')
    button.ariaExpanded = 'true'
    list.firstChild?.focus()
  }
  cancel.addEventListener('click', close)
  list.addEventListener('click', e => {
    if (e.target.closest('a'))
      close()
  })
  popup.addEventListener('keydown', e => {
    if (e.key === 'Escape') {
      e.preventDefault()
      e.stopPropagation()
      const button = anchor
      close()
      button?.focus()
    } else if (e.key === 'ArrowDown' || e.key === 'ArrowUp') {
      const items = [...list.children]
      const i = items.indexOf(document.activeElement)
      items[(i + (e.key === 'ArrowDown' ? 1 : -1) + items.length) % items.length]?.focus()
      e.preventDefault()
    }
  })
  window.addEventListener('resize', close)

  return {
    get open () {
      return anchor !== null
    },
    close,
    toggle: (button, items) => button === anchor ? close() : open(button, items),
    refresh (button, items) {
      if (button === anchor)
        render(items)
    }
  }
}

/**
 * Sessions, persisted on localStorage as:
 * * session: {id, title, turns: [turn]}
 * * turn: {user, events: [event], state: 'streaming' | 'done' | 'stopped'}
 * The DOM is always produced by feeding the events to createOutputMessage,
 * live or on restore.
 */
function createSessionStore (key) {
  const validEvent = e => e && typeof e.type === 'string'
  const validTurn = t => t && typeof t.user === 'string' &&
                         Array.isArray(t.events) && t.events.every(validEvent)
  const validSession = s => s && typeof s.id === 'string' && typeof s.title === 'string' &&
                            Array.isArray(s.turns) && s.turns.every(validTurn)
  const blank = () => ({id: DOM.UID(), title: '', turns: []})

  let sessions = []
  let activeId = null
  try {
    const data = JSON.parse(localStorage.getItem(key))
    if (data && data.version === STORE_VERSION && Array.isArray(data.sessions)) {
      const seen = new Set()
      sessions = data.sessions.filter(s => validSession(s) && !seen.has(s.id) && seen.add(s.id))
      activeId = data.activeId
    }
  } catch (err) {
    console.warn('llm: sessions not restored', err)
  }
  if (!sessions.length)
    sessions.push(blank())
  if (!sessions.some(s => s.id === activeId))
    activeId = sessions[sessions.length - 1].id

  return {
    get sessions () {
      return sessions
    },
    get activeId () {
      return activeId
    },
    get active () {
      return sessions.find(s => s.id === activeId)
    },
    setActive (id) {
      if (sessions.some(s => s.id === id))
        activeId = id
    },
    create () {
      const s = blank()
      sessions.push(s)
      return s
    },
    /* Always leaves one session, and a valid active one. */
    remove (id) {
      const i = sessions.findIndex(s => s.id === id)
      if (i < 0)
        return
      sessions.splice(i, 1)
      if (!sessions.length)
        sessions.push(blank())
      if (activeId === id)
        activeId = sessions[Math.min(i, sessions.length - 1)].id
    },
    save () {
      try {
        localStorage.setItem(key, JSON.stringify({version: STORE_VERSION, activeId, sessions}))
      } catch (err) {
        console.warn('llm: sessions not saved', err)
      }
    }
  }
}

/* Merge consecutive deltas. */
function recordEvent (turn, ev) {
  const last = turn.events[turn.events.length - 1]
  if (ev.delta != null && last && last.type === ev.type)
    last.delta += ev.delta
  else
    turn.events.push({...ev})
}

/**
 * One session's DOM and live stream, built by replaying the stored turns.
 * Keeps working while detached, so a reply goes on in a background tab.
 * hooks.onState(): a turn started or ended, or the queue changed.
 * hooks.stream(): the backend for the next reply.
 */
function createSessionView (session, hooks) {
  const root = DOM.new('div', {className: 'session'})
  let abort = null // set while a reply is streaming
  let queued = '' // sent once the reply is done

  const addTurn = (turn, live) => {
    const container = DOM.new('div', {className: 'turn'})
    root.append(container)
    const user = createUserMessage(container, turn.user, turn.files)
    const output = createOutputMessage(container, hooks.popup, live)
    if (live) {
      animateIn(user.el)
      animateIn(output.el)
    }
    return output
  }

  for (const turn of session.turns) {
    if (turn.state !== 'done')
      turn.state = 'stopped' // the page went away mid-stream
    const output = addTurn(turn)
    try {
      turn.events.forEach(output.handle)
    } catch (err) {
      console.error('llm: turn not fully restored', err)
    }
    output.end(turn.state === 'stopped')
  }

  return {
    el: root,
    get streaming () {
      return abort !== null
    },
    send (text) {
      const turn = {user: text, events: [], state: 'streaming'}
      const annexes = hooks.take()
      if (annexes.images.length)
        turn.files = annexes.images.map(({name}) => ({name})) // the pictures are not stored
      session.turns.push(turn)
      if (!session.title)
        session.title = text.replace(/\s+/g, ' ').slice(0, TITLE_MAX)
      const output = addTurn(turn, true)
      const onEvent = ev => {
        recordEvent(turn, ev)
        output.handle(ev)
      }
      let ended = false
      const onEnd = stopped => {
        ended = true
        turn.state = stopped ? 'stopped' : 'done'
        output.end(stopped)
        abort = null
        hooks.onState()
        if (!stopped && queued)
          this.send(this.unqueue())
      }
      const stop = hooks.stream()(session.turns, onEvent, onEnd, annexes)
      if (!ended) {
        abort = stop
        hooks.onState()
      }
    },
    get queued () {
      return queued
    },
    queue (text) {
      queued = queued ? `${queued}\n${text}` : text
      hooks.onState()
    },
    unqueue () {
      const text = queued
      queued = ''
      hooks.onState()
      return text
    },
    stop () {
      if (abort)
        abort()
    }
  }
}

/**
 * Visible area to CSS variables.
 * With an on-screen keyboard, the layout viewport may not resize, and fixed
 * boxes would slide out of view or under the keyboard.
 */
function trackVisualViewport (root) {
  const vv = window.visualViewport
  if (!vv)
    return
  const update = () => {
    if (vv.scale > 1.01)
      return // pinch-zoomed
    const layoutHeight = document.documentElement.clientHeight
    root.style.setProperty('--vv-top', vv.offsetTop + 'px')
    root.style.setProperty('--vv-bottom', Math.max(0, layoutHeight - vv.offsetTop - vv.height) + 'px')
    root.style.setProperty('--vv-height', vv.height + 'px')
  }
  vv.addEventListener('resize', update)
  vv.addEventListener('scroll', update)
  update()
}

/**
 * Textarea as tall as its content, capped by the CSS max-height.
 * Returns resize(), to call after changing the value from code.
 */
function createAutosize (textarea) {
  let width = -1
  const resize = () => {
    const max = parseFloat(getComputedStyle(textarea).maxHeight)
    const border = textarea.offsetHeight - textarea.clientHeight
    textarea.style.height = 'auto'
    const wanted = textarea.scrollHeight + border
    textarea.style.height = wanted + 'px'
    textarea.style.overflowY = wanted > max ? 'auto' : 'hidden'
  }
  textarea.addEventListener('input', resize)
  // a new width re-wraps the text, ignore our own height changes
  new ResizeObserver(() => {
    if (textarea.clientWidth === width)
      return
    width = textarea.clientWidth
    resize()
  }).observe(textarea)
  return resize
}

/* Element height as a CSS variable. */
function trackHeight (element, root, name) {
  new ResizeObserver(() => {
    root.style.setProperty(name, element.getBoundingClientRect().height + 'px')
  }).observe(element)
}

export class LLM {
  constructor (app) {
    this.parent = app
    app.llm = this
    state = app.state
    this.open = false
    this.expanded = false
    this.effort = app.domain.get_settings().llm?.effort !== false
    this.views = new Map() // session id: view
    this.back_close = () => this.set_open(false)
    this.construct()
    // the links are rebuilt for this site once the metadata is in
    if (!app.state.metadata)
      app.fetch.then(() => this.rebuild())
  }
  /* Views built again from the sessions, except the ones streaming. */
  rebuild () {
    for (const [id, view] of this.views) {
      if (!view.streaming)
        this.views.delete(id)
    }
    this.activate(this.store.activeId)
  }
  has_consent () {
    return this.models.selected()?.id !== 'kapa' || hasKapaConsent()
  }
  stream () {
    const model = this.models.selected()
    const backend = model.id === 'kapa' ? kapaStream : model.id === 'mock' ? mockStream : responsesStream
    return (turns, onEvent, onEnd, {page, images}) => {
      const thread = turns.slice(0, -1).flatMap(t => t.events).findLast(e => e.type === 'thread')
      const history = thread?.model === model.id ? turns : turns.map(t => ({
        ...t, events: t.events.filter(e => e.type !== 'thread'),
      }))
      return backend(history, ev => {
        onEvent(ev.type === 'thread' ? {...ev, model: model.id} : ev)
      }, onEnd, {
        thinking: this.effort, endpoint: model.endpoint, apiKey: this.models.apiKey(model.endpoint), model: model.name,
        page: page ? currentPage() : null, images,
        tools: [searchTool(this.parent.search), readTool(), ...githubTools(), ...technicalDocsTools()],
      })
    }
  }
  set_effort (effort) {
    this.effort = effort
    this.parent.domain.update_settings(s => { (s.llm ??= {}).effort = effort })
    for (const level of this.$.effort.querySelectorAll('button'))
      level.ariaPressed = String(level.dataset.effort === String(effort))
  }
  is_active (session) {
    return session.id === this.store.activeId
  }
  view_of (session) {
    let view = this.views.get(session.id)
    if (!view) {
      view = createSessionView(session, {
        popup: this.sources_popup,
        onState: () => {
          this.store.save()
          this.refresh()
        },
        stream: () => this.stream(),
        take: () => this.attachments.take(),
      })
      this.views.set(session.id, view)
    }
    return view
  }
  new_tab (session) {
    const view = this.views.get(session.id)
    const title = session.title || 'New chat'
    const active = this.is_active(session)
    const tab = DOM.new('div', {
      className: 'tab',
      session: session.id,
      active,
      state: view?.streaming ? 'streaming' : 'idle',
    })
    tab.append(
      DOM.new('button', {
        className: 'tab-select',
        type: 'button',
        role: 'tab',
        ariaSelected: String(active),
        action: 'select',
        title,
        textContent: title,
      }),
      createButton('tab-close', 'Close session', {action: 'close'})
    )
    return tab
  }
  /* Tabs, send button and empty state, from the current state. */
  refresh () {
    const store = this.store
    const empty = store.active.turns.length === 0
    this.$.new_session.dataset.active = empty
    this.$.new_session.ariaPressed = String(empty)
    this.refresh_tabs()
    this.refresh_send()
    const queued = this.view_of(store.active).queued
    if (queued)
      this.$.queued_text.textContent = queued
    this.show_queued(queued !== '')
    this.show_placeholder(empty)
  }
  /* The sidebar lists the newest on top. */
  refresh_tabs () {
    const started = this.store.sessions.filter(s => s.turns.length)
    if (this.$.chat.dataset.sidebar === 'true')
      started.reverse()
    this.$.new_session.hidden = this.$.sidebar.hidden = !started.length
    this.$.tabs.replaceChildren(...started.map(session => this.new_tab(session)))
  }
  /* Expanded on a wide screen, the tabs and new session button move to the sidebar. */
  place_tabs (delay = 0) {
    const $ = this.$
    clearTimeout(this.place_timer)
    const sidebar = this.expanded && window.matchMedia(SCREEN_1).matches
    if (delay && String(sidebar) !== $.chat.dataset.sidebar) {
      this.place_timer = setTimeout(() => this.place_tabs(), delay)
      return
    }
    $.chat.dataset.sidebar = sidebar
    if (sidebar) {
      $.sidebar_header.append($.new_session)
      $.sidebar.append($.tabs)
    } else {
      $.header_actions.before($.tabs, $.new_session)
    }
    this.refresh_tabs()
  }
  refresh_send () {
    const stop = this.view_of(this.store.active).streaming && !this.$.input.value.trim()
    this.$.send.dataset.streaming = stop
    setLabel(this.$.send, stop ? 'Stop' : 'Send')
  }
  scroll_tab () {
    this.$.tabs.querySelector('[data-active="true"]')
      ?.scrollIntoView({block: 'nearest', inline: 'center'})
  }
  activate (id) {
    this.store.setActive(id)
    this.store.save()
    const view = this.view_of(this.store.active)
    this.$.thread.replaceChildren(view.el)
    this.sources_popup.close()
    this.refresh()
    this.scroll_tab()
    this.stick.stick(true)
  }
  set_open (open) {
    if (open === this.open)
      return
    this.open = open
    if (this.expanded)
      this.animate_resize()
    this.show_chat(open)
    this.sync_cancel()
    this.sync_back()
    if (open) {
      this.stick.stick(true) // a hidden scroller loses its position
      this.scroll_tab()
    } else {
      this.sources_popup.close()
      this.$.input.blur() // so the next focus opens it again
      this.$.input.value = ''
      this.autosize()
    }
  }
  /* From $screen-1 up, the full screen instead of the localtoc column. */
  set_expanded (expanded, save = false) {
    this.expanded = expanded
    if (save)
      this.parent.domain.update_settings(s => { (s.llm ??= {}).panel = {...s.llm.panel, expanded} })
    this.animate_resize()
    this.$.chat.dataset.expanded = expanded
    this.sync_cancel()
    this.sync_back()
    this.$.expand.ariaPressed = String(expanded)
    setLabel(this.$.expand, expanded ? 'Collapse' : 'Expand')
    this.place_tabs(this.open ? SIDEBAR_DELAY : 0)
  }
  animate_resize () {
    clearTimeout(this.resizing)
    this.$.chat.dataset.resizing = ''
    this.resizing = setTimeout(() => delete this.$.chat.dataset.resizing, 20)
  }
  /* The full screen background, only when open and expanded. */
  sync_cancel () {
    this.$.cancel.classList.toggle('on', this.open && this.expanded)
  }
  sync_back () {
    const covers = this.open && (this.expanded || !window.matchMedia(SCREEN_1).matches)
    if (covers)
      this.parent.back?.opened(this.back_close)
    else
      this.parent.back?.closed(this.back_close)
  }
  /* Reuse an empty session instead of piling them up. */
  new_session () {
    const empty = this.store.sessions.find(s => !s.turns.length)
    this.shuffle_suggestions()
    this.activate((empty || this.store.create()).id)
    this.$.input.focus()
  }
  close_session (id) {
    this.views.get(id)?.stop()
    this.views.delete(id)
    this.store.remove(id)
    this.activate(this.store.activeId)
  }
  /* One reply at a time, what was typed stays on the composer. */
  send_message (text = this.$.input.value.trim()) {
    this.set_open(true)
    const view = this.view_of(this.store.active)
    if (!text)
      return
    if (!this.models.selected()) {
      this.models.open(true)
      return
    }
    if (!this.has_consent()) {
      requestKapaConsent(() => this.send_message(text))
      return
    }
    this.$.input.value = ''
    this.autosize()
    if (view.streaming)
      return view.queue(text)
    view.send(text)
    this.stick.stick()
    this.scroll_tab()
  }
  restore_queued () {
    const queued = this.view_of(this.store.active).unqueue()
    const typed = this.$.input.value.trim()
    this.$.input.value = typed ? `${queued}\n${typed}` : queued
    this.autosize()
    this.refresh_send()
    this.$.input.focus()
  }
  escape () {
    if (this.sources_popup.open)
      this.sources_popup.close()
    else
      this.set_open(false)
  }
  retreat_panel () {
    this.models.close()
    /* Below $screen-1 the chat covers the page, so a page change closes it. */
    if (!window.matchMedia(SCREEN_1).matches)
      this.set_open(false)
    else if (this.expanded)
      this.set_expanded(false)
  }
  deinit () {
    this.retreat_panel()
  }
  new_chat () {
    const $ = this.$
    $.chat = DOM.new('section', {className: 'chat', hidden: true})
    $.tabs = DOM.new('div', {className: 'chat-tabs', role: 'tablist', ariaLabel: 'Sessions'})
    $.new_session = createButton('chat-new', 'New session')
    $.expand = createButton('chat-expand', 'Expand', {ariaPressed: 'false'})
    $.close = createButton('chat-close', 'Close chat')
    $.placeholder = this.new_placeholder()
    $.thread = DOM.new('div', {className: 'chat-thread'})
    $.log = DOM.new('div', {className: 'chat-log', role: 'log', tabIndex: 0})
    $.log.append($.thread)

    const header = DOM.new('header', {className: 'chat-header'})
    $.header_actions = DOM.new('div', {className: 'chat-header-actions'})
    $.header_actions.append($.expand, $.close)
    header.append($.tabs, $.new_session, $.header_actions)
    $.sidebar = DOM.new('nav', {className: 'chat-sidebar', ariaLabel: 'Recents'})
    $.sidebar_header = DOM.new('div', {className: 'chat-sidebar-header'})
    $.sidebar_header.append(DOM.new('span', {className: 'chat-sidebar-title', textContent: 'Recents'}))
    $.sidebar.append($.sidebar_header)
    $.panel = DOM.new('div', {className: 'chat-panel'})
    $.queued = DOM.new('button', {className: 'chat-queued', type: 'button', hidden: true, title: 'Edit queued message'})
    $.queued_text = DOM.new('span', {className: 'chat-queued-text'})
    const bubble = DOM.new('span', {className: 'chat-queued-bubble'})
    bubble.append($.queued_text)
    $.queued.append(DOM.new('span', {className: 'chat-queued-label', textContent: 'Queued'}), bubble)
    $.panel.append($.log, $.queued)
    $.chat.append(header, $.sidebar, $.panel, $.placeholder)
  }
  new_placeholder () {
    const placeholder = DOM.new('div', {className: 'chat-placeholder', hidden: true})
    const greeting = DOM.new('div', {className: 'chat-greeting'})
    greeting.append(DOM.new('p', {className: 'chat-greeting-title', textContent: "Here to help, let's begin?"}))
    this.$.suggestions = DOM.new('div', {className: 'chat-suggestions'})
    this.$.suggestions.addEventListener('click', e => {
      const card = e.target.closest('.chat-suggestion')
      if (card)
        this.send_message(card.textContent)
    })
    this.shuffle_suggestions()
    placeholder.append(greeting, this.$.suggestions)
    return placeholder
  }
  shuffle_suggestions () {
    const picks = [SUGGESTION_FIRST, ...sample(SUGGESTIONS, SUGGESTIONS_SHOWN)]
    this.$.suggestions.replaceChildren(...picks.map(text =>
      DOM.new('button', {className: 'chat-suggestion', type: 'button', textContent: text})))
  }
  new_composer () {
    const $ = this.$
    $.composer = DOM.new('form', {className: 'chat-composer'})
    $.input = DOM.new('textarea', {
      className: 'chat-input',
      rows: 1,
      placeholder: 'Ask the docs',
      ariaLabel: 'Ask the docs',
    })
    $.effort = DOM.new('div', {className: 'chat-effort', role: 'group', ariaLabel: 'Thinking effort', title: 'Think deeper, slower'})
    const levels = DOM.new('div', {className: 'chat-effort-levels'})
    levels.append(...[['Low', false], ['High', true]].map(([textContent, effort]) =>
      DOM.new('button', {type: 'button', textContent, effort, ariaPressed: String(effort === this.effort)})))
    $.effort.append(DOM.new('span', {textContent: 'Thinking effort'}), levels)
    $.send = createButton('chat-send', 'Send', {type: 'submit'})
    $.attach = createButton('chat-attach', 'Attach pictures')
    $.file = DOM.new('input', {type: 'file', accept: 'image/*', multiple: true, hidden: true})
    $.field = DOM.new('div', {className: 'chat-field'})
    $.field.append($.input)
    const actions = DOM.new('div', {className: 'chat-actions'})
    this.models = createModelSelector(this.parent.domain)
    this.models.popup.append($.effort)
    actions.append($.attach, this.models.button, $.send)
    const attachments = DOM.new('div', {className: 'chat-attachments', role: 'group', ariaLabel: 'Attachments'})
    $.composer.append(attachments, $.field, actions, $.file)
    this.attachments = createAttachments(attachments)
  }
  construct () {
    const $ = this.$ = {}
    this.new_chat()
    this.new_composer()
    $.cancel = DOM.new('div', {id: 'cancel-area-llm-fullscreen'})
    document.body.append($.cancel, $.chat, $.composer)

    const root = document.documentElement
    this.stick = createBottomStick($.log, $.thread, stuck => { $.panel.dataset.fade = !stuck })
    trackVisualViewport(root)
    trackHeight($.composer, root, '--chat-composer-height')
    this.autosize = createAutosize($.input)
    this.show_chat = createPresence($.chat)
    this.show_placeholder = createPresence($.placeholder)
    this.show_queued = createPresence($.queued)
    this.sources_popup = createSourcesPopup()
    this.store = createSessionStore(STORE_KEY)

    $.tabs.addEventListener('click', e => {
      const button = e.target.closest('[data-action]')
      if (!button)
        return
      const id = button.closest('.tab').dataset.session
      if (button.dataset.action === 'close')
        this.close_session(id)
      else if (id !== this.store.activeId) // re-showing would drop its scroll position
        this.activate(id)
    })
    $.new_session.addEventListener('click', () => this.new_session())
    $.queued.addEventListener('click', () => this.restore_queued())
    // opening the thinking is reading it, do not scroll it away
    $.thread.addEventListener('click', e => {
      if (e.target.closest('.activity-status'))
        this.stick.unlink()
    })
    $.composer.addEventListener('submit', e => {
      e.preventDefault()
      const view = this.view_of(this.store.active)
      if (view.streaming && !$.input.value.trim()) {
        view.stop()
        if (view.queued)
          this.restore_queued()
      } else
        this.send_message()
    })
    $.input.addEventListener('input', () => this.refresh_send())
    $.attach.addEventListener('click', () => $.file.click())
    $.file.addEventListener('change', () => {
      this.attachments.add($.file.files)
      $.file.value = ''
    })
    $.input.addEventListener('paste', e => {
      const files = [...e.clipboardData.files].filter(f => f.type.startsWith('image/'))
      if (files.length) {
        e.preventDefault()
        this.attachments.add(files)
      }
    })
    $.input.addEventListener('keydown', e => {
      if (e.key === 'Enter' && !e.shiftKey && !e.isComposing) {
        e.preventDefault()
        this.send_message()
      }
    })
    $.input.addEventListener('focus', () => {
      if (this.has_consent()) {
        this.set_open(true)
      } else {
        $.input.blur() // so the next focus asks again
        requestKapaConsent(() => $.input.focus())
      }
    })
    // the whole field, icon and padding included, opens the chat
    $.field.addEventListener('click', e => {
      if (e.target !== $.input)
        $.input.focus()
    })
    $.expand.addEventListener('click', () => this.set_expanded(!this.expanded, true))
    $.effort.addEventListener('click', e => {
      const level = e.target.closest('button')
      if (level)
        this.set_effort(level.dataset.effort === 'true')
    })
    $.close.addEventListener('click', () => this.set_open(false))
    $.cancel.addEventListener('click', () => this.set_open(false))
    const own_key = e => {
      if (e.key !== 'Escape')
        e.stopPropagation()
    }
    for (const node of [$.chat, $.composer, this.models.popup]) {
      node.addEventListener('keydown', own_key)
      node.addEventListener('keyup', own_key)
    }
    document.addEventListener('keydown', e => {
      if (e.key === 'Escape' && this.open)
        this.escape()
    })
    document.addEventListener('keydown', e => {
      if (e.code !== 'KeyI' || !e.ctrlKey || e.altKey || e.shiftKey || e.metaKey)
        return
      e.preventDefault()
      e.stopPropagation()
      if (this.open)
        this.set_open(false)
      else
        $.input.focus()
    }, {capture: true})
    this.set_expanded(this.parent.domain.get_settings().llm?.panel?.expanded === true)
    window.matchMedia(SCREEN_1).addEventListener('change', () => this.place_tabs())
    window.addEventListener('app:hot_reload:state_change', () => this.retreat_panel())
    window.addEventListener('app:hot_reload:page_loaded', () => this.attachments.restorePage())
    window.addEventListener('app:search:opened', () => this.set_open(false))
    window.addEventListener('pagehide', () => this.store.save())

    if (performance.getEntriesByType('navigation')[0]?.type === 'navigate') {
      const empty = this.store.sessions.find(s => !s.turns.length)
      this.activate((empty || this.store.create()).id)
    } else {
      this.activate(this.store.activeId)
    }
  }
}
