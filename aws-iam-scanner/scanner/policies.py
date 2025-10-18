from typing import Dict, Any

def is_policy_too_permissive(policy_doc: Dict[str, Any])-> bool:
    statements = policy_doc.get("Statement",[])

    #normalize to list if not already
    if not isinstance(statements, list):
        statements = [statements]

    for stmt in statements:
        if stmt.get("Effect")  == 'Allow':
            actions = stmt.get("Action", [])
            resources = stmt.get("Resource", [])

            if isinstance(actions, str):
                actions = [actions]
            if isinstance(resources, str):
                resources = [resources]

            if "*" in actions or "*" in resources:
                return True
    return False
