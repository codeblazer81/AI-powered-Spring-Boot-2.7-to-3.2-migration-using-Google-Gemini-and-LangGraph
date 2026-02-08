"""
Main Agent Implementation for Spring Boot Migration.
Uses LangGraph to orchestrate the migration workflow.
"""
import os
from typing import Literal
from langgraph.graph import StateGraph, END
from state import AgentState
from nodes.dependency_manager import update_pom
from nodes.compiler import run_maven
from nodes.fixer import fix_code
from nodes.jira_handler import fetch_jira_issue
from nodes.git_handler import initialize_git_branch, commit_changes, create_pull_request


def create_migration_agent(use_jira: bool = True, create_pr: bool = True):
    """
    Creates and returns the Spring Boot migration agent workflow.
    
    Args:
        use_jira: Whether to fetch JIRA issue details
        create_pr: Whether to create a pull request after migration
    
    Returns:
        Compiled LangGraph StateGraph
    """
    # Create the state graph
    workflow = StateGraph(AgentState)
    
    # Add nodes
    if use_jira:
        workflow.add_node("jira_handler", fetch_jira_issue)
        workflow.add_node("git_init", initialize_git_branch)
    
    workflow.add_node("dependency_manager", update_pom)
    workflow.add_node("compiler", run_maven)
    workflow.add_node("fixer", fix_code)
    
    if create_pr:
        workflow.add_node("git_commit", commit_changes)
        workflow.add_node("create_pr", create_pull_request)
    
    # Set entry point
    if use_jira:
        workflow.set_entry_point("jira_handler")
        workflow.add_edge("jira_handler", "git_init")
        workflow.add_edge("git_init", "dependency_manager")
    else:
        workflow.set_entry_point("dependency_manager")
    
    # Add edges
    workflow.add_edge("dependency_manager", "compiler")
    
    # Add conditional edge for compiler results
    workflow.add_conditional_edges(
        "compiler",
        should_continue_compilation,
        {
            "fix": "fixer",
            "finalize": "git_commit" if create_pr else END,
            "end": END
        }
    )
    
    # Add edge from fixer back to compiler
    workflow.add_edge("fixer", "compiler")
    
    # Add PR creation flow
    if create_pr:
        workflow.add_edge("git_commit", "create_pr")
        workflow.add_edge("create_pr", END)
    
    # Compile the graph
    return workflow.compile()


def should_continue_compilation(state: AgentState) -> Literal["fix", "finalize", "end"]:
    """
    Determines the next step based on compilation results.
    
    Args:
        state: Current agent state
        
    Returns:
        "fix" if compilation failed and we should attempt to fix,
        "finalize" if compilation succeeded and we should create PR,
        "end" otherwise
    """
    build_status = state.get("build_status", "PENDING")
    iterations = state.get("iterations", 0)
    
    print(f"Build status: {build_status}, Iterations: {iterations}")
    
    if build_status == "SUCCESS":
        print("Migration completed successfully!")
        # Check if we should create PR
        if state.get("jira_id") or state.get("branch_name"):
            return "finalize"
        return "end"
    
    if build_status == "FAILED":
        if iterations >= 5:
            print("ERROR: Maximum iterations reached. Migration failed.")
            print(f"Final error: {state.get('current_error', 'Unknown error')}")
            return "end"
        
        failed_file = state.get("failed_file", "")
        if failed_file and os.path.exists(failed_file):
            print(f"Attempting to fix compilation error in {failed_file}")
            return "fix"
        else:
            print("ERROR: No fixable file found or file doesn't exist.")
            return "end"
    
    # Default to end for any other status
    return "end"


def run_migration(project_root: str, jira_id: str = "", verbose: bool = True, create_pr: bool = True):
    """
    Run the Spring Boot migration on a given project.
    
    Args:
        project_root: Path to the Spring Boot project
        jira_id: Optional JIRA issue ID
        verbose: Whether to print detailed output
        create_pr: Whether to create a pull request after migration
        
    Returns:
        Final agent state
    """
    if not os.path.exists(project_root):
        raise ValueError(f"Project root does not exist: {project_root}")
    
    print("Starting Spring Boot Migration Agent")
    print("=" * 50)
    print(f"Project: {project_root}")
    if jira_id:
        print(f"JIRA Issue: {jira_id}")
    print(f"Target: Spring Boot 2.7.x -> 3.2.0")
    print(f"Java: 11 -> 17")
    if create_pr:
        print(f"PR Creation: Enabled")
    print("=" * 50)
    
    # Create the agent
    use_jira = bool(jira_id)
    agent = create_migration_agent(use_jira=use_jira, create_pr=create_pr)
    
    # Initial state
    initial_state: AgentState = {
        "project_root": project_root,
        "build_status": "PENDING",
        "current_error": "",
        "failed_file": "",
        "iterations": 0,
        "jira_id": jira_id,
        "jira_title": "",
        "jira_description": "",
        "branch_name": "",
        "pr_url": "",
        "pr_number": 0
    }
    
    try:
        # Run the agent
        if verbose:
            print("\nRunning migration workflow...")
            
        final_state = None
        for step in agent.stream(initial_state):
            if verbose:
                print(f"\nStep: {list(step.keys())[0]}")
                
            final_state = step
            
            # Print current state if verbose
            if verbose and len(step) > 0:
                state_data = list(step.values())[0]
                if isinstance(state_data, dict):
                    status = state_data.get("build_status", "UNKNOWN")
                    print(f"   Status: {status}")
                    
                    if state_data.get("current_error"):
                        print(f"   Error: {state_data['current_error']}")
                    if state_data.get("failed_file"):
                        print(f"   File: {state_data['failed_file']}")
                    if state_data.get("iterations"):
                        print(f"   Iteration: {state_data['iterations']}")
        
        # Extract final state
        if final_state and len(final_state) > 0:
            result_state = list(final_state.values())[0]
            print("\n" + "=" * 50)
            
            if result_state.get("build_status") == "SUCCESS":
                print("SUCCESS: MIGRATION COMPLETED")
                print("Your Spring Boot application has been migrated to version 3.2")
                print("Java version updated to 17")
                
                # Print PR information if created
                if result_state.get("pr_url"):
                    print(f"\nPull Request Created:")
                    print(f"   URL: {result_state['pr_url']}")
                    print(f"   Number: #{result_state.get('pr_number', 'N/A')}")
                    if result_state.get("branch_name"):
                        print(f"   Branch: {result_state['branch_name']}")
            else:
                print("ERROR: MIGRATION FAILED")
                if result_state.get("current_error"):
                    print(f"Final error: {result_state['current_error']}")
                print(f"Attempted {result_state.get('iterations', 0)} fixes")
            
            print("=" * 50)
            return result_state
        else:
            print("ERROR: No final state received from agent")
            return initial_state
            
    except Exception as e:
        print(f"\nERROR: Agent execution failed: {str(e)}")
        print("=" * 50)
        raise


if __name__ == "__main__":
    # Example usage
    import sys
    
    if len(sys.argv) > 1:
        project_path = sys.argv[1]
        run_migration(project_path)
    else:
        print("Usage: python agent.py <project_root>")
        print("Example: python agent.py ./sample_app")