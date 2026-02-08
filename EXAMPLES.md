# Usage Examples - Spring Boot Migration Agent

## 📚 Complete Usage Guide with Examples

This document provides detailed examples for all use cases of the Spring Boot Migration Agent.

---

## 🚀 Quick Start Examples

### Example 1: First Time Setup

```bash
# Clone/navigate to the project
cd spring-boot-migration-agent

# Run automated setup
./setup.sh

# Expected output:
# 🚀 Spring Boot Migration Agent - Setup
# =======================================
# 📍 Checking Python version...
# Python 3.10.0
# 📦 Installing Python dependencies...
# Successfully installed langgraph-0.0.40 langchain-anthropic-0.1.0 ...
# ☕ Checking Java installation...
# ✅ Java found
# 🔧 Checking Maven installation...
# ✅ Maven found
# ✅ Setup complete!
```

### Example 2: Set API Key

```bash
# Option 1: Export in terminal (temporary)
export ANTHROPIC_API_KEY="sk-ant-api03-..."

# Option 2: Add to shell profile (permanent)
echo 'export ANTHROPIC_API_KEY="sk-ant-api03-..."' >> ~/.zshrc
source ~/.zshrc

# Option 3: Create .env file
cp .env.example .env
# Edit .env and add your key
echo 'ANTHROPIC_API_KEY="sk-ant-api03-..."' > .env

# Verify
echo $ANTHROPIC_API_KEY
```

---

## 🎬 Demo Scenarios

### Example 3: Basic Demo

```bash
python run_agent.py demo
```

**Expected Output:**
```
🎬 SPRING BOOT MIGRATION AGENT - DEMO
==================================================

📦 Step 1: Creating dummy Spring Boot 2.7 application...
🏗️  Creating dummy Spring Boot 2.7 application...
✅ Dummy Spring Boot 2.7 application created in: sample_app
📋 Created files:
   - pom.xml (Spring Boot 2.7.5, Java 11)
   - DemoApplication.java (Main application)
   - DemoController.java (REST controller with javax imports)
   ...

🚀 Step 2: Running migration agent...
🚀 Starting Spring Boot Migration Agent
==================================================
📁 Project: /path/to/sample_app
🎯 Target: Spring Boot 2.7.x → 3.2.0
☕ Java: 11 → 17
==================================================

🔄 Updating pom.xml dependencies...
✅ Successfully updated pom.xml:
   - Spring Boot: 2.7.x → 3.2.0
   - Java version: 11 → 17

🔨 Running Maven clean compile...
Maven exit code: 1
❌ Maven compilation failed
📍 Found error in file: src/main/java/com/example/DemoController.java
🔍 Error message: Line 3: package javax.persistence does not exist

🤖 Attempting to fix code (attempt 1/5)...
📁 File: src/main/java/com/example/DemoController.java
🔍 Error: Line 3: package javax.persistence does not exist
🔄 Sending code to Claude for fixing...
✅ Code has been updated by Claude
🔄 Proceeding to compilation...

🔨 Running Maven clean compile...
Maven exit code: 0
✅ Maven compilation successful!

==================================================
✅ MIGRATION COMPLETED SUCCESSFULLY!
🎉 Your Spring Boot application has been migrated to version 3.2
☕ Java version updated to 17
==================================================
```

### Example 4: Demo with Cleanup

```bash
# Remove existing sample_app and start fresh
python run_agent.py demo --cleanup
```

### Example 5: Quiet Demo

```bash
# Run demo with minimal output
python run_agent.py demo --quiet
```

---

## 🏗️ Custom Sample App Creation

### Example 6: Create Default Sample

```bash
python run_agent.py create-sample
```

**Result:** Creates `sample_app/` directory with a broken Spring Boot 2.7 application.

### Example 7: Create in Custom Location

```bash
# Create sample app in custom directory
python run_agent.py create-sample --path ./my-test-app

# Verify creation
ls -la my-test-app/
# Output:
# pom.xml
# src/
#   main/
#     java/
#       com/
#         example/
#           DemoApplication.java
#           DemoController.java
#           UserService.java
```

---

## 🔄 Migrating Real Projects

### Example 8: Migrate Existing Project

```bash
# Clone a Spring Boot 2.7 project
git clone https://github.com/example/my-spring-boot-app.git
cd ..

# Run migration
python run_agent.py migrate ./my-spring-boot-app
```

### Example 9: Migrate with Verbose Output

```bash
# See detailed step-by-step progress
python run_agent.py migrate ./my-project --verbose
```

### Example 10: Migrate in Quiet Mode

```bash
# Minimal output, good for CI/CD
python run_agent.py migrate ./my-project --quiet
```

**Output (quiet mode):**
```
✅ Migration completed successfully!
```

### Example 11: Migrate with Git Tracking

```bash
# Initialize git to track changes
cd my-project
git init
git add .
git commit -m "Before migration"

# Run migration
cd ..
python run_agent.py migrate ./my-project

# Review changes
cd my-project
git diff HEAD
git diff HEAD pom.xml
git diff HEAD src/main/java/com/example/DemoController.java
```

---

## 🔍 System Verification

### Example 12: Check Requirements

```bash
python run_agent.py check-requirements
```

**Successful Output:**
```
🔍 Checking system requirements...
☕ Java: openjdk version "17.0.1" 2021-10-19
🔧 Maven: Apache Maven 3.8.4
🐍 Python packages: All required packages installed
🔑 Environment: All required variables set

✅ All requirements met! Ready to run migrations.
```

**Output with Issues:**
```
🔍 Checking system requirements...
☕ Java: openjdk version "17.0.1" 2021-10-19
🔧 Maven: Apache Maven 3.8.4
🐍 Python packages: All required packages installed
⚠️  ANTHROPIC_API_KEY not set. This is required for Claude 3.5 Sonnet.

❌ Issues found:
   1. ANTHROPIC_API_KEY not set. This is required for Claude 3.5 Sonnet.

Please resolve these issues before running the migration agent.
```

---

## 🧪 Testing Scenarios

### Example 13: Test with Different Project Structures

```bash
# Test with minimal project
python run_agent.py create-sample --path ./minimal-app
python run_agent.py migrate ./minimal-app

# Test with complex project
git clone https://github.com/example/large-spring-app.git
python run_agent.py migrate ./large-spring-app
```

### Example 14: Test Migration Rollback

```bash
# Before migration, create backup
cp -r my-project my-project-backup

# Run migration
python run_agent.py migrate ./my-project

# If issues occur, rollback
rm -rf my-project
mv my-project-backup my-project
```

---

## 💻 Integration Examples

### Example 15: Use as Python Module

```python
# custom_migration.py
from agent import run_migration

# Run programmatically
project_path = "/path/to/spring-boot-project"
final_state = run_migration(project_path, verbose=True)

if final_state["build_status"] == "SUCCESS":
    print("Migration successful!")
else:
    print(f"Migration failed: {final_state.get('current_error')}")
```

```bash
python custom_migration.py
```

### Example 16: Batch Migration Script

```bash
#!/bin/bash
# batch_migrate.sh - Migrate multiple projects

PROJECTS=(
    "/path/to/project1"
    "/path/to/project2"
    "/path/to/project3"
)

for project in "${PROJECTS[@]}"; do
    echo "Migrating $project..."
    python run_agent.py migrate "$project" --quiet
    
    if [ $? -eq 0 ]; then
        echo "✅ $project migrated successfully"
    else
        echo "❌ $project migration failed"
    fi
done
```

### Example 17: CI/CD Integration (GitHub Actions)

```yaml
# .github/workflows/spring-boot-migration.yml
name: Spring Boot Migration

on:
  workflow_dispatch:
    inputs:
      project_path:
        description: 'Path to Spring Boot project'
        required: true

jobs:
  migrate:
    runs-on: ubuntu-latest
    
    steps:
    - uses: actions/checkout@v3
    
    - name: Set up Python
      uses: actions/setup-python@v4
      with:
        python-version: '3.10'
    
    - name: Set up Java
      uses: actions/setup-java@v3
      with:
        distribution: 'temurin'
        java-version: '17'
    
    - name: Install dependencies
      run: |
        pip install -r requirements.txt
    
    - name: Run migration
      env:
        ANTHROPIC_API_KEY: ${{ secrets.ANTHROPIC_API_KEY }}
      run: |
        python run_agent.py migrate ${{ github.event.inputs.project_path }}
    
    - name: Commit changes
      run: |
        git config --local user.email "action@github.com"
        git config --local user.name "GitHub Action"
        git add .
        git commit -m "Migrate to Spring Boot 3.2"
        git push
```

---

## 🐛 Troubleshooting Examples

### Example 18: Debug Mode

```python
# debug_migration.py
import logging
from agent import run_migration

# Enable debug logging
logging.basicConfig(level=logging.DEBUG)

# Run with debugging
final_state = run_migration("./my-project", verbose=True)
```

### Example 19: Manual File Inspection

```bash
# After migration, inspect changes
python run_agent.py migrate ./my-project

# Check pom.xml changes
cat my-project/pom.xml | grep -A 2 "parent"
cat my-project/pom.xml | grep "java.version"

# Check import changes
grep -r "import jakarta" my-project/src/
grep -r "import javax" my-project/src/
```

### Example 20: Test Compilation Manually

```bash
# After migration, test manually
cd my-project

# Clean compile
mvn clean compile

# Run tests
mvn test

# Package
mvn package

# Run application
mvn spring-boot:run
```

---

## 🔄 Advanced Usage

### Example 21: Multiple Iterations

```bash
# First pass - fix imports
python run_agent.py migrate ./project1

# Verify
cd project1 && mvn compile && cd ..

# If still issues, run again (uses updated code)
python run_agent.py migrate ./project1
```

### Example 22: Selective File Migration

```python
# selective_fix.py
from nodes.fixer import fix_code
from state import AgentState

# Manually fix specific file
state = {
    "project_root": "./my-project",
    "build_status": "FAILED",
    "current_error": "package javax.persistence does not exist",
    "failed_file": "./my-project/src/main/java/com/example/User.java",
    "iterations": 0
}

result = fix_code(state)
print(result)
```

### Example 23: Custom Agent Configuration

```python
# custom_agent.py
from langgraph.graph import StateGraph, END
from state import AgentState
from nodes.dependency_manager import update_pom
from nodes.compiler import run_maven
from nodes.fixer import fix_code

# Create custom workflow with modified logic
workflow = StateGraph(AgentState)
workflow.add_node("dependency_manager", update_pom)
workflow.add_node("compiler", run_maven)
workflow.add_node("fixer", fix_code)

workflow.set_entry_point("dependency_manager")
workflow.add_edge("dependency_manager", "compiler")

# Custom routing with 10 iterations instead of 5
def custom_router(state):
    if state["build_status"] == "SUCCESS":
        return "end"
    if state["iterations"] >= 10:  # Changed from 5
        return "end"
    return "fix"

workflow.add_conditional_edges(
    "compiler",
    custom_router,
    {"fix": "fixer", "end": END}
)

workflow.add_edge("fixer", "compiler")

# Compile and run
agent = workflow.compile()
final_state = agent.invoke({
    "project_root": "./my-project",
    "build_status": "PENDING",
    "current_error": "",
    "failed_file": "",
    "iterations": 0
})
```

---

## 📊 Output Examples

### Example 24: Successful Migration Output

```
🚀 Starting Spring Boot Migration Agent
==================================================
📁 Project: /Users/dev/my-spring-app
🎯 Target: Spring Boot 2.7.x → 3.2.0
☕ Java: 11 → 17
==================================================

🔄 Running migration workflow...

📋 Step: dependency_manager
   Status: COMPILING

📋 Step: compiler
❌ Maven compilation failed
📍 Found error in file: src/main/java/com/example/DemoController.java
🔍 Error message: Line 3: package javax.persistence does not exist
   Status: FAILED
   Error: Line 3: package javax.persistence does not exist
   File: src/main/java/com/example/DemoController.java

📋 Step: fixer
🤖 Attempting to fix code (attempt 1/5)...
📁 File: src/main/java/com/example/DemoController.java
🔍 Error: Line 3: package javax.persistence does not exist
🔄 Sending code to Claude for fixing...
✅ Code has been updated by Claude
   Status: COMPILING
   Iteration: 1

📋 Step: compiler
🔨 Running Maven clean compile...
Maven exit code: 0
✅ Maven compilation successful!
   Status: SUCCESS

==================================================
✅ MIGRATION COMPLETED SUCCESSFULLY!
🎉 Your Spring Boot application has been migrated to version 3.2
☕ Java version updated to 17
==================================================
```

### Example 25: Failed Migration Output

```
🚀 Starting Spring Boot Migration Agent
==================================================
📁 Project: /Users/dev/complex-app
🎯 Target: Spring Boot 2.7.x → 3.2.0
☕ Java: 11 → 17
==================================================

[... multiple fix attempts ...]

📋 Step: fixer
🤖 Attempting to fix code (attempt 5/5)...
❌ Maximum iterations reached. Stopping.

==================================================
❌ MIGRATION FAILED
💥 Final error: Custom security configuration incompatible with Spring Boot 3
🔄 Attempted 5 fixes
==================================================
```

---

## 🎓 Learning Examples

### Example 26: Inspect Agent State

```python
# inspect_state.py
from agent import create_migration_agent

agent = create_migration_agent()

# Show graph structure
print("Agent Nodes:", agent.nodes)
print("Agent Edges:", agent.edges)

# Run and inspect state changes
initial_state = {
    "project_root": "./sample_app",
    "build_status": "PENDING",
    "current_error": "",
    "failed_file": "",
    "iterations": 0
}

for step in agent.stream(initial_state):
    print(f"\nStep: {list(step.keys())[0]}")
    print(f"State: {step}")
```

---

## 📝 Summary

This guide covers:
- ✅ Initial setup and configuration
- ✅ Demo scenarios
- ✅ Creating test applications
- ✅ Migrating real projects
- ✅ System verification
- ✅ Testing approaches
- ✅ CI/CD integration
- ✅ Troubleshooting techniques
- ✅ Advanced customization
- ✅ Output interpretation

For more information, see:
- [QUICKSTART.md](QUICKSTART.md) - Quick start guide
- [README.md](README.md) - Full documentation
- [ARCHITECTURE.md](ARCHITECTURE.md) - Technical architecture
- [PROJECT_OVERVIEW.md](PROJECT_OVERVIEW.md) - Project structure

---

**Last Updated**: February 8, 2026