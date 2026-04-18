```json
{
  "diff": "{
    \"schema_version\": \"1.0.0\",
    \"version\": null,
    \"job_id\": null,
    \"repository_path\": null,
    \"operating_model\": null,
    \"automation_policy\": null,
    \"request_payload\": null,
    \"control_context\": {
      \"context_package_id\": \"pkg_onboard-cd1a1576\",
      \"job_id\": \"onboard-cd1a1576\",
      \"automation_profile\": \"MANUAL_APPROVAL\",
      \"risk_class\": \"UNKNOWN\",
      \"skill_execution_id\": null,
      \"allowed_actions\": [
        \"search_web\",
        \"view_file\",
        \"list_dir\",
        \"grep_search\",
        \"read_url_content\",
        \"mcp_*\"
      ],
      \"blocked_actions\": [
        \"git_commit\",
        \"git_push\",
        \"modify_system_files\"
      ],
      \"stop_conditions\": [
        \"plan_drafted\",
        \"escalate_to_operator\"
      ],
      \"issued_by\": \"execution_orchestrator\",
      \"issued_at\": \"now\"
    },
    \"delivery_context\": {
      \"objective\": \"Executing bound skill: Request Deconstruction\",
      \"approved_scope\": \"Bounded execution: request_deconstruction\",
      \"acceptance_criteria\": [],
      \"anti_goals\": [],
      \"required_evidence\": [
        \"DeconstructedPlan\",
        \"RiskAssessment\"
      ],
      \"execution_plan\": []
    },
    \"project_context\": {
      \"repository_path\": \"/Users/baby-claw/Development/gandercoder/gandercoder-platform/products/gandercoder-control-plane/apps/api/.gandercoder/jobs/onboard-cd1a1576/worktree\",
      \"capability_bundles\": [],
      \"reuse_candidates\": []
    },
    \"runtime_context\": {
      \"active_skill_id\": null
    }
  }"
}
```