"""Route outcome writer."""



def write_route_outcome(
    ctx,
    decision,
    task_success: bool,
    verifier_score: float | None = None,
    tests_passed: bool | None = None,
    escalated: bool = False,
    failure_reason: str | None = None,
) -> dict:
    """Write a route_outcome event to the ledger."""
    return ctx.append("route_outcome", {
        "task_success": task_success,
        "verifier_score": verifier_score,
        "tests_passed": tests_passed,
        "escalated": escalated,
        "failure_reason": failure_reason,
        "decision_kind": "model_selection",
    })
