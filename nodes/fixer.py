"""
Fixer Node for Spring Boot Migration Agent.
Uses Google Gemini to fix Java code issues during Spring Boot 2 to 3 migration.
"""
import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage
from state import AgentState

# Load environment variables
load_dotenv()


def fix_code(state: AgentState) -> dict:
    """
    Uses Google Gemini to fix Java code compilation errors.
    
    Args:
        state: The current agent state
        
    Returns:
        Updated state with incremented iterations and build_status set to "COMPILING"
    """
    failed_file = state["failed_file"]
    current_error = state["current_error"]
    iterations = state.get("iterations", 0) + 1
    
    print(f"Attempting to fix code (attempt {iterations}/5)...")
    print(f"File: {failed_file}")
    print(f"Error: {current_error}")
    
    if iterations > 5:
        print("ERROR: Maximum iterations reached. Stopping.")
        return {"build_status": "FAILED", "iterations": iterations}
    
    if not os.path.exists(failed_file):
        print(f"ERROR: Failed file not found: {failed_file}")
        return {"build_status": "FAILED", "iterations": iterations}
    
    try:
        # Read the current file content
        with open(failed_file, "r", encoding="utf-8") as file:
            file_content = file.read()
        
        # Initialize Google Gemini
        api_key = os.getenv("GOOGLE_API_KEY")
        if not api_key:
            raise ValueError("GOOGLE_API_KEY environment variable not set. Please set it in .env file or export it.")
        
        llm = ChatGoogleGenerativeAI(
            model="gemini-pro",
            temperature=0.1,
            google_api_key=api_key
        )
        
        # Create the prompt for fixing the code
        prompt = create_fix_prompt(current_error, file_content, failed_file)
        
        print("Sending code to Gemini for fixing...")
        
        # Get the fixed code from Gemini
        message = HumanMessage(content=prompt)
        response = llm.invoke([message])
        
        fixed_code = response.content.strip()
        
        # Remove any markdown code blocks if present
        if fixed_code.startswith("```java"):
            fixed_code = fixed_code[7:]  # Remove ```java
        elif fixed_code.startswith("```"):
            fixed_code = fixed_code[3:]   # Remove ```
        
        if fixed_code.endswith("```"):
            fixed_code = fixed_code[:-3]  # Remove closing ```
        
        # Write the fixed code back to the file
        with open(failed_file, "w", encoding="utf-8") as file:
            file.write(fixed_code)
        
        print("Code has been updated by Gemini")
        print("Proceeding to compilation...")
        
        return {
            "build_status": "COMPILING",
            "iterations": iterations
        }
        
    except Exception as e:
        print(f"ERROR: Error fixing code: {str(e)}")
        return {
            "build_status": "FAILED",
            "current_error": f"Code fix error: {str(e)}",
            "iterations": iterations
        }


def create_fix_prompt(error: str, file_content: str, file_path: str) -> str:
    """
    Create a prompt for Claude to fix Java code issues.
    
    Args:
        error: The compilation error message
        file_content: The current content of the Java file
        file_path: Path to the file being fixed
        
    Returns:
        Formatted prompt for Claude
    """
    return f"""You are a Java Expert specializing in migrating Spring Boot applications from version 2.7 to 3.2.

MIGRATION CONTEXT:
- Spring Boot 2.7 → 3.2 migration
- Java 11 → Java 17 migration
- Key changes: javax.* → jakarta.* package imports

CURRENT ERROR:
{error}

FILE PATH:
{file_path}

CURRENT FILE CONTENT:
```java
{file_content}
```

INSTRUCTIONS:
1. Fix the compilation error shown above
2. Update any javax.* imports to jakarta.* (e.g., javax.persistence → jakarta.persistence, javax.servlet → jakarta.servlet)
3. Fix any deprecated code patterns for Spring Boot 3
4. Ensure all imports are correct and up-to-date
5. Maintain the exact same functionality and class structure
6. Return ONLY the complete, fixed Java file content (no explanations, no markdown)

COMMON FIXES NEEDED:
- javax.persistence.* → jakarta.persistence.*
- javax.servlet.* → jakarta.servlet.*
- javax.validation.* → jakarta.validation.*
- Update any deprecated Spring Security configurations
- Fix any configuration property changes

Return the complete fixed Java file:"""