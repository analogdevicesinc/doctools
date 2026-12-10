import { test } from 'node:test'
import assert from 'node:assert/strict'
import { parse, outline } from './helper.mjs'
import { buildMarkdownModel } from '../adoc_gui/web/mdmodel.js'
import {
  applyEdit, insertText, deleteBackward, insertParagraph, toggleInline, addOption, addLabel, addTab, addDirective,
  addRole, addTable, setHeading, headingAt, setLink, tableStep, leaveDirective, openContent, withoutTrailing, fold
} from '../adoc_gui/web/ops.js'
import { linkOf } from '../adoc_gui/web/links.js'
import { completionAt, matching, roleQuestion } from '../adoc_gui/web/lsp.js'
import { referenceText } from '../adoc_gui/web/refs.js'
import { sourceMarks, codeOf, codeEdit } from '../adoc_gui/web/code.js'

const modelOf = buildMarkdownModel

function run(marked, op, ...args) {
  const { source, a, b } = parse(marked)
  const edit = op(modelOf(source), a, b, ...args)
  if (!edit) return marked
  const out = applyEdit(source, edit)
  if (edit.anchor !== undefined && edit.anchor !== edit.caret)
    return out.slice(0, edit.anchor) + '[' + out.slice(edit.anchor, edit.caret) + ']' + out.slice(edit.caret)
  return out.slice(0, edit.caret) + '|' + out.slice(edit.caret)
}

// An operation that takes the caret and a block of the model
const at = (marked, op, pick, ...args) => run(marked, (model, a) => op(model, pick(model), ...args))

const shown = (model, block) => (block.inlines ?? []).map(l => l.kind === 'soft' ? ' ' : model.source.slice(l.s, l.e)).join('')
const find = (block, test) => {
  if (test(block)) return block
  for (const child of block.children ?? []) {
    const found = find(child, test)
    if (found) return found
  }
  return undefined
}
const directiveOf = (model, name) => find(model.root, b => b.kind === 'directive' && b.name === name)

// Nothing of the source is lost: each character that is not a space is in
// a leaf or in the hidden markup
function covered(source) {
  const model = modelOf(source)
  const seen = new Uint8Array(source.length)
  for (const l of model.leaves) seen.fill(1, l.s, l.e)
  for (const [a, b] of model.hidden) seen.fill(1, a, b)
  return [...source].every((c, i) => seen[i] || /\s/.test(c))
}

test('the blocks of a document', () => {
  const source = [
    '(top)=', '', '# Title', '', 'Some **bold** text', 'on two lines.', '', '## Part', '',
    '- one', '- two', '', '1. first', '2. second', '', '> quoted', '', '% a comment', '', '---', '',
    '```python', 'print(1)', '```', '', '```{note}', 'A note.', '```', ''
  ].join('\n')
  const model = modelOf(source)
  assert.equal(outline(model.root),
    'document(target heading1 paragraph heading2 list(item(paragraph) item(paragraph)) ' +
    'list(item(paragraph) item(paragraph)) quote(paragraph) raw raw directive:code-block(caption raw) directive:note(paragraph))')
  assert.equal(shown(model, model.root.children[2]), 'Some bold text on two lines.')
  assert.ok(covered(source))
})

test('the headings over their underline', () => {
  const model = modelOf('Title\n=====\n\nPart\n----\n\ntext\n')
  assert.equal(outline(model.root), 'document(heading1 heading2 paragraph)')
  assert.equal(shown(model, model.root.children[0]), 'Title')
})

test('the inline markup', () => {
  const model = modelOf('a **b** *c* _d_ `e` {ref}`f` {doc}`g <h>` [i](https://j) <https://k> ![l](m.png) x_y_z\n')
  const kinds = model.leaves.filter(l => l.kind !== 'text' && l.kind !== 'soft').map(l => [l.kind, model.source.slice(l.s, l.e)])
  assert.deepEqual(kinds, [
    ['strong', 'b'], ['emphasis', 'c'], ['emphasis', 'd'], ['literal', 'e'], ['role', 'f'], ['role', 'g'],
    ['link', 'i'], ['link', 'https://k'], ['markup', '![l](m.png)']
  ])
  assert.equal(model.leaves.find(l => l.kind === 'role').role, 'ref')
})

test('a directive, its argument, its options and its content', () => {
  const source = '````{card} Title\n:link: x\n:shadow:\n\nText of it.\n\n```{image} a.png\n:width: 50%\n```\n````\n'
  const model = modelOf(source)
  const card = directiveOf(model, 'card')
  assert.equal(outline(card), 'directive:card(caption options(option:link option:shadow) paragraph directive:image(caption options(option:width)))')
  assert.equal(shown(model, card.children[0]), 'Title')
  const [link, shadow] = card.children[1].children
  assert.equal(link.name, 'link')
  assert.equal(model.source.slice(link.inlines[1].s, link.inlines[1].e), 'x')
  assert.ok(shadow.empty)
  assert.equal(card.fence.close.e, source.length - 1)
  assert.ok(covered(source))
})

test('a directive with its options in a block of them', () => {
  const model = modelOf('```{figure} a.png\n---\nwidth: 50%\n---\nCaption\n```\n')
  assert.equal(outline(model.root), 'document(directive:figure(caption raw paragraph))')
})

test('a list table, and a table of bars', () => {
  const list = modelOf('```{list-table}\n:header-rows: 1\n\n* - A\n  - B\n* - 1\n  - 2\n```\n')
  assert.equal(outline(list.root), 'document(directive:list-table(caption options(option:header-rows) table(row(cell(paragraph) cell(paragraph)) row(cell(paragraph) cell(paragraph)))))')
  const bars = modelOf('| A | B |\n|---|:-:|\n| 1 | 2 |\n')
  const table = bars.root.children[0]
  assert.equal(outline(bars.root), 'document(table(row(cell(line) cell(line)) row(cell(line) cell(line))))')
  assert.deepEqual(table.align, ['', 'center'])
})

test('nested lists and the text of an item on several lines', () => {
  const model = modelOf('- one\n  goes on\n\n  - inner\n- two\n')
  assert.equal(outline(model.root), 'document(list(item(paragraph list(item(paragraph))) item(paragraph)))')
  assert.equal(shown(model, model.root.children[0].children[0].children[0]), 'one goes on')
})

test('typing, backspace and enter', () => {
  assert.equal(run('# Tit|\n', insertText, 'le'), '# Title|\n')
  assert.equal(run('a **bold**| b\n', deleteBackward), 'a **bol|** b\n')
  assert.equal(run('one| two\n', insertParagraph), 'one\n\n|two\n')
  assert.equal(run('- one|\n', insertParagraph), '- one\n- |\n')
  assert.equal(run('1. one|\n', insertParagraph), '1. one\n2. |\n')
  assert.equal(run('> one| two\n', insertParagraph), '> one\n>\n> |two\n')
  assert.equal(run('# Title|\n', insertParagraph), '# Title\n\n|\n')
})

test('the markup of the toolbar', () => {
  assert.equal(run('a [b] c\n', toggleInline, 'code'), 'a `[b]` c\n')
  assert.equal(run('a [b] c\n', toggleInline, 'bold'), 'a **[b]** c\n')
  assert.equal(run('a `b|` c\n', toggleInline, 'code'), 'a b| c\n')
  assert.equal(run('a [b] c\n', addRole, 'ref'), 'a {ref}`b|` c\n')
  assert.equal(run('a [b] c\n', setLink, 'b', 'https://x.org'), 'a [b](https://x.org)| c\n')
  assert.equal(run('a [https://x.org] c\n', setLink, '', 'https://x.org'), 'a <https://x.org>| c\n')
})

test('headings are made with #', () => {
  const level = (marked, n) => run(marked, (model, a) => setHeading(model, a, n))
  assert.equal(level('Ti|tle\n', 1), '# Ti|tle\n')
  assert.equal(level('# Ti|tle\n\ntext\n', 0), 'Ti|tle\n\ntext\n')
  assert.equal(level('# A\n\n## Ti|tle\n', 1), '# A\n\n# Ti|tle\n')
  assert.equal(level('Ti|tle\n-----\n', 1), '# Ti|tle\n')
  assert.equal(headingAt(modelOf('# A\n\nte|xt\n'), 6).max, 2)
})

test('a directive is added as a fence', () => {
  const add = (marked, name, lines) => run(marked, (model, a) => addDirective(model, a, name, lines))
  assert.equal(add('text|\n', 'note'), 'text\n\n```{note}|\n```\n')
  assert.equal(add('text|\n', 'list-table', [':header-rows: 1', '', '* - A', '  - B']),
    'text\n\n```{list-table}|\n:header-rows: 1\n\n* - A\n  - B\n```\n')
  assert.equal(add('text|\n', 'tab-set', ['', '.. tab-item:: Tab', '', '   Text']),
    'text\n\n````{tab-set}|\n```{tab-item} Tab\nText\n```\n````\n')
  // In a directive: its fence gets longer
  assert.equal(add('```{note}\ntext|\n```\n', 'tip'), '````{note}\ntext\n\n```{tip}|\n```\n````\n')
})

test('the content, the options, the label, the tab', () => {
  const note = model => directiveOf(model, 'note')
  assert.equal(at('```{note}\n```\n|', openContent, note), '```{note}\n|\n```\n')
  assert.equal(at('```{note}\n\n```\n|', openContent, note), '```{note}\n|\n```\n')
  assert.equal(run('```{admonition}|\n```\n', insertText, 'x'), '```{admonition} x|\n```\n')
  // A note takes no argument: what is typed is its content
  assert.equal(run('```{note}|\n```\n', insertText, 'x'), '```{note}\nx|\n```\n')
  assert.equal(at('```{image} a.png\n```\n|', addOption, model => directiveOf(model, 'image')),
    '```{image} a.png\n:[option]:\n```\n')
  assert.equal(at('text\n# Title|\n', addLabel, model => model.root.children[1]), 'text\n\n([label])=\n\n# Title\n')
  assert.equal(at('````{tab-set}\n```{tab-item} A\nText\n```\n````\n|', addTab, model => directiveOf(model, 'tab-set')),
    '````{tab-set}\n```{tab-item} A\nText\n```\n\n```{tab-item}|\n```\n````\n')
  assert.equal(at('```{note}\ntext\n\n```\n|', leaveDirective, note), '```{note}\ntext\n```\n\n|')
  // Enter on the empty line at its end leaves it
  assert.equal(run('```{note}\ntext\n|\n```\n', insertParagraph), '```{note}\ntext\n```\n\n|')
})

// The source after an operation at an offset, the caret as '@'
function runAt(source, offset, op) {
  const edit = op(modelOf(source), offset, offset)
  const out = applyEdit(source, edit)
  return out.slice(0, edit.caret) + '@' + out.slice(edit.caret)
}

test('tables', () => {
  assert.equal(run('text|\n', (model, a) => addTable(model, a, 'grid', 2, 2)),
    'text\n\n| |       |        |\n|--------|--------|\n|        |        |\n')
  const table = '| A | B |\n|:--|---|\n| 1 | 2 |\n'
  assert.equal(runAt(table, table.indexOf('1') + 1, (model, a) => insertText(model, a, a, 'longer')),
    '| A       | B   |\n|:--------|-----|\n| 1longer@ | 2   |\n')
  assert.equal(runAt(table, table.indexOf('2') + 1, (model, a) => tableStep(model, a, 1)),
    '| A   | B   |\n|:----|-----|\n| 1   | 2   |\n| @    |     |\n')
  assert.equal(run('text|\n', (model, a) => addTable(model, a, 'list', 2, 2)),
    'text\n\n```{list-table}\n:header-rows: 1\n\n* - |\n  - \n* - \n  - \n```\n')
})

test('the links of Markdown', () => {
  const model = modelOf('[a](https://x.org) <https://y.org> [b][c]\n\n[c]: https://z.org\n')
  const links = model.leaves.filter(l => l.kind === 'link').map(l => linkOf(model, l))
  assert.deepEqual(links.map(l => [l.kind, l.text, l.target]), [
    ['embedded', 'a', 'https://x.org'], ['address', 'https://y.org', 'https://y.org'], ['named', 'b', 'https://z.org']
  ])
})

test('the completion and the roles of Markdown', () => {
  assert.equal(completionAt('see {ref}`fo', '', true).request.completion, 'local_targets')
  assert.equal(completionAt('see {r', '', true).request.completion, 'roles')
  assert.equal(completionAt('see {r', '', true).item({ name: 'ref' }), 'ref}`')
  assert.equal(completionAt('```{no', '', true).item({ name: 'note' }), 'note}')
  const fence = matching([{ name: 'grid' }], completionAt('> ````', '', true))
  assert.deepEqual(fence.map(item => [item.label, item.text]), [['code-block', '\n> '], ['{grid}', '{grid}']])
  assert.equal(completionAt('```py', '', true), undefined)
  assert.equal(completionAt('see :ref:`fo', '', true), undefined)
  assert.deepEqual(roleQuestion('{ref}`a <b>`'), { role: 'ref', title: 'a', target: 'b' })
  assert.equal(referenceText('', 'ref', 'x', 'X', true), '{ref}`X <x>`')
})

test('the line breaks of Markdown are saved', () => {
  assert.equal(withoutTrailing('a  \nb  \n\nc \n', true), 'a  \nb\n\nc\n')
  assert.equal(withoutTrailing('a  \nb\n'), 'a\nb\n')
})

test('a long line is folded, no line starts as markup', () => {
  const model = modelOf('- ' + 'word '.repeat(14) + '# not a title\n')
  const [change] = fold(model, 3, 3, 40)
  const out = applyEdit(model.source, { start: change.from, end: change.to, text: change.insert })
  assert.ok(out.split('\n').slice(1).every(line => line === '' || (line.startsWith('  ') && !/^\s*#/.test(line))), out)
})

test('the source is coloured', () => {
  const model = modelOf('```{note}\ntext\n```\n')
  assert.ok(sourceMarks(model).some(mark => mark.name === 't-directive' && mark.from === 0 && mark.to === 9))
})

test('enter twice at the end of a directive leaves it', () => {
  const once = run('```{tip}\ntext|\n```\n', insertParagraph)
  assert.equal(run(once, insertParagraph), '```{tip}\ntext\n```\n\n|')
})

test('a table without the bars at its ends, a label with spaces', () => {
  const model = modelOf('| A |  B\n|---|---|\n| 1 | 2\n\n(a label)=\n')
  const table = model.root.children[0]
  assert.equal(outline(model.root), 'document(table(row(cell(line) cell(line)) row(cell(line) cell(line))) target)')
  assert.equal(model.source.slice(table.children[1].children[1].s, table.children[1].children[1].e), '2')
  assert.equal(model.leaves.find(l => l.kind === 'label') && model.source.slice(model.root.children[1].inlines[0].s, model.root.children[1].inlines[0].e), 'a label')
})

test('the third backtick opens a fence and closes it', () => {
  const type = (marked, text) => [...text].reduce((out, char) => run(out, insertText, char), marked)
  assert.equal(type('text\n\n|\n', '```'), 'text\n\n```|\n```\n')
  assert.equal(type('|', '````'), '````|\n````\n')
  assert.equal(type('|', '````{grid}'), '````{grid}|\n````\n')
  assert.equal(type('|', '```python'), '```python|\n```\n')
  assert.equal(type('|', '```{card} One'), '```{card} One|\n```\n')
  assert.equal(type('> |', '```'), '> ```|\n> ```')
  // In a directive: its fence gets longer
  assert.equal(type('```{note}\n|\n```\n', '```'), '````{note}\n\n```|\n```\n\n````\n')
  // The fence that closes a directive that is open is typed as it is
  assert.equal(type('```{note}\ntext\n|', '```'), '```{note}\ntext\n\n```|\n')
  assert.equal(type('a `|\n', '`'), 'a ``|\n')
})

test('a fence is text until enter', () => {
  assert.equal(outline(modelOf('```{gr\n```\n').root), 'document(paragraph)')
  assert.equal(outline(modelOf('```python\n```\n').root), 'document(paragraph)')
  assert.equal(outline(modelOf('```{grid}\n```\n').root), 'document(directive:grid())')
  assert.equal(run('```python|\n```\n', insertParagraph), '```python\n|\n```\n')
  assert.equal(outline(modelOf('```python\n\n```\n').root), 'document(directive:code-block(caption))')
  assert.equal(run('```python\n|\n```\n', insertText, 'x'), '```python\nx|\n```\n')
  assert.equal(run('````|\n````\n', deleteBackward), '```|\n```\n')
  assert.equal(run('text\n\n```|\n```\n', deleteBackward), 'text\n\n``|\n')
  assert.equal(run('```py|\n```\n', deleteBackward), '```p|\n```\n')
})

test('code that is emptied keeps an empty line in its fence', () => {
  const model = modelOf('text\n\n```c\na\nb\n```\n\nafter\n')
  const edit = codeEdit(model, codeOf(model, directiveOf(model, 'code-block')), 'a\nb', '')
  const emptied = applyEdit(model.source, edit)
  assert.equal(emptied, 'text\n\n```c\n\n```\n\nafter\n')
  const empty = modelOf(emptied)
  const code = codeOf(empty, directiveOf(empty, 'code-block'))
  assert.equal(applyEdit(emptied, codeEdit(empty, code, '', 'x')), 'text\n\n```c\nx\n```\n\nafter\n')
})
