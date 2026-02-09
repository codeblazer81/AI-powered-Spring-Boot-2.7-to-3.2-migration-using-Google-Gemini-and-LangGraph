# Spring Boot Migration Agent

An AI-powered agent built with **LangGraph** and **Google Gemini** that automatically migrates legacy Java Spring Boot 2.7 applications to Spring Boot 3.2 with **JIRA integration** and **automatic PR creation**.

## Features

- **Automated Migration**: Complete workflow from dependency updates to code fixes
- **AI-Powered**: Uses Google Gemini to intelligently fix Java code issues
- **JIRA Integration**: Fetch issue details and link migrations to JIRA tickets
- **Auto PR Creation**: Automatically creates pull requests with detailed descriptions
- **Iterative Fixing**: Automatically retries compilation and fixes errors up to 5 times
- **Detailed Logging**: Real-time progress updates and error reporting
- **Targeted Fixes**: Handles common migration issues like `javax.*` → `jakarta.*` imports
- **Git Workflow**: Automatic branch creation and commits

## Migration Process

1. **JIRA Handler**: Fetches JIRA issue details (title, description, assignee)
2. **Git Initialization**: Creates a feature branch for the migration
3. **Dependency Update**: Updates `pom.xml` from Spring Boot 2.7 to 3.2 and Java 11 to 17
4. **Compilation**: Runs Maven clean compile to identify issues
5. **Error Analysis**: Parses Maven output to find specific files and errors
6. **AI Fixing**: Uses Google Gemini to fix code issues automatically
7. **Iterative Loop**: Repeats compilation and fixing until success or max iterations
8. **Git Commit**: Commits all changes with detailed commit message
9. **PR Creation**: Creates a pull request with migration details

## Quick Start

### Prerequisites

- Python 3.8+
- Java 17+
- Apache Maven 3.6+
- Anthropic API Key

### Installation

```bash
# Clone or create the project
cd spring-boot-migration-agent

# Install dependencies
pip install -r requirements.txt

# Set your Google Gemini API key
export GOOGLE_API_KEY="your-google-api-key-here"

# Or create a .env file
cp .env.example .env
# Edit .env and add your API key
```

### Check System Requirements

```bash
python run_agent.py check-requirements
```

### Run Demo Migration

```bash
# Complete demo: creates sample app and migrates it with JIRA integration
python run_agent.py demo

# Use specific JIRA ID
python run_agent.py demo --jira-id BOOT-123

# Or run individual commands
python run_agent.py create-sample
python run_agent.py migrate sample_app --jira-id BOOT-123
```

### List Available JIRA Issues

```bash
# See all mock JIRA issues for testing
python run_agent.py list-jira-issues
```

### Migrate Your Own Project

```bash
# With JIRA integration and PR creation
python run_agent.py migrate /path/to/your/project --jira-id BOOT-456

# Without PR creation
python run_agent.py migrate /path/to/your/project --no-pr

# Without JIRA integration
python run_agent.py migrate /path/to/your/project
```

## Project Structure

```
spring-boot-migration-agent/
├── agent.py                 # Main LangGraph workflow
├── state.py                 # Agent state definition
├── requirements.txt         # Python dependencies
├── run_agent.py            # CLI interface
├── create_dummy_app.py     # Sample app generator
├── nodes/                  # Agent node implementations
│   ├── __init__.py
│   ├── dependency_manager.py  # Updates pom.xml
│   ├── compiler.py           # Runs Maven commands
│   ├── fixer.py             # AI code fixing
│   ├── jira_handler.py      # JIRA integration (mocked)
│   └── git_handler.py       # Git and PR operations
└── sample_app/             # Generated test application
```

## Usage Examples

### Basic Migration
```bash
python run_agent.py migrate ./my-spring-boot-app
```

### With JIRA Integration
```bash
# Link migration to JIRA ticket
python run_agent.py migrate ./my-app --jira-id BOOT-123
```

### Without PR Creation
```bash
# Just migrate code, don't create PR
python run_agent.py migrate ./my-app --no-pr
```

### Verbose Output
```bash
python run_agent.py migrate ./my-spring-boot-app --verbose
```

### Quiet Mode
```bash
python run_agent.py migrate ./my-spring-boot-app --quiet
```

### Create Test Application
```bash
python run_agent.py create-sample --path ./test-app
```

### List Mock JIRA Issues
```bash
# See all available JIRA IDs for testing
python run_agent.py list-jira-issues
```

## Common Migration Issues Handled

- `javax.persistence.*` → `jakarta.persistence.*`
- `javax.servlet.*` → `jakarta.servlet.*`
- `javax.validation.*` → `jakarta.validation.*`
- Spring Boot version updates in `pom.xml`
- Java version updates (11 → 17)
- Deprecated configuration properties
- API changes in Spring Boot 3
- Automatic Git branch creation
- Pull request generation with details
- JIRA ticket linking

## JIRA Integration

The agent includes mock JIRA integration for demonstration. Available mock JIRA issues:

- **BOOT-123**: Migrate Customer Service to Spring Boot 3.2
- **BOOT-456**: Update Order Management API to Spring Boot 3.2
- **BOOT-789**: Spring Boot 3 Migration for Payment Gateway
- **BOOT-001**: Demo Migration Task

### Using JIRA Integration

```bash
# Migrate with JIRA ticket
python run_agent.py migrate ./my-project --jira-id BOOT-123

# The agent will:
# 1. Fetch JIRA issue details (title, description)
# 2. Create branch: feature/boot-123-spring-boot-3-migration
# 3. Perform migration
# 4. Commit changes with JIRA ID in message
# 5. Create PR linked to JIRA ticket
```

### Implementing Real JIRA Integration

To use real JIRA API, update `nodes/jira_handler.py`:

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

## Pull Request Creation

After successful migration, the agent automatically:

1. **Creates a Git branch** (e.g., `feature/boot-123-spring-boot-3-migration`)
2. **Commits all changes** with detailed commit message
3. **Generates PR description** including:
   - JIRA ticket link
   - List of changes made
   - Migration details
   - Testing checklist
   - AI fix iterations count

### PR Description Example

```markdown
## Spring Boot 3.2 Migration

**JIRA Issue:** [BOOT-123](https://your-company.atlassian.net/browse/BOOT-123)

### Description
Migrate Customer Service to Spring Boot 3.2 to take advantage of new features...

### Changes Made
- Updated Spring Boot parent version from 2.7.x to 3.2.0
- Updated Java version from 11 to 17
- Migrated `javax.*` imports to `jakarta.*`
- Fixed deprecated API usage

### Testing
- Maven compilation successful
- Please run full test suite to verify functionality
```

### Implementing Real PR Creation

For GitHub, update `nodes/git_handler.py`:

```python
import requests

def create_github_pr(owner, repo, branch_name, pr_title, pr_body, token):
    url = f"https://api.github.com/repos/{owner}/{repo}/pulls"
    headers = {
        "Authorization": f"token {token}",
        "Accept": "application/vnd.github.v3+json"
    }
    data = {
        "title": pr_title,
        "body": pr_body,
        "head": branch_name,
        "base": "main"
    }
    response = requests.post(url, headers=headers, json=data)
    return response.json()
```

## Configuration

### Environment Variables

```bash
# Set your Google Gemini API key
export GOOGLE_API_KEY="your-google-api-key"

# Or use a .env file
cp .env.example .env
# Edit .env and add: GOOGLE_API_KEY=your-key-here
```

### Optional Configuration

You can modify the behavior by editing the source files:

- **Maximum iterations**: Change in `nodes/fixer.py` (default: 5)
- **Model selection**: Change in `nodes/fixer.py` (default: gemini-pro)
- **Maven timeout**: Change in `nodes/compiler.py` (default: 300 seconds)

## Architecture

The agent uses **LangGraph** to orchestrate a multi-step workflow:

```mermaid
graph TD
    A[Start] --> B[Dependency Manager]
    B --> C[Compiler]
    C --> D{Compilation Success?}
    D -->|Yes| E[End - Success]
    D -->|No| F{Max Iterations?}
    F -->|Yes| G[End - Failed]
    F -->|No| H[AI Fixer]
    H --> C
```

### Node Descriptions

- **Dependency Manager**: Updates `pom.xml` with new Spring Boot and Java versions
- **Compiler**: Runs `mvn clean compile` and parses errors
- **Fixer**: Uses Google Gemini to analyze and fix Java code issues

## Troubleshooting

### Common Issues

**Maven not found**
```bash
# Install Maven
brew install maven  # macOS
# or
sudo apt-get install maven  # Ubuntu
```

**Java version issues**
```bash
# Check Java version
java -version

# Install Java 17
brew install openjdk@17  # macOS
```

**API Key issues**
```bash
# Check if set
echo $GOOGLE_API_KEY

# Set it
export GOOGLE_API_KEY="your-key-here"

# Or add to .env file
echo 'GOOGLE_API_KEY=your-key-here' > .env
```

### Debug Mode

For detailed debugging, modify the agent code to enable debug logging:

```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Acknowledgments

- Built with [LangGraph](https://github.com/langchain-ai/langgraph)
- Powered by [Google Gemini](https://ai.google.dev/)
- Spring Boot migration guidance from [Spring Boot Migration Guide](https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-3.0-Migration-Guide)