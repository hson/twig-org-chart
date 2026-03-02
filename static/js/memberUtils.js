export function parseMemberValues(rawValue) {
  return String(rawValue || '')
    .split(/[,\n;]+/)
    .map((value) => value.trim())
    .filter(Boolean);
}

export function addUniqueMembers(existingMembers, rawValue) {
  const next = [...existingMembers];
  parseMemberValues(rawValue).forEach((value) => {
    if (!next.includes(value)) {
      next.push(value);
    }
  });
  return next;
}
