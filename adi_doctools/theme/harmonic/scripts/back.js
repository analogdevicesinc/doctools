"use strict";

/**
 * Handle open panes before handing over to hot reload.
 */
export class Back {
  constructor (app) {
    app.back = this
    this.entry = null
    this.ignore = false
    this.id = 0
    const next = window.onpopstate
    window.onpopstate = ev => this.popstate(ev) || next?.(ev)
    addEventListener('app:hot_reload:state_change', () => { this.entry = null })
  }
  opened (close) {
    if (this.entry) {
      this.entry.close = close
      return
    }
    this.entry = {id: ++this.id, close, url: location.href}
    history.pushState({...history.state, back: this.entry.id}, '')
  }
  closed (close) {
    const entry = this.entry
    if (entry?.close !== close)
      return
    entry.close = null
    // Search closes the chat as it opens, taking the entry over.
    queueMicrotask(() => {
      if (this.entry !== entry || entry.close)
        return
      this.entry = null
      if (history.state?.back === entry.id) {
        this.ignore = true
        history.back()
      }
    })
  }
  popstate (ev) {
    if (this.ignore) {
      this.ignore = false
      return true
    }
    const entry = this.entry
    if (!entry || ev.state?.back === entry.id)
      return false
    this.entry = null
    entry.close?.()
    return location.href === entry.url
  }
}
