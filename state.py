"""
State definition for the Spring Boot Migration Agent.
"""
from typing import TypedDict


class AgentState(TypedDict):
    """
    State for the Spring Boot migration agent workflow.
    
    Attributes:
        project_root: Path to the Java Spring Boot application
        build_status: Current status of the build process
        current_error: The specific error message from Maven output
        failed_file: The path to the file causing the error
        iterations: Number of retry attempts (max 5)
        jira_id: JIRA issue ID (e.g., "BOOT-123")
        jira_title: Title of the JIRA issue
        jira_description: Description of the JIRA issue
        branch_name: Git branch name for the migration
        pr_url: URL of the created pull request
        pr_number: Number of the created pull request
    """
    project_root: str
    build_status: str  # "PENDING", "COMPILING", "TESTING", "SUCCESS", "FAILED"
    current_error: str
    failed_file: str
    iterations: int
    jira_id: str
    jira_title: str
    jira_description: str
    branch_name: str
    pr_url: str
    pr_number: int