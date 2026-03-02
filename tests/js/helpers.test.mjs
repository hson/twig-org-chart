import test from 'node:test';
import assert from 'node:assert/strict';

import { getRequiredNodeHeight } from '../../static/js/chartUtils.js';
import { parseMemberValues, addUniqueMembers } from '../../static/js/memberUtils.js';
import { deleteNodeAndChildren } from '../../static/js/treeUtils.js';

test('getRequiredNodeHeight grows with additional content', () => {
  const shortNode = {
    name: 'Team',
    head: 'Lead',
    members: ['A'],
  };

  const tallNode = {
    name: 'Very Long Team Name That Wraps',
    head: 'Senior Coordinator Name That Also Wraps',
    members: ['First Member Name', 'Second Member Name', 'Third Member Name'],
  };

  assert.ok(getRequiredNodeHeight(tallNode) > getRequiredNodeHeight(shortNode));
});

test('parseMemberValues handles commas, semicolons, and new lines', () => {
  const values = parseMemberValues(' Alice, Bob\nCharlie;  Dana  ,, ;');
  assert.deepEqual(values, ['Alice', 'Bob', 'Charlie', 'Dana']);
});

test('addUniqueMembers appends only new values', () => {
  const members = addUniqueMembers(['Alice', 'Bob'], 'Bob, Charlie, Alice, Dana');
  assert.deepEqual(members, ['Alice', 'Bob', 'Charlie', 'Dana']);
});

test('deleteNodeAndChildren removes selected node descendants only', () => {
  const data = [
    { id: 'root', parentId: null },
    { id: 'a', parentId: 'root' },
    { id: 'a1', parentId: 'a' },
    { id: 'b', parentId: 'root' },
  ];

  const result = deleteNodeAndChildren('a', data);
  const ids = result.map((node) => node.id);
  assert.deepEqual(ids, ['root', 'b']);
});
