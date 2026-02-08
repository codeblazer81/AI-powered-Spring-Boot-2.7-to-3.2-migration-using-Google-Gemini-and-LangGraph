#!/usr/bin/env python3
"""
Spring Boot Migration Agent - Main Runner Script
This script orchestrates the complete migration workflow.
"""
import os
import sys
from pathlib import Path
import typer
from typing import Optional
from create_dummy_app import create_dummy_app
from agent import run_migration

app = typer.Typer(help="Spring Boot Migration Agent - Automatically migrate Spring Boot 2.7 to 3.2")


@app.command()
def migrate(
    project_path: str = typer.Argument(
        ...,
        help="Path to the Spring Boot project to migrate"
    ),
    jira_id: Optional[str] = typer.Option(
        None,
        "--jira-id",
        "-j",
        help="JIRA issue ID (e.g., BOOT-123)"
    ),
    create_pr: bool = typer.Option(
        True,
        "--create-pr/--no-pr",
        help="Create a pull request after migration"
    ),
    verbose: bool = typer.Option(
        True,
        "--verbose/--quiet",
        "-v/-q",
        help="Enable/disable verbose output"
    )
):
    """
    Migrate an existing Spring Boot project from 2.7 to 3.2.
    """
    project_path = os.path.abspath(project_path)
    
    if not os.path.exists(project_path):
        typer.echo(f"ERROR: Project path does not exist: {project_path}", err=True)
        raise typer.Exit(1)
    
    pom_path = os.path.join(project_path, "pom.xml")
    if not os.path.exists(pom_path):
        typer.echo(f"ERROR: No pom.xml found in {project_path}", err=True)
        typer.echo("This doesn't appear to be a Maven project.", err=True)
        raise typer.Exit(1)
    
    try:
        final_state = run_migration(project_path, jira_id=jira_id or "", verbose=verbose, create_pr=create_pr)
        
        if final_state.get("build_status") == "SUCCESS":
            typer.echo("Migration completed successfully!", color=typer.colors.GREEN)
            if final_state.get("pr_url"):
                typer.echo(f"PR: {final_state['pr_url']}", color=typer.colors.GREEN)
            raise typer.Exit(0)
        else:
            typer.echo("ERROR: Migration failed", err=True, color=typer.colors.RED)
            if final_state.get("current_error"):
                typer.echo(f"Error: {final_state['current_error']}", err=True)
            raise typer.Exit(1)
            
    except Exception as e:
        typer.echo(f"ERROR: Migration failed with error: {str(e)}", err=True, color=typer.colors.RED)
        raise typer.Exit(1)


@app.command()
def demo(
    jira_id: Optional[str] = typer.Option(
        "BOOT-001",
        "--jira-id",
        "-j",
        help="JIRA issue ID for demo (default: BOOT-001)"
    ),
    cleanup: bool = typer.Option(
        False,
        "--cleanup",
        help="Remove sample_app directory if it exists"
    ),
    verbose: bool = typer.Option(
        True,
        "--verbose/--quiet",
        "-v/-q",
        help="Enable/disable verbose output"
    )
):
    """
    Run a complete demo: create sample app and migrate it with JIRA integration.
    """
    sample_app_path = os.path.abspath("sample_app")
    
    # Cleanup if requested
    if cleanup and os.path.exists(sample_app_path):
        import shutil
        typer.echo("Cleaning up existing sample_app...")
        shutil.rmtree(sample_app_path)
    
    try:
        # Step 1: Create the dummy application
        typer.echo("=" * 60)
        typer.echo("SPRING BOOT MIGRATION AGENT - DEMO")
        typer.echo("=" * 60)
        
        if not os.path.exists(sample_app_path):
            typer.echo("\nStep 1: Creating dummy Spring Boot 2.7 application...")
            create_dummy_app(sample_app_path)
        else:
            typer.echo(f"\nUsing existing sample app at: {sample_app_path}")
        
        # Step 2: Run the migration
        typer.echo("\nStep 2: Running migration agent...")
        final_state = run_migration(sample_app_path, jira_id=jira_id, verbose=verbose, create_pr=True)
        
        # Step 3: Show results
        typer.echo("\n" + "=" * 60)
        typer.echo("DEMO RESULTS")
        typer.echo("=" * 60)
        
        if final_state.get("build_status") == "SUCCESS":
            typer.echo("DEMO SUCCESS: Migration completed!", color=typer.colors.GREEN)
            typer.echo("\nWhat was accomplished:")
            typer.echo("   • Spring Boot: 2.7.5 → 3.2.0")
            typer.echo("   • Java version: 11 → 17")
            typer.echo("   • Fixed javax.* → jakarta.* imports")
            typer.echo("   • Application compiles successfully")
            
            typer.echo(f"\nCheck the migrated code at: {sample_app_path}")
            typer.echo("\nTo run the migrated application:")
            typer.echo(f"   cd {sample_app_path}")
            typer.echo("   mvn spring-boot:run")
            
        else:
            typer.echo("ERROR: DEMO FAILED - Migration unsuccessful", err=True, color=typer.colors.RED)
            if final_state.get("current_error"):
                typer.echo(f"   Final error: {final_state['current_error']}", err=True)
            typer.echo(f"   Attempts made: {final_state.get('iterations', 0)}", err=True)
        
        typer.echo("=" * 60)
        
    except Exception as e:
        typer.echo(f"\nERROR: Demo failed with error: {str(e)}", err=True, color=typer.colors.RED)
        raise typer.Exit(1)


@app.command()
def list_jira_issues():
    """
    List all available mock JIRA issues for testing.
    """
    from nodes.jira_handler import list_mock_jira_issues
    list_mock_jira_issues()


@app.command()
def create_sample(
    path: str = typer.Option(
        "sample_app",
        "--path",
        "-p",
        help="Path where to create the sample application"
    )
):
    """
    Create a sample Spring Boot 2.7 application for testing.
    """
    try:
        sample_path = os.path.abspath(path)
        
        if os.path.exists(sample_path):
            typer.echo(f"WARNING: Directory {sample_path} already exists.")
            if not typer.confirm("Do you want to overwrite it?"):
                typer.echo("Operation cancelled.")
                raise typer.Exit(0)
        
        create_dummy_app(sample_path)
        typer.echo(f"Sample application created at: {sample_path}", color=typer.colors.GREEN)
        
    except Exception as e:
        typer.echo(f"ERROR: Failed to create sample application: {str(e)}", err=True, color=typer.colors.RED)
        raise typer.Exit(1)


@app.command()
def check_requirements():
    """
    Check if all system requirements are met.
    """
    typer.echo("Checking system requirements...")
    
    issues = []
    
    # Check Java
    java_version = check_java()
    if java_version:
        typer.echo(f"Java: {java_version}", color=typer.colors.GREEN)
    else:
        typer.echo("ERROR: Java - Not found or not accessible", color=typer.colors.RED)
        issues.append("Java not found. Please install Java 17 or later.")
    
    # Check Maven
    maven_version = check_maven()
    if maven_version:
        typer.echo(f"Maven: {maven_version}", color=typer.colors.GREEN)
    else:
        typer.echo("ERROR: Maven - Not found or not accessible", color=typer.colors.RED)
        issues.append("Maven not found. Please install Apache Maven 3.6 or later.")
    
    # Check Python packages
    missing_packages = check_python_packages()
    if not missing_packages:
        typer.echo("Python packages: All required packages installed", color=typer.colors.GREEN)
    else:
        typer.echo(f"ERROR: Missing Python packages: {', '.join(missing_packages)}", color=typer.colors.RED)
        issues.append(f"Missing packages: {', '.join(missing_packages)}. Run: pip install -r requirements.txt")
    
    # Check environment variables
    env_issues = check_environment()
    if not env_issues:
        typer.echo("Environment: All required variables set", color=typer.colors.GREEN)
    else:
        for issue in env_issues:
            typer.echo(f"WARNING: {issue}", color=typer.colors.YELLOW)
        issues.extend(env_issues)
    
    if issues:
        typer.echo("\nERROR: Issues found:", color=typer.colors.RED)
        for i, issue in enumerate(issues, 1):
            typer.echo(f"   {i}. {issue}")
        typer.echo("\nPlease resolve these issues before running the migration agent.")
        raise typer.Exit(1)
    else:
        typer.echo("\nAll requirements met! Ready to run migrations.", color=typer.colors.GREEN)


def check_java():
    """Check if Java is available and return version."""
    try:
        import subprocess
        result = subprocess.run(["java", "-version"], capture_output=True, text=True)
        if result.returncode == 0:
            # Java version is usually in stderr
            version_output = result.stderr.split('\n')[0]
            return version_output.strip()
    except:
        pass
    return None


def check_maven():
    """Check if Maven is available and return version."""
    try:
        import subprocess
        result = subprocess.run(["mvn", "-version"], capture_output=True, text=True)
        if result.returncode == 0:
            version_line = result.stdout.split('\n')[0]
            return version_line.strip()
    except:
        pass
    return None


def check_python_packages():
    """Check for missing Python packages."""
    required_packages = ["langgraph", "langchain_google_genai", "langchain_core", "typer"]
    missing = []
    
    for package in required_packages:
        try:
            __import__(package)
        except ImportError:
            missing.append(package)
    
    return missing


def check_environment():
    """Check environment variables."""
    issues = []
    
    # Gemini API key is hardcoded in fixer.py, so no environment check needed
    # if not os.getenv("GOOGLE_API_KEY"):
    #     issues.append("GOOGLE_API_KEY not set. This is required for Google Gemini.")
    
    return issues


if __name__ == "__main__":
    app()