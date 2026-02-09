# Quick Start Guide - Spring Boot Migration Agent

## Get Started in 3 Steps

### Step 1: Install Dependencies
```bash
cd spring-boot-migration-agent
pip install -r requirements.txt
```

### Step 2: Set Up API Key
```bash
# Set your Google Gemini API key
export GOOGLE_API_KEY="your-google-api-key-here"

# Or create a .env file
cp .env.example .env
# Edit .env and add your API key
```

### Step 3: Run the Demo
```bash
# Run the complete demo (creates sample app and migrates it with JIRA)
python run_agent.py demo

# Or use a specific JIRA ID
python run_agent.py demo --jira-id BOOT-456
```

## CLI Commands

### List JIRA Issues
```bash
# View all available mock JIRA issues
python run_agent.py list-jira-issues
```

### Check System Requirements
```bash
python run_agent.py check-requirements
```
Verifies that Java, Maven, and all Python dependencies are installed.

### Run Demo Migration
```bash
# Complete demo with sample app creation
python run_agent.py demo

# Clean up and recreate sample app
python run_agent.py demo --cleanup
```

### Create Sample Application
```bash
# Create in default location (sample_app/)
python run_agent.py create-sample

# Create in custom location
python run_agent.py create-sample --path ./my-test-app
```

### Migrate Existing Project
```bash
# Migrate with verbose output (default)
python run_agent.py migrate /path/to/your/spring-boot-project

# With JIRA integration
python run_agent.py migrate /path/to/your/project --jira-id BOOT-123

# Without PR creation
python run_agent.py migrate /path/to/your/project --no-pr

# Migrate in quiet mode
python run_agent.py migrate /path/to/your/spring-boot-project --quiet
```

## What Gets Migrated

The agent automatically handles:

1. **JIRA Integration**
   - Fetches issue details
   - Links migration to ticket

2. **pom.xml Updates**
   - Spring Boot: 2.7.x → 3.2.0
   - Java version: 11 → 17

3. **Java Code Fixes**
   - javax.persistence.* → jakarta.persistence.*
   - javax.servlet.* → jakarta.servlet.*
   - javax.validation.* → jakarta.validation.*

4. **Git Workflow**
   - Creates feature branch
   - Commits all changes
   - Creates pull request

5. **Compilation Verification**
   - Runs Maven clean compile
   - Iteratively fixes errors (up to 5 attempts)

## Expected Output

```
Starting Spring Boot Migration Agent
==================================================
Project: /path/to/your/project
JIRA Issue: BOOT-123
Target: Spring Boot 2.7.x → 3.2.0
Java: 11 → 17
PR Creation: Enabled
==================================================

Fetching JIRA issue: BOOT-123
JIRA Issue Retrieved:
   ID: BOOT-123
   Title: Migrate Customer Service to Spring Boot 3.2
   Project: customer-service
   Status: In Progress
   Branch: feature/boot-123-spring-boot-3-migration

Initializing Git branch: feature/boot-123-spring-boot-3-migration
Creating new branch: feature/boot-123-spring-boot-3-migration
Branch ready: feature/boot-123-spring-boot-3-migration

Updating pom.xml dependencies...
Successfully updated pom.xml:
   - Spring Boot: 2.7.x → 3.2.0
   - Java version: 11 → 17

Running Maven clean compile...
ERROR: Maven compilation failed
Found error in file: src/main/java/com/example/DemoController.java

Attempting to fix code (attempt 1/5)...
Sending code to Claude for fixing...
Code has been updated by Claude

Running Maven clean compile...
Maven compilation successful!

Committing migration changes...
Changes committed successfully
   Commit: a1b2c3d4

Creating Pull Request...
Pull Request Created (Mock):
   Title: [BOOT-123] Migrate Customer Service to Spring Boot 3.2
   URL: https://github.com/example/customer-service/pull/42
   Number: #42
   Branch: feature/boot-123-spring-boot-3-migration → main

==================================================
MIGRATION COMPLETED SUCCESSFULLY!
Your Spring Boot application has been migrated to version 3.2
Java version updated to 17

Pull Request Created:
   URL: https://github.com/example/customer-service/pull/42
   Number: #42
   Branch: feature/boot-123-spring-boot-3-migration
==================================================
```

## Troubleshooting

### Java Not Found
```bash
# macOS
brew install openjdk@17

# Ubuntu
sudo apt-get install openjdk-17-jdk

# Verify installation
java -version
```

### Maven Not Found
```bash
# macOS
brew install maven

# Ubuntu
sudo apt-get install maven

# Verify installation
mvn -version
```

### Missing Python Packages
```bash
pip install -r requirements.txt
```

### API Key Not Set
```bash
# The Gemini API key is already configured in nodes/fixer.py
# No additional setup needed!
```

## Running the Migrated Application

After successful migration:

```bash
cd sample_app  # or your project directory
mvn clean install
mvn spring-boot:run
```

Test the endpoints:
```bash
curl http://localhost:8080/hello
```

## Pro Tips

1. **Backup First**: Always backup your project before migration
   ```bash
   cp -r my-project my-project-backup
   ```

2. **Test Incrementally**: Run tests after migration
   ```bash
   mvn test
   ```

3. **Check Dependencies**: Review any custom dependencies in pom.xml
   ```bash
   mvn dependency:tree
   ```

4. **Review Changes**: Use git diff to see what changed
   ```bash
   git diff pom.xml
   git diff src/
   ```

## Next Steps

After successful migration:

1. Review all changed files
2. Run your test suite: `mvn test`
3. Test the application locally
4. Update any custom configurations
5. Review deprecation warnings
6. Update documentation

## Need Help?

- Check the [README.md](README.md) for detailed documentation
- Review the [Spring Boot 3.0 Migration Guide](https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-3.0-Migration-Guide)
- Open an issue on GitHub

---

Happy migrating!