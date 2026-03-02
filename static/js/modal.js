import { state } from './state.js';

const modalEl = document.getElementById('modal');
const nameEl = document.getElementById('modal-name');
const headEl = document.getElementById('modal-head');
const memberInputEl = document.getElementById('modal-member-input');
const memberChipsEl = document.getElementById('modal-members-chips');

export function renderModalMembers() {
  memberChipsEl.innerHTML = '';
  state.modalMembers.forEach((member, index) => {
    const chip = document.createElement('span');
    chip.className = 'member-chip';
    chip.innerHTML = `${member}<button type="button" class="member-chip-remove" data-index="${index}" aria-label="Remove member">&times;</button>`;
    memberChipsEl.appendChild(chip);
  });
}

export function addModalMembers(rawValue) {
  const values = String(rawValue || '')
    .split(/[,\n;]+/)
    .map((value) => value.trim())
    .filter(Boolean);

  values.forEach((value) => {
    if (!state.modalMembers.includes(value)) {
      state.modalMembers.push(value);
    }
  });

  renderModalMembers();
}

export function commitModalMemberInput() {
  addModalMembers(memberInputEl.value);
  memberInputEl.value = '';
}

export function openModal() {
  if (!state.selectedNode) {
    return;
  }

  const nodeData = state.selectedNode.data || state.selectedNode;
  nameEl.value = nodeData.name || '';
  headEl.value = nodeData.head || '';
  state.modalMembers = Array.isArray(nodeData.members)
    ? nodeData.members.map((member) => String(member).trim()).filter(Boolean)
    : [];

  renderModalMembers();
  memberInputEl.value = '';
  modalEl.dataset.nodeId = nodeData.id;
  modalEl.style.display = 'flex';
}

export function closeModal() {
  modalEl.style.display = 'none';
}

export function getModalPayload() {
  commitModalMemberInput();
  return {
    nodeId: modalEl.dataset.nodeId,
    name: nameEl.value,
    head: headEl.value,
    members: state.modalMembers.slice(),
  };
}

export function bindModalEvents(onSave) {
  document.getElementById('modal-close').addEventListener('click', closeModal);
  document.getElementById('modal-cancel').addEventListener('click', closeModal);
  document.getElementById('modal-save').addEventListener('click', () => {
    Promise.resolve(onSave()).catch(console.error);
  });

  modalEl.addEventListener('click', (event) => {
    if (event.target === modalEl) {
      closeModal();
    }
  });

  memberInputEl.addEventListener('keydown', (event) => {
    if (event.key === 'Enter' || event.key === ',') {
      event.preventDefault();
      commitModalMemberInput();
    }
  });

  memberInputEl.addEventListener('paste', (event) => {
    const pasted = (event.clipboardData || window.clipboardData).getData('text');
    if (/[,\n;]/.test(pasted)) {
      event.preventDefault();
      addModalMembers(pasted);
    }
  });

  document.addEventListener('click', (event) => {
    if (event.target.classList.contains('member-chip-remove')) {
      const index = Number(event.target.dataset.index);
      if (!Number.isNaN(index)) {
        state.modalMembers.splice(index, 1);
        renderModalMembers();
      }
    }
  });
}
