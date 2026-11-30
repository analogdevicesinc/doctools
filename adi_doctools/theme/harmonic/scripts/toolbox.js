"use strict";

export {Toolbox, Channel}

/**
 * Provides useful generic functions.
 */
class Toolbox {
  /**
   * Get random char.
   */
  static randomChar () {
    const alphabet = "abcdefghijklmnopqrstuvwxyz"
    return alphabet[Math.floor(Math.random() * alphabet.length)]
  }
 /**
  * Generate a unique identifier.
  */
  static UID () {
    return this.randomChar() + (+new Date).toString(36) + Math.random().toString(36).substring(3)
  }
 /**
  * Generate a small non-timed identifier.
  */
  static SID () {
    return this.randomChar() + (Math.random()).toString(36).substring(3,8)
  }
  /**
   * Return param from url search parami, if unset, return the default.
   * @param {string} _param - Parameter to search in the array.
   * @return Requested parameter.
   */
  static fromUrl (_param) {
    let param = new URLSearchParams(document.location.search)
    return param.get(_param) == null ?
      this.urlDefaults(_param) : this.urlValidParams(_param, param.get(_param))
  }
  /**
   * Default url parameters values if not set
   * @param {string} _param - Parameter to return the default.
   * @return Default parameter.
   */
  static urlDefaults (_param) {
    switch (_param) {
      case 'theme':
        return 'light'
    }
  }
  /**
   * Valid parameters, if a invalid is passed, will return the default.
   */
  static urlValidParams (_param, value) {
    switch (_param) {
      case 'theme':
        return ['dark', 'light'].includes(value) ? value : this.urlDefaults(_param)
    }
  }
  static cleanPathname (_pathname) {
    return _pathname.replace(/([^:]\/)\/+/g, "$1").replace(/[^:]\.\//g, "$1")
  }
  /**
   * Get the depth of a path name.
   */
  static getDepth (_pathname) {
    return (_pathname.match(/\//g)||[]).length
  }
  static doc_path (docname, builder) {
    if (builder === 'html')
      return `${docname}.html`
    if (docname === 'index')
      return ''
    if (docname.endsWith('/index'))
      return docname.slice(0, -5)
    return `${docname}/`
  }
  /*
   * Check if link exists, if not, redirect to second option.
   */
  static async try_redirect (url, fallback_url, new_tab) {
    let url_
    try {
      const response = await fetch(url, {
        method: 'HEAD'
      })

      if (response.status === 404)
        url_ = fallback_url
      else
        url_ = url
    } catch (e) {
      url_ = fallback_url
    }
    if (!url_)
      return true
    if (new_tab)
      window.open(url_, '_blank').focus()
    else
      location.href = url_
    return false
  }
  /*
   * Redirect to the first candidate with 200, if all fail go to fallback_url.
   * If the raw content is only a include directive, resolve its path and
   * redirect to it instead.
   */
  static async try_include (candidates, fallback_url, new_tab) {
    let open = (url) => {
      if (new_tab)
        window.open(url, '_blank').focus()
      else
        location.href = url
    }

    for (const [url_raw, url] of candidates) {
      let text
      try {
        const response = await fetch(new Request(url_raw))
        if (!response.ok)
          continue
        text = (await response.text()).replace(/\n+$/, "")
      } catch (error) {
        continue
      }

      if (text.startsWith(".. include:: ") && text.split(/\n/).length == 1)
        open(new URL(text.substring(13), url).href)
      else
        open(url)
      return
    }

    open(fallback_url)
  }
  /*
   * Try to fetch every item in array.
   */
  static async fetch_each (urls) {
    if (!Array.isArray(urls))
      urls = [urls]

    for (let url of urls) {
      try {
        const request = new Request(url)
        const response = await fetch(request)

        if (response.ok === true)
          return {'obj': await response.json(), 'url': url}
        else if (response.status !== 404)
          return {'error': response, 'url': url}
      } catch (error) {
        return {'error': error, 'url': url}
      }
    }
    return {'error': `No url returned a valid JSON, urls: ${urls}`}
  }
  /*
   * Return alphanumeric sequence. Can be us used for shortcuts.
   */
  static get_alphanumeric () {
    const numbers = [...Array(9).keys(), -1].map(n => (n + 1).toString())
    const alphabet = [...Array(26).keys()].map(n => String.fromCharCode(97 + n))
    return numbers.concat(alphabet)
  }
  /*
   * Lazy method to await condition,
   * useful for:
   *   await waitUntil(() => this.parent.state.metadata !== undefined)
   * When testing parts of extra.js temporally under app.js
   */
  static waitUntil = (condition, checkInterval=100) => {
    return new Promise(resolve => {
      let interval = setInterval(() => {
        if (!condition()) return;
        clearInterval(interval);
        resolve();
      }, checkInterval)
    })
  }
  static reducedMotion = (force = false) => {
    return force || window.matchMedia(`(prefers-reduced-motion: reduce)`).matches == true
  }
  /**
   * Computes the longest common subsequence for two string arrays.
   * Returns a object with added, modified and deleted.
   */
  static LCS = (a, b) => {
    const m = a.length, n = b.length;
    /* LCS table */
    const dp = Array.from({ length: m + 1 }, () => Array(n + 1).fill(0));

    for (let i = m - 1; i >= 0; i--)
      for (let j = n - 1; j >= 0; j--)
        dp[i][j] = a[i] === b[j]
          ? dp[i + 1][j + 1] + 1
          : Math.max(dp[i + 1][j], dp[i][j + 1]);

    let i = 0, j = 0, added = [], deleted = [];
    while (i < m && j < n) {
      if (a[i] === b[j]) { i++; j++; }
      else if (dp[i + 1][j] >= dp[i][j + 1]) { deleted.push(j); i++; }
      else { added.push(j); j++; }
    }
    while (i++ < m) deleted.push(j);
    while (j++ < n) added.push(j - 1);

    // merge same-position add+delete → modified
    const A = new Set(added), D = new Set(deleted), modified = [];
    for (const k of A) if (D.has(k)) {
      modified.push(k);
      A.delete(k);
      D.delete(k);
    }

    return { added: [...A], deleted: [...D], modified };
  }
}

class Channel {
  constructor (name) {
    this.bc = typeof BroadcastChannel === 'function' ?
      new BroadcastChannel(name) : undefined
  }
  post (data) {
    this.bc?.postMessage(data)
  }
  on (callback) {
    this.bc?.addEventListener('message', ev => callback(ev.data))
  }
}
