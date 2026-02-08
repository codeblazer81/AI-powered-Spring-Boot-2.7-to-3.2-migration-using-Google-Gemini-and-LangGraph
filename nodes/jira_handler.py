"""
JIRA Handler Node for Spring Boot Migration Agent.
Fetches JIRA issue details (mocked for demo purposes).
"""
import re
from state import AgentState


# Mock JIRA database
MOCK_JIRA_ISSUES = {
    "BOOT-123": {
        "title": "Migrate Customer Service to Spring Boot 3.2",
        "description": "Upgrade the customer-service microservice from Spring Boot 2.7 to 3.2 to take advantage of new features and security updates. This includes updating dependencies and fixing any compatibility issues.",
        "project": "customer-service",
        "status": "In Progress",
        "assignee": "developer@company.com"
    },
    "BOOT-456": {
        "title": "Update Order Management API to Spring Boot 3.2",
        "description": "Migrate order-management-api from Spring Boot 2.7.5 to 3.2.0. Update all javax imports to jakarta and ensure all tests pass.",
        "project": "order-management-api",
        "status": "To Do",
        "assignee": "team-lead@company.com"
    },
    "BOOT-789": {
        "title": "Spring Boot 3 Migration for Payment Gateway",
        "description": "Critical migration task for payment-gateway service. Must update Spring Boot version, fix deprecated APIs, and maintain backwards compatibility.",
        "project": "payment-gateway",
        "status": "In Review",
        "assignee": "senior-dev@company.com"
    },
    "BOOT-001": {
        "title": "Demo Migration Task",
        "description": "Sample Spring Boot migration task for demonstration purposes. This will migrate a test application from version 2.7 to 3.2.",
        "project": "demo-app",
        "status": "Open",
        "assignee": "demo@company.com"
    }
}


def fetch_jira_issue(state: AgentState) -> dict:
    """
    Fetches JIRA issue details (mocked).
    
    In a real implementation, this would:
    1. Connect to JIRA REST API
    2. Authenticate using API token
    3. Fetch issue details
    4. Parse and return relevant information
    
    Args:
        state: The current agent state
        
    Returns:
        Updated state with JIRA issue details
    """
    jira_id = state.get("jira_id", "")
    
    if not jira_id:
        print("No JIRA ID provided, skipping JIRA integration")
        return {
            "jira_title": "Manual Migration",
            "jira_description": "Direct migration without JIRA ticket"
        }
    
    print(f"Fetching JIRA issue: {jira_id}")
    
    # Validate JIRA ID format
    if not re.match(r'^[A-Z]+-\d+$', jira_id):
        print(f"ERROR: Invalid JIRA ID format: {jira_id}")
        return {
            "jira_title": "Invalid JIRA ID",
            "jira_description": f"Invalid JIRA ID format: {jira_id}",
            "build_status": "FAILED",
            "current_error": "Invalid JIRA ID format"
        }
    
    # Mock API call (in real implementation, use requests library)
    issue = MOCK_JIRA_ISSUES.get(jira_id)
    
    if not issue:
        print(f"WARNING: JIRA issue not found: {jira_id}")
        print("Available mock issues: " + ", ".join(MOCK_JIRA_ISSUES.keys()))
        
        # Create a default issue for unknown IDs
        issue = {
            "title": f"Spring Boot Migration - {jira_id}",
            "description": f"Migration task for JIRA issue {jira_id}",
            "project": "unknown-project",
            "status": "Open",
            "assignee": "unassigned"
        }
    
    print(f"JIRA Issue Retrieved:")
    print(f"   ID: {jira_id}")
    print(f"   Title: {issue['title']}")
    print(f"   Project: {issue['project']}")
    print(f"   Status: {issue['status']}")
    print(f"   Assignee: {issue['assignee']}")
    
    # Generate branch name from JIRA ID
    branch_name = f"feature/{jira_id.lower()}-spring-boot-3-migration"
    print(f"   Branch: {branch_name}")
    
    return {
        "jira_title": issue["title"],
        "jira_description": issue["description"],
        "branch_name": branch_name
    }


def mock_jira_api_call(jira_id: str) -> dict:
    """
    Simulates a JIRA REST API call.
    
    In production, this would be:
    ```python
    import requests
    
    def fetch_from_jira(jira_id: str) -> dict:
        url = f"https://your-company.atlassian.net/rest/api/3/issue/{jira_id}"
        headers = {
            "Authorization": f"Bearer {JIRA_API_TOKEN}",
            "Content-Type": "application/json"
        }
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        return response.json()
    ```
    
    Args:
        jira_id: JIRA issue ID
        
    Returns:
        Mock JIRA issue data
    """
    return MOCK_JIRA_ISSUES.get(jira_id, {
        "title": f"Issue {jira_id}",
        "description": f"Description for {jira_id}",
        "project": "default-project",
        "status": "Open",
        "assignee": "unassigned"
    })


def add_mock_jira_issue(jira_id: str, title: str, description: str, 
                        project: str = "default", status: str = "Open", 
                        assignee: str = "unassigned"):
    """
    Adds a mock JIRA issue to the database (for testing).
    
    Args:
        jira_id: JIRA issue ID
        title: Issue title
        description: Issue description
        project: Project name
        status: Issue status
        assignee: Assigned user
    """
    MOCK_JIRA_ISSUES[jira_id] = {
        "title": title,
        "description": description,
        "project": project,
        "status": status,
        "assignee": assignee
    }
    print(f"Added mock JIRA issue: {jira_id}")


def list_mock_jira_issues():
    """Lists all available mock JIRA issues."""
    print("\nAvailable Mock JIRA Issues:")
    print("=" * 60)
    for jira_id, issue in MOCK_JIRA_ISSUES.items():
        print(f"\n{jira_id}")
        print(f"   Title: {issue['title']}")
        print(f"   Project: {issue['project']}")
        print(f"   Status: {issue['status']}")
    print("=" * 60)