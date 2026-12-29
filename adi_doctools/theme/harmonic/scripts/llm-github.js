"use strict"

/* Read-only GitHub tools, limited to the organization. */

const ORG = 'analogdevicesinc'
const API = 'https://api.github.com'
const RAW = `https://raw.githubusercontent.com/${ORG}`
const cut = (text, max) => text?.length > max ? text.slice(0, max) + '…' : text ?? ''

const check = (repo, path) => {
  if (!/^(?!\.+$)[\w.-]+$/.test(repo ?? '') || String(path ?? '').split('/').includes('..'))
    throw new Error(`Expected a repository name of ${ORG} and a path.`)
}

async function get (url, signal) {
  const response = await fetch(url, {signal})
  if (!response.ok)
    throw new Error(response.headers.get('x-ratelimit-remaining') === '0' ?
      'GitHub rate limit reached.' : `GitHub HTTP ${response.status}.`)
  return url.startsWith(RAW) ? response.text() : response.json()
}

const search = async (kind, q, signal) =>
  (await get(`${API}/search/${kind}?per_page=10&q=${encodeURIComponent(`${q} org:${ORG}`)}`, signal)).items

const tool = (name, description, properties, required, run) =>
  ({name, description, parameters: {type: 'object', properties, required}, run})
const str = description => ({type: 'string', description})
const repo = str(`Repository name, like "linux".`)
const number = {type: 'integer'}
const ref = str('Branch, tag or commit, empty for the default.')

export function githubTools () {
  return [
    tool('search_issues', `Search issues and pull requests of github.com/${ORG}.`, {
      query: str('Keywords, search qualifiers allowed, like repo:linux is:pr.'),
    }, ['query'], async ({query}, signal) => {
      const items = await search('issues', query.replace(/\brepo:(?!\S*\/)/g, `repo:${ORG}/`), signal)
      const output = items.map(i => ({
        repo: i.repository_url.split('/').pop(), number: i.number, pr: !!i.pull_request,
        state: i.state, title: i.title, url: i.html_url, body: cut(i.body, 300),
      }))
      return {output, display: {count: items.length, repos: output.map(i => i.repo)}}
    }),
    tool('search_repos', `Search the repositories of github.com/${ORG} by name, description and topics. Part numbers rarely match, use search_issues for those.`, {
      query: str('Keywords.'),
    }, ['query'], async ({query}, signal) => {
      const items = await search('repositories', query, signal)
      return {output: items.map(r => ({repo: r.name, description: r.description, topics: r.topics, url: r.html_url})),
              display: {count: items.length}}
    }),
    tool('list_dir', 'List a directory of a repository.', {repo, path: str('Empty for the root.'), ref},
      ['repo'], async ({repo, path, ref}, signal) => {
        check(repo, path)
        const entries = await get(`${API}/repos/${ORG}/${repo}/contents/${path ?? ''}?ref=${ref ?? ''}`, signal)
        return {output: [].concat(entries).map(({name, type}) => ({name, type})),
                display: {url: `https://github.com/${ORG}/${repo}/tree/${ref || 'HEAD'}/${path ?? ''}`}}
      }),
    tool('read_file', 'Read a text file of a repository, from a line on.', {
      repo, path: str('File path.'), ref, start: {type: 'integer', description: 'First line, from 1.'},
    }, ['repo', 'path'], async ({repo, path, ref, start = 1}, signal) => {
      check(repo, path)
      const lines = (await get(`${RAW}/${repo}/${ref || 'HEAD'}/${path}`, signal)).split('\n')
      const url = `https://github.com/${ORG}/${repo}/blob/${ref || 'HEAD'}/${path}`
      return {output: {url: `${url}#L${start}`, lines: lines.length, text: cut(lines.slice(start - 1).join('\n'), 12000)},
              display: {url}}
    }),
    tool('get_issue', 'Read an issue, with its comments.', {repo, number}, ['repo', 'number'], async ({repo, number}, signal) => {
      check(repo)
      const url = `${API}/repos/${ORG}/${repo}/issues/${number}`
      const [issue, comments] = await Promise.all([get(url, signal), get(`${url}/comments`, signal)])
      return {output: {
        title: issue.title, url: issue.html_url, state: issue.state, body: cut(issue.body, 2000),
        comments: comments.map(c => ({author: c.user.login, body: cut(c.body, 800)})),
      }, display: {url: issue.html_url, title: issue.title}}
    }),
    tool('get_pull', 'Read a pull request, with its changed files.', {repo, number}, ['repo', 'number'], async ({repo, number}, signal) => {
      check(repo)
      const url = `${API}/repos/${ORG}/${repo}/pulls/${number}`
      const [pull, files] = await Promise.all([get(url, signal), get(`${url}/files`, signal)])
      return {output: {
        title: pull.title, url: pull.html_url, state: pull.merged_at ? 'merged' : pull.state, body: cut(pull.body, 2000),
        files: files.map(f => ({path: f.filename, status: f.status, patch: cut(f.patch, 1200)})),
      }, display: {url: pull.html_url, title: pull.title}}
    }),
  ]
}
