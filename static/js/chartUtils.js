export function estimateWrappedLines(text, maxCharsPerLine) {
  if (!text) {
    return 1;
  }
  return Math.max(1, Math.ceil(String(text).length / maxCharsPerLine));
}

export function getRequiredNodeHeight(nodeData) {
  const nameLines = estimateWrappedLines(nodeData.name, 18);
  const headLines = estimateWrappedLines(nodeData.head, 22);
  const members = Array.isArray(nodeData.members) ? nodeData.members : [];
  const memberLines = members.reduce(
    (sum, member) => sum + estimateWrappedLines(member, 26),
    0,
  );

  return 70 + (nameLines * 24) + (headLines * 20) + (memberLines * 18);
}
