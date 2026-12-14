import { test } from 'node:test'
import assert from 'node:assert/strict'
import { lineChanges, modeChanges } from '../adoc_gui/web/gitdiff.js'

test('the lines that changed since the commit', () => {
  const head = 'a\nb\nc\nd\n'
  assert.deepEqual(lineChanges(head, head), { added: [], changed: [], deleted: [] })
  assert.deepEqual(lineChanges(head, 'a\nB\nc\nd\n'), { added: [], changed: [1], deleted: [] })
  assert.deepEqual(lineChanges(head, 'a\nb\nnew\nc\nd\n'), { added: [2], changed: [], deleted: [] })
  assert.deepEqual(lineChanges(head, 'a\nc\nd\n'), { added: [], changed: [], deleted: [0] })
  assert.deepEqual(lineChanges(head, 'b\nc\nd\n'), { added: [], changed: [], deleted: [-1] })
  assert.deepEqual(lineChanges(head, 'a\nX\nY\nZ\nd\n'), { added: [3], changed: [1, 2], deleted: [] })
  assert.deepEqual(lineChanges('', 'x\n'), { added: [0], changed: [], deleted: [] })
})

test('the lines that are staged, and the ones that are not', () => {
  const head = 'a\nb\nc\nd\n'
  const index = 'a\nstaged\nc\nd\n'
  const text = 'a\nstaged\nc\ndraft\nd\n'
  assert.deepEqual(modeChanges(head, index, text, false), { added: [3], changed: [], deleted: [] })
  assert.deepEqual(modeChanges(head, index, text, true), { added: [], changed: [1], deleted: [] })
  assert.deepEqual(modeChanges(head, head, 'a\nc\nd\n', true), { added: [], changed: [], deleted: [] })
  assert.deepEqual(modeChanges(head, 'a\nc\nd\n', 'a\nc\nd\n', true), { added: [], changed: [], deleted: [0] })
  assert.deepEqual(modeChanges(null, 'x\n', 'x\ny\n', true), { added: [0], changed: [], deleted: [] })
  assert.deepEqual(modeChanges(null, 'x\n', 'x\ny\n', false), { added: [1], changed: [], deleted: [] })
  assert.equal(modeChanges(null, null, 'x\n', false), undefined)
})
