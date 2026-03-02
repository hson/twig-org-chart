import { fetchEmployees } from './api.js';
import { bindActions } from './actions.js';
import { initChart } from './chart.js';
import { bindModalEvents, openModal } from './modal.js';
import { setIndex, setRootNodeId } from './state.js';

function initializeState(data) {
  if (!Array.isArray(data) || data.length === 0) {
    return;
  }

  const ids = data
    .map((node) => parseInt(String(node.id || '').split('_')[1], 10))
    .filter((id) => !Number.isNaN(id));

  setIndex(ids.length > 0 ? Math.max(...ids) + 1 : 0);

  const rootNode = data.find((node) => node.parentId == null);
  setRootNodeId(rootNode ? rootNode.id : data[0].id);
}

async function boot() {
  try {
    const data = await fetchEmployees();
    initializeState(data);

    initChart(data, openModal);

    const { onSaveModal } = bindActions();
    bindModalEvents(onSaveModal);
  } catch (error) {
    console.error(error);
  }
}

boot();
