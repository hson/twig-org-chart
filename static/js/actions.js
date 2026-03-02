import { updateEmployees } from './api.js';
import { closeModal, getModalPayload, openModal } from './modal.js';
import { getState, incrementIndex } from './state.js';
import { clearNodeHighlight } from './chart.js';
import { deleteNodeAndChildren } from './treeUtils.js';

async function applyAndPersist(mutatorFn) {
  const state = getState();
  const currentData = state.chart.data();
  const nextData = mutatorFn(currentData);

  state.chart.data(nextData);
  await updateEmployees(nextData);
  state.chart.render();
}

async function onSaveModal() {
  const state = getState();
  const { nodeId, name, head, members } = getModalPayload();
  await applyAndPersist((data) =>
    data.map((node) => {
      if (node.id === nodeId) {
        return {
          ...node,
          name,
          head,
          members,
        };
      }
      return node;
    }),
  );

  if (state.selectedNode) {
    const selectedData = state.selectedNode.data || state.selectedNode;
    if (selectedData.id === nodeId) {
      selectedData.name = name;
      selectedData.head = head;
      selectedData.members = members;
    }
  }
  closeModal();
}

async function onAddNode() {
  const state = getState();
  const newNode = {
    imageUrl: 'https://raw.githubusercontent.com/bumbeishvili/Assets/master/Projects/D3/Organization%20Chart/cto.jpg',
    name: 'New Team',
    size: 125,
    members: [],
    head: 'Team Lead',
  };

  newNode.id = `node_${incrementIndex() - 1}`;
  newNode.parentId = state.selectedNode ? state.selectedNode.id : state.rootNodeId;
  await applyAndPersist((data) => [...data, newNode]);
}

async function onDeleteNode() {
  const state = getState();
  if (!state.selectedNode) {
    return;
  }

  await applyAndPersist((data) => deleteNodeAndChildren(state.selectedNode.id, data));
  clearNodeHighlight();
}

export function bindActions() {
  const state = getState();
  document.getElementById('btn-add').addEventListener('click', () => onAddNode().catch(console.error));
  document.getElementById('btn-edit').addEventListener('click', openModal);
  document.getElementById('btn-delete').addEventListener('click', () => onDeleteNode().catch(console.error));
  document.getElementById('btn-expand-all').addEventListener('click', () => state.chart.expandAll().render());
  document.getElementById('btn-collapse-all').addEventListener('click', () => state.chart.collapseAll().render());
  document.getElementById('btn-fit').addEventListener('click', () => state.chart.fit());
  document.getElementById('btn-zoom-out').addEventListener('click', () => state.chart.zoomOut());
  document.getElementById('btn-zoom-in').addEventListener('click', () => state.chart.zoomIn());
  document.getElementById('btn-export-img').addEventListener('click', () => state.chart.exportImg({ full: true }));
  document.getElementById('btn-export-svg').addEventListener('click', () => state.chart.exportSvg());

  return { onSaveModal };
}
