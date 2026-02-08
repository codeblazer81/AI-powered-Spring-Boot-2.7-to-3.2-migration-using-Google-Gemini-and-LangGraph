"""
Dependency Manager Node for Spring Boot Migration Agent.
Handles updating pom.xml for Spring Boot 2 to 3 migration.
"""
import os
import re
from state import AgentState


def update_pom(state: AgentState) -> dict:
    """
    Updates the pom.xml file to migrate from Spring Boot 2.7.x to 3.2.0
    and Java 11 to Java 17.
    
    Args:
        state: The current agent state
        
    Returns:
        Updated state with build_status set to "COMPILING"
    """
    pom_path = os.path.join(state["project_root"], "pom.xml")
    
    if not os.path.exists(pom_path):
        print(f"ERROR: pom.xml not found at {pom_path}")
        return {"build_status": "FAILED", "current_error": "pom.xml not found"}
    
    try:
        with open(pom_path, "r", encoding="utf-8") as file:
            content = file.read()
        
        print("Updating pom.xml dependencies...")
        
        # Update Spring Boot parent version from 2.7.x to 3.2.0
        parent_pattern = r"(<parent>.*?<version>)2\.7\.\d+(\</version>.*?</parent>)"
        content = re.sub(parent_pattern, r"\g<1>3.2.0\g<2>", content, flags=re.DOTALL)
        
        # Update Java version from 11 to 17
        java_pattern = r"(<java\.version>)11(\</java\.version>)"
        content = re.sub(java_pattern, r"\g<1>17\g<2>", content)
        
        # Also handle variations like <maven.compiler.source> and <maven.compiler.target>
        compiler_source_pattern = r"(<maven\.compiler\.source>)11(\</maven\.compiler\.source>)"
        content = re.sub(compiler_source_pattern, r"\g<1>17\g<2>", content)
        
        compiler_target_pattern = r"(<maven\.compiler\.target>)11(\</maven\.compiler\.target>)"
        content = re.sub(compiler_target_pattern, r"\g<1>17\g<2>", content)
        
        with open(pom_path, "w", encoding="utf-8") as file:
            file.write(content)
        
        print("Successfully updated pom.xml:")
        print("   - Spring Boot: 2.7.x -> 3.2.0")
        print("   - Java version: 11 -> 17")
        
        return {"build_status": "COMPILING"}
        
    except Exception as e:
        print(f"ERROR: Error updating pom.xml: {str(e)}")
        return {"build_status": "FAILED", "current_error": f"Failed to update pom.xml: {str(e)}"}