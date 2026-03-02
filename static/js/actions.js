import { updateEmployees } from './api.js';
import { closeModal, getModalPayload, openModal } from './modal.js';
import { state, } from './state.js';
import { clearNodeHighlight } from './chart.js';

async function persistChartData(chartData) {
  await updateEmployees(chartData);
  state.chart.render();
}

function deleteNodeAndChildren(nodeId, data) {
  const filteredData = data.filter((node) => node.id !== nodeId);
  const children = data.filter((node) => node.parentId === nodeId);
  let newData = filteredData;
  children.forEach((child) => {
    newData = deleteNodeAndChildren(child.id, newData);
  });
  return newData;
}

async function onSaveModal() {
  const { nodeId, name, head, members } = getModalPayload();
  state.chart.data().forEach((node) => {
    if (node.id === nodeId) {
      node.name = name;
      node.head = head;
      node.members = members;
    }
  });

  await persistChartData(state.chart.data());
  closeModal();
}

async function onAddNode() {
  const newNode = {
    imageUrl: 'https://raw.githubusercontent.com/bumbeishvili/Assets/master/Projects/D3/Organization%20Chart/cto.jpg',
    name: 'New Team',
    size: 125,
    members: [],
    head: 'Team Lead',
  };

  newNode.id = `node_${state.index++}`;
  newNode.parentId = state.selectedNode ? state.selectedNode.id : state.rootNodeId;

  const chartData = state.chart.data();
  chartData.push(newNode);
  await persistChartData(chartData);
}

async function onDeleteNode() {
  if (!state.selectedNode) {
    return;
  }

  const updatedData = deleteNodeAndChildren(state.selectedNode.id, state.chart.data());
  state.chart.data(updatedData);
  await persistChartData(state.chart.data());
  clearNodeHighlight();
}

export function bindActions() {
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
