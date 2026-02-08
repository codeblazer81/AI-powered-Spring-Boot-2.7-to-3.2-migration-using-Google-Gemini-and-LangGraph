"""
Compiler Node for Spring Boot Migration Agent.
Runs Maven commands and parses compilation errors.
"""
import subprocess
import os
import re
from state import AgentState


def run_maven(state: AgentState) -> dict:
    """
    Runs Maven clean compile and processes the results.
    
    Args:
        state: The current agent state
        
    Returns:
        Updated state with build_status and error information
    """
    project_root = state["project_root"]
    
    if not os.path.exists(project_root):
        print(f"ERROR: Project root not found: {project_root}")
        return {"build_status": "FAILED", "current_error": "Project root not found"}
    
    print(f"Running Maven clean compile in {project_root}...")
    
    try:
        # Run Maven clean compile
        result = subprocess.run(
            ["mvn", "clean", "compile"],
            cwd=project_root,
            capture_output=True,
            text=True,
            timeout=300  # 5 minute timeout
        )
        
        print(f"Maven exit code: {result.returncode}")
        
        if result.returncode == 0:
            print("Maven compilation successful!")
            return {"build_status": "SUCCESS"}
        else:
            print("Maven compilation failed")
            print("STDOUT:", result.stdout)
            print("STDERR:", result.stderr)
            
            # Parse errors from Maven output
            error_info = parse_maven_errors(result.stdout + "\n" + result.stderr, project_root)
            
            if error_info:
                print(f"Found error in file: {error_info['failed_file']}")
                print(f"Error message: {error_info['current_error']}")
                return {
                    "build_status": "FAILED",
                    "current_error": error_info["current_error"],
                    "failed_file": error_info["failed_file"]
                }
            else:
                return {
                    "build_status": "FAILED",
                    "current_error": "Maven compilation failed but no specific error file found",
                    "failed_file": ""
                }
                
    except subprocess.TimeoutExpired:
        print("ERROR: Maven command timed out")
        return {"build_status": "FAILED", "current_error": "Maven command timed out"}
    except Exception as e:
        print(f"ERROR: Error running Maven: {str(e)}")
        return {"build_status": "FAILED", "current_error": f"Maven execution error: {str(e)}"}


def parse_maven_errors(output: str, project_root: str) -> dict:
    """
    Parse Maven output to extract error information.
    
    Args:
        output: Combined stdout and stderr from Maven
        project_root: Root directory of the project
        
    Returns:
        Dictionary with current_error and failed_file, or None if no errors found
    """
    lines = output.split('\n')
    
    for i, line in enumerate(lines):
        if '[ERROR]' in line and '.java' in line:
            # Look for compilation errors with file paths
            # Format: [ERROR] /path/to/file.java:[line,column] error message
            error_match = re.search(r'\[ERROR\]\s+(.+\.java):\[(\d+),(\d+)\]\s+(.+)', line)
            if error_match:
                file_path = error_match.group(1)
                line_num = error_match.group(2)
                col_num = error_match.group(3)
                error_msg = error_match.group(4)
                
                # Convert absolute path to relative path if needed
                if file_path.startswith('/') and project_root in file_path:
                    file_path = os.path.relpath(file_path, project_root)
                elif not file_path.startswith('/'):
                    file_path = os.path.join(project_root, file_path)
                
                return {
                    "current_error": f"Line {line_num}: {error_msg}",
                    "failed_file": file_path
                }
            
            # Alternative format: [ERROR] /path/to/file.java: error message
            error_match = re.search(r'\[ERROR\]\s+(.+\.java):\s*(.+)', line)
            if error_match:
                file_path = error_match.group(1)
                error_msg = error_match.group(2)
                
                if file_path.startswith('/') and project_root in file_path:
                    file_path = os.path.relpath(file_path, project_root)
                elif not file_path.startswith('/'):
                    file_path = os.path.join(project_root, file_path)
                
                return {
                    "current_error": error_msg,
                    "failed_file": file_path
                }
    
    # Look for package/import errors
    for line in lines:
        if '[ERROR]' in line and ('package' in line.lower() or 'import' in line.lower()):
            # Try to extract file information from surrounding context
            if 'java' in line:
                java_match = re.search(r'(\S+\.java)', line)
                if java_match:
                    file_path = java_match.group(1)
                    if not file_path.startswith('/'):
                        file_path = os.path.join(project_root, file_path)
                    
                    return {
                        "current_error": line.replace('[ERROR]', '').strip(),
                        "failed_file": file_path
                    }
    
    return None