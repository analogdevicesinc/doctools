"use strict";

import {DOM} from './dom.js'

/**
 * Register Progressive Web App. The PWA files are hosted in the landing page.
 */
export class Service {
  constructor (app) {
    this.parent = app
    if (!this.hosted())
      return
    app.service = this

    if (!document.head.querySelector('link[rel="manifest"]'))
      document.head.append(DOM.new('link', {
        rel: 'manifest',
        href: '/manifest.webmanifest'
      }))

    if ('serviceWorker' in navigator)
      navigator.serviceWorker.register('/service-worker.js', { scope: '/' })
        .catch(error => console.warn('service worker registration failed:', error))

    if (document.readyState === 'loading')
      document.addEventListener('DOMContentLoaded', () => this.theme_color(), { once: true })
    else
      this.theme_color()
  }
  theme_color () {
    const update = () => {
      let meta = document.head.querySelector('meta[name="theme-color"]')
      if (!meta) {
        meta = DOM.new('meta', {name: 'theme-color'})
        document.head.append(meta)
      }
      const header = document.querySelector('body > header') ?? document.body
      const [r, g, b] = getComputedStyle(header).backgroundColor.match(/[\d.]+/g) ?? []
      if (b !== undefined)
        meta.content = `rgb(${r}, ${g}, ${b})`
    }
    update()
    new MutationObserver(update).observe(document.body, {
      attributes: true,
      attributeFilter: ['class']
    })
    matchMedia('(prefers-color-scheme: dark)').addEventListener('change', update)
    addEventListener('app:hot_reload:page_loaded', update)
  }
  hosted () {
    let state = this.parent.state
    if (state.offline || state.standalone)
      return false
    if (state.landing_page)
      return new URL(state.content_root, location.href).pathname === '/'
    return state.subhost === `/${state.repository}`
  }
}
