"""Local-only object ownership, tenant isolation and authorization outcomes assessment."""
from engine import Rule, exact, main

TITLE = 'IDOR & Broken Object-Level Authorization Lab'
SCHEMA = {'action': str, 'same_tenant': bool, 'owns_object': bool, 'explicit_delegation': bool, 'delegation_allows_action': bool, 'observed_grant': bool, 'audit_recorded': bool}
RULES = (
    Rule('IDOR-01', 'Unauthorized object access', 'High', "Object-level authorization failures can expose or alter another user's data.", 'Enforce server-side ownership, tenant and action-specific authorization on every object request.'),
    Rule('IDOR-02', 'Expected authorized access', 'Medium', 'Overly restrictive authorization may block legitimate business operations.', 'Align authorization decisions with documented policy and validate legitimate access.'),
    Rule('IDOR-03', 'Audit evidence', 'Medium', 'Missing decision logs can prevent effective investigation and accountability.', 'Record authorization outcomes with non-sensitive actor, action and object references.'),
)

def evaluate(observation: dict) -> dict[str, bool]:
    o = exact(observation, SCHEMA, "observation")
    if o["action"] not in {"read","update","delete"}:
        raise ValueError("unsupported action")
    expected=o["same_tenant"] and (o["owns_object"] or (o["explicit_delegation"] and o["delegation_allows_action"]))
    return {"IDOR-01":expected or not o["observed_grant"],
            "IDOR-02":not expected or o["observed_grant"],
            "IDOR-03":o["audit_recorded"]}

if __name__ == "__main__":
    raise SystemExit(main(RULES, evaluate, TITLE))
