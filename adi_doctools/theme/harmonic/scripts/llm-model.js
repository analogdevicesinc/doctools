"use strict"

import {DOM} from './dom.js'

const isIP = host => /^(?:\d{1,3}\.){3}\d{1,3}$/.test(host) || host.includes(':')

const endpointLabel = endpoint => {
  const url = new URL(endpoint)
  return url.host + url.pathname.replace(/\/$/, '')
}

const baseUrl = value => {
  const url = new URL(/^[a-z][a-z0-9+.-]*:/i.test(value) ? value : `https://${value}`)
  if (!['http:', 'https:'].includes(url.protocol) || url.username || url.password || url.search || url.hash)
    throw new Error('unsupported URL')
  url.pathname = url.pathname.replace(/\/(v1(\/responses)?\/?)?$/, '')
  return url.href.replace(/\/$/, '')
}

export function createModelSelector (domain) {
  const builtins = [
    ...['developer.analog.com', 'analogdevicesinc.github.io'].includes(location.hostname) ? [{id: 'kapa', name: 'Kapa'}] : [],
    ...isIP(location.hostname) ? [{id: 'mock', name: 'Mock'}] : [],
  ]
  const settings = () => domain.get_settings().llm || {}
  const models = () => [...builtins, ...(settings().models || [])]
  const selected = () => models().find(m => m.id === (settings().model ?? builtins[0]?.id))
  const apiKey = endpoint => settings().keys?.[endpoint]
  const button = DOM.new('button', {className: 'chat-model', type: 'button', title: 'Model', textContent: 'Model', ariaExpanded: 'false', ariaHasPopup: 'dialog'})
  const popup = DOM.new('div', {className: 'chat-model-popup', role: 'dialog', ariaLabel: 'Model'})
  const cancel = DOM.new('div', {className: 'chat-model-cancel', hidden: true})
  const list = DOM.new('div', {className: 'chat-model-list'})
  const add = DOM.new('button', {className: 'chat-model-add', type: 'button', title: 'Add model gateway', textContent: 'Gateway'})
  const editor = DOM.new('form', {className: 'chat-model-editor', inert: true})
  const input = DOM.new('input', {type: 'text', inputMode: 'url', placeholder: 'Responses API URL', ariaLabel: 'Model server URL', autocomplete: 'url', spellcheck: false})
  const keyInput = DOM.new('input', {type: 'password', placeholder: 'API key', ariaLabel: 'Model server API key', autocomplete: 'off', spellcheck: false})
  const set = DOM.new('button', {className: 'chat-model-set', type: 'submit', title: 'Set'})
  editor.append(input, keyInput, set)
  popup.append(add, list, editor)
  document.body.append(cancel, popup)
  let editing = null

  const close = () => {
    popup.classList.remove('on')
    cancel.hidden = true
    button.ariaExpanded = 'false'
  }
  const closeEditor = () => {
    editor.inert = true
    editing = null
  }
  const edit = endpoint => {
    editing = endpoint
    input.value = endpoint || ''
    keyInput.value = apiKey(endpoint) || ''
    input.ariaInvalid = 'false'
    editor.inert = false
    input.focus()
    input.select()
  }
  const select = model => {
    domain.update_settings(s => { (s.llm ||= {}).model = model.id })
    render()
    close()
    button.focus()
  }
  const remove = endpoint => {
    domain.update_settings(s => {
      const llm = s.llm ||= {}
      llm.models = (llm.models || []).filter(m => m.endpoint !== endpoint)
      delete llm.keys?.[endpoint]
      if (llm.model?.startsWith(`${endpoint}#`))
        delete llm.model
    })
    render()
    ;(list.querySelector('.chat-model-option') || add).focus()
  }
  const action = (className, text, onClick) => {
    const el = DOM.new('button', {className: `chat-model-action ${className}`, type: 'button', title: text})
    el.addEventListener('click', onClick)
    return el
  }
  const option = (model, active) => {
    const el = DOM.new('button', {
      className: 'chat-model-option',
      type: 'button',
      ariaPressed: String(active),
      textContent: model.name,
    })
    el.addEventListener('click', () => select(model))
    return el
  }
  const group = (endpoint, entries, active) => {
    const name = endpoint ? endpointLabel(endpoint) : 'Built-in'
    const el = DOM.new('div', {className: 'chat-model-group', role: 'group', ariaLabel: name})
    const header = DOM.new('div', {className: 'chat-model-provider'})
    header.append(DOM.new('span', {className: 'chat-model-provider-name', textContent: name}))
    if (endpoint)
      header.append(
        action('chat-model-edit', `Edit ${name}`, () => edit(endpoint)),
        action('chat-model-remove', `Remove ${name}`, () => remove(endpoint)),
      )
    el.append(header, ...entries.map(model => option(model, model.id === active?.id)))
    return el
  }
  const render = () => {
    const active = selected()
    button.title = active?.name || 'Model'
    button.dataset.empty = !active
    const groups = new Map()
    for (const model of models())
      groups.set(model.endpoint || '', [...groups.get(model.endpoint || '') || [], model])
    list.hidden = !groups.size
    list.replaceChildren(...[...groups].map(([endpoint, entries]) => group(endpoint, entries, active)))
  }
  const place = () => {
    const rect = button.getBoundingClientRect()
    popup.style.bottom = `${window.innerHeight - rect.top + 8}px`
    popup.style.left = `${Math.max(8, Math.min(rect.left, window.innerWidth - popup.offsetWidth - 8))}px`
    popup.style.maxHeight = `min(${Math.max(0, rect.top - 16)}px, 24rem)`
  }
  const open = (configure = false) => {
    render()
    closeEditor()
    cancel.hidden = false
    place()
    popup.classList.add('on')
    button.ariaExpanded = 'true'
    if (configure || !models().length)
      edit(null)
    else
      (list.querySelector('[aria-pressed="true"]') || list.querySelector('.chat-model-option') || add).focus()
  }
  editor.addEventListener('submit', async e => {
    e.preventDefault()
    set.disabled = input.disabled = keyInput.disabled = true
    set.ariaBusy = 'true'
    set.title = 'Checking'
    input.ariaInvalid = 'false'
    try {
      const url = input.value = baseUrl(input.value.trim())
      const key = keyInput.value.trim()
      const response = await fetch(`${url}/v1/models`, {
        headers: key ? {Authorization: `Bearer ${key}`} : {},
        signal: AbortSignal.timeout(10000),
      })
      const data = response.ok ? await response.json() : {}
      const names = [...new Set((Array.isArray(data.data) ? data.data : [])
        .map(m => m.id).filter(id => typeof id === 'string' && id.trim()))]
      if (!names.length)
        throw new Error('no models')
      domain.update_settings(s => {
        const llm = s.llm ||= {}
        const entries = names.map(name => ({id: `${url}#${name}`, name, endpoint: url}))
        llm.models = [...(llm.models || []).filter(m => m.endpoint !== url && m.endpoint !== editing), ...entries]
        const keys = llm.keys ||= {}
        delete keys[editing]
        if (key)
          keys[url] = key
        else
          delete keys[url]
        llm.model = entries[0].id
      })
      closeEditor()
      render()
      list.querySelector('[aria-pressed="true"]')?.focus()
    } catch (err) {
      console.warn('llm: model gateway', err)
      input.ariaInvalid = 'true'
    }
    set.disabled = input.disabled = keyInput.disabled = false
    set.ariaBusy = 'false'
    set.title = 'Set'
    if (!editor.inert)
      input.focus()
  })
  input.addEventListener('input', () => { input.ariaInvalid = 'false' })
  add.addEventListener('click', () => edit(null))
  button.addEventListener('click', () => popup.classList.contains('on') ? close() : open())
  cancel.addEventListener('click', close)
  popup.addEventListener('keydown', e => {
    if (e.key === 'Escape') {
      e.preventDefault()
      e.stopPropagation()
      if (!editor.inert && models().length) {
        closeEditor()
        ;(list.querySelector('[aria-pressed="true"]') || add).focus()
      } else {
        close()
        button.focus()
      }
    } else if ((e.key === 'ArrowDown' || e.key === 'ArrowUp') && e.target !== input && e.target !== keyInput) {
      const items = [...popup.querySelectorAll('.chat-model-option, .chat-model-action, .chat-model-add, .chat-effort button')]
        .filter(el => el.offsetParent)
      const i = items.indexOf(document.activeElement)
      items[(i + (e.key === 'ArrowDown' ? 1 : -1) + items.length) % items.length]?.focus()
      e.preventDefault()
    }
  })
  const follow = () => requestAnimationFrame(() => {
    if (popup.classList.contains('on'))
      place()
  })
  window.addEventListener('resize', follow)
  window.visualViewport?.addEventListener('resize', follow)
  render()
  return {button, popup, selected, apiKey, open, close}
}
