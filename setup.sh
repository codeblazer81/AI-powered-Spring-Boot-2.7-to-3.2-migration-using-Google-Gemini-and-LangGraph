#!/bin/bash
# Setup script for Spring Boot Migration Agent

echo "🚀 Spring Boot Migration Agent - Setup"
echo "======================================="

# Check Python version
echo ""
echo "📍 Checking Python version..."
python3 --version

if [ $? -ne 0 ]; then
    echo "❌ Python 3 is not installed. Please install Python 3.8 or later."
    exit 1
fi

# Install Python dependencies
echo ""
echo "📦 Installing Python dependencies..."
pip3 install -r requirements.txt

if [ $? -ne 0 ]; then
    echo "❌ Failed to install dependencies. Please check your pip installation."
    exit 1
fi

# Check Java
echo ""
echo "☕ Checking Java installation..."
java -version 2>&1

if [ $? -ne 0 ]; then
    echo "⚠️  Java is not installed or not in PATH."
    echo "Please install Java 17 or later:"
    echo "  - macOS: brew install openjdk@17"
    echo "  - Ubuntu: sudo apt-get install openjdk-17-jdk"
else
    echo "✅ Java found"
fi

# Check Maven
echo ""
echo "🔧 Checking Maven installation..."
mvn -version 2>&1

if [ $? -ne 0 ]; then
    echo "⚠️  Maven is not installed or not in PATH."
    echo "Please install Maven 3.6 or later:"
    echo "  - macOS: brew install maven"
    echo "  - Ubuntu: sudo apt-get install maven"
else
    echo "✅ Maven found"
fi

# Check API key
echo ""
echo "🔑 Checking Anthropic API key..."
if [ -z "$ANTHROPIC_API_KEY" ]; then
    echo "⚠️  ANTHROPIC_API_KEY environment variable is not set."
    echo ""
    echo "Please set your API key:"
    echo "  export ANTHROPIC_API_KEY='your-api-key-here'"
    echo ""
    echo "Or create a .env file:"
    echo "  cp .env.example .env"
    echo "  # Then edit .env with your API key"
else
    echo "✅ ANTHROPIC_API_KEY is set"
fi

# Make run_agent.py executable
echo ""
echo "🔨 Making scripts executable..."
chmod +x run_agent.py

echo ""
echo "======================================="
echo "✅ Setup complete!"
echo ""
echo "Next steps:"
echo "1. Set your Anthropic API key (if not already set):"
echo "   export ANTHROPIC_API_KEY='your-api-key-here'"
echo ""
echo "2. Run the demo:"
echo "   python run_agent.py demo"
echo ""
echo "3. Or migrate your own project:"
echo "   python run_agent.py migrate /path/to/your/project"
echo ""
echo "For more information, see QUICKSTART.md or README.md"
echo "======================================="