const state = {
  chart: null,
  selectedNode: null,
  index: 0,
  rootNodeId: null,
  modalMembers: [],
};

export const DOUBLE_CLICK_WINDOW_MS = 320;

export function getState() {
  return state;
}

export function setChart(chart) {
  state.chart = chart;
}

export function setSelectedNode(node) {
  state.selectedNode = node;
}

export function clearSelectedNode() {
  state.selectedNode = null;
}

export function setIndex(index) {
  state.index = index;
}

export function incrementIndex() {
  state.index += 1;
  return state.index;
}

export function setRootNodeId(nodeId) {
  state.rootNodeId = nodeId;
}

export function setModalMembers(members) {
  state.modalMembers = members;
}

export function getModalMembers() {
  return state.modalMembers;
}
