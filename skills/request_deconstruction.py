import os
import json
from typing import Dict, Any


def deconstruct_request(request: Dict[str, Any]) -> Dict[str, Any]:
    """
    Deconstruct the incoming request into actionable components.
    
    Args:
        request (Dict[str, Any]): The request context.
    
    Returns:
        Dict[str, Any]: Deconstructed plan and risk assessment.
    """
    # Extract control context
    control_context = request.get('control_context', {})
    
    # Extract delivery context
    delivery_context = request.get('delivery_context', {})
    
    # Extract project context
    project_context = request.get('project_context', {})
    
    # Extract runtime context
    runtime_context = request.get('runtime_context', {})
    
    # Generate deconstructed plan
    deconstructed_plan = {
        "control_context": control_context,
        "delivery_context": delivery_context,
        "project_context": project_context,
        "runtime_context": runtime_context
    }
    
    # Perform basic risk assessment
    risk_assessment = {
        "risk_class": control_context.get("risk_class", "UNKNOWN"),
        "allowed_actions": control_context.get("allowed_actions", []),
        "blocked_actions": control_context.get("blocked_actions", []),
        "stop_conditions": control_context.get("stop_conditions", [])
    }
    
    return {
        "DeconstructedPlan": deconstructed_plan,
        "RiskAssessment": risk_assessment
    }


if __name__ == "__main__":
    # Example usage
    request_context = {
        "schema_version": "1.0.0",
        "version": None,
        "job_id": None,
        "repository_path": None,
        "operating_model": None,
        "automation_policy": None,
        "request_payload": None,
        "control_context": {
            "context_package_id": "pkg_onboard-54d8b887",
            "job_id": "onboard-54d8b887",
            "automation_profile": "MANUAL_APPROVAL",
            "risk_class": "UNKNOWN",
            "skill_execution_id": None,
            "allowed_actions": [
                "search_web",
                "view_file",
                "list_dir",
                "grep_search",
                "read_url_content",
                "mcp_*"
            ],
            "blocked_actions": [
                "git_commit",
                "git_push",
                "modify_system_files"
            ],
            "stop_conditions": [
                "plan_drafted",
                "escalate_to_operator"
            ],
            "issued_by": "execution_orchestrator",
            "issued_at": "now"
        },
        "delivery_context": {
            "objective": "Executing bound skill: Request Deconstruction",
            "approved_scope": "Bounded execution: request_deconstruction",
            "acceptance_criteria": [],
            "anti_goals": [],
            "required_evidence": [
                "DeconstructedPlan",
                "RiskAssessment"
            ],
            "execution_plan": []
        },
        "project_context": {
            "repository_path": "/Users/baby-claw/Development/gandercoder/gandercoder-platform/products/gandercoder-control-plane/apps/api/.gandercoder/jobs/onboard-54d8b887/worktree",
            "capability_bundles": [],
            "reuse_candidates": []
        },
        "runtime_context": {
            "active_skill_id": None
        }
    }
    
    result = deconstruct_request(request_context)
    print(json.dumps(result, indent=2))