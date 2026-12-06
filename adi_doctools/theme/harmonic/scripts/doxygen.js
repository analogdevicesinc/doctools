"use strict";
import { State } from './state.js'
import { Fetch } from './doxygen/fetch.js'
import { Adapter } from './doxygen/adapter.js'
import { Links } from './links.js'

class DoxygenLinks extends Links {
  renew_index (ev) {
    const tabIndex = ev.target.checked ? 0 : -1
    this.$.repotocTreeOverlay?.querySelectorAll('a').forEach(link => {
      link.tabIndex = tabIndex
    })
  }
}

export default function Doxygen (){
  window.app = {}

  new State(app)
  if (app.state.offline)
    app.state.subhost = ''
  new Fetch(app)
  new Adapter(app)
  let on_visible = () => {
    new DoxygenLinks(app)
  }

  if (document.visibilityState === 'visible')
    on_visible()
  else
    window.addEventListener('focus', on_visible, { once: true })
}

Doxygen()
