def _validate_graph_integrity(payload):
    node_ids = [node.get('id') for node in payload]
    id_set = set(node_ids)

    if len(id_set) != len(node_ids):
        return False, 'Duplicate node id values are not allowed'

    parent_map = {}
    for node in payload:
        node_id = node.get('id')
        parent_id = node.get('parentId')
        parent_map[node_id] = parent_id

        if parent_id == node_id:
            return False, f'Node "{node_id}" cannot have itself as parent'

        if parent_id is not None and parent_id not in id_set:
            return False, f'Node "{node_id}" references missing parent "{parent_id}"'

    color = {node_id: 0 for node_id in id_set}

    def has_cycle(node_id):
        color[node_id] = 1
        parent_id = parent_map.get(node_id)

        if parent_id in color:
            if color[parent_id] == 1:
                return True
            if color[parent_id] == 0 and has_cycle(parent_id):
                return True

        color[node_id] = 2
        return False

    for node_id in id_set:
        if color[node_id] == 0 and has_cycle(node_id):
            return False, 'Cycle detected in parent relationships'

    return True, None


def validate_employees_payload(payload):
    if not isinstance(payload, list):
        return False, 'Payload must be a list of nodes'

    for index, node in enumerate(payload):
        if not isinstance(node, dict):
            return False, f'Node at index {index} must be an object'

        if not node.get('id'):
            return False, f'Node at index {index} is missing required field: id'

        if not node.get('name'):
            return False, f'Node at index {index} is missing required field: name'

        if 'members' in node and not isinstance(node['members'], list):
            return False, f'Node at index {index} field "members" must be a list'

    return _validate_graph_integrity(payload)
