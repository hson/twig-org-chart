export function deleteNodeAndChildren(nodeId, data) {
  const filteredData = data.filter((node) => node.id !== nodeId);
  const children = data.filter((node) => node.parentId === nodeId);

  let newData = filteredData;
  children.forEach((child) => {
    newData = deleteNodeAndChildren(child.id, newData);
  });

  return newData;
}
