#!/bin/bash

# DevOps Assignment - Complete Setup Script for ACEest Fitness & Gym
echo "========================================="
echo "🚀 Setting up ACEest Fitness & Gym Project"
echo "========================================="

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Function to print colored output
print_status() {
    echo -e "${GREEN}[✓]${NC} $1"
}

print_error() {
    echo -e "${RED}[✗]${NC} $1"
}

print_info() {
    echo -e "${YELLOW}[i]${NC} $1"
}

# Check if we're in the right directory
if [[ ! -d "app" ]] && [[ ! -f "requirements.txt" ]]; then
    print_info "Creating project structure..."
    
    # Create project directories
    mkdir -p app tests .github/workflows
    
    # Create initial files
    touch app/__init__.py
    touch app/routes.py
    touch app/models.py
    touch app/rules_engine.py
    touch tests/__init__.py
    touch tests/test_app.py
    touch tests/test_rules_engine.py
    
    print_status "Project structure created"
fi

# Remove existing virtual environment if it exists
if [[ -d "venv" ]]; then
    print_info "Removing existing virtual environment..."
    deactivate 2>/dev/null
    rm -rf venv
fi

# Create new virtual environment
print_info "Creating new virtual environment..."
python3 -m venv venv

if [[ $? -ne 0 ]]; then
    print_error "Failed to create virtual environment"
    exit 1
fi
print_status "Virtual environment created"

# Activate virtual environment
print_info "Activating virtual environment..."
source venv/bin/activate

if [[ $? -ne 0 ]]; then
    print_error "Failed to activate virtual environment"
    exit 1
fi
print_status "Virtual environment activated"

# Upgrade pip
print_info "Upgrading pip..."
pip install --upgrade pip > /dev/null 2>&1
print_status "Pip upgraded"

# Create requirements.txt if it doesn't exist
if [[ ! -f "requirements.txt" ]]; then
    print_info "Creating requirements.txt..."
    cat > requirements.txt << 'EOF'
Flask==2.3.3
pytest==7.4.0
pytest-cov==4.1.0
gunicorn==21.2.0
python-dotenv==1.0.0
jsonschema==4.19.0
flake8==6.1.0
black==23.9.1
EOF
    print_status "requirements.txt created"
fi

# Install requirements
print_info "Installing dependencies (this may take a minute)..."
pip install -r requirements.txt > /dev/null 2>&1

if [[ $? -ne 0 ]]; then
    print_error "Failed to install dependencies"
    exit 1
fi
print_status "Dependencies installed successfully"

# Create a simple test Flask app to verify
print_info "Creating a simple test app..."
cat > app.py << 'EOF'
from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return jsonify({
        "message": "ACEest Fitness & Gym API",
        "status": "running",
        "environment": "development"
    })

@app.route('/health')
def health():
    return jsonify({"status": "healthy"})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
EOF
print_status "Test app created"

# Create .gitignore
print_info "Creating .gitignore..."
cat > .gitignore << 'EOF'
# Virtual Environment
venv/
env/
ENV/
*.egg-info/
*.egg

# Python
__pycache__/
*.pyc
*.pyo
*.pyd
.pytest_cache/
.coverage
htmlcov/

# IDE
.vscode/
.idea/
*.swp
*.swo

# Environment variables
.env
*.env

# Docker
*.log
Dockerfile
docker-compose*.yml

# OS
.DS_Store
Thumbs.db
EOF
print_status ".gitignore created"

# Create README.md
print_info "Creating README.md..."
cat > README.md << 'EOF'
# ACEest Fitness & Gym

## DevOps Assignment Project

### Setup Instructions
1. Clone the repository
2. Run `./create_dev_env.sh` to set up virtual environment
3. Activate environment: `source venv/bin/activate`
4. Run the app: `python app.py`
5. Run tests: `pytest tests/ -v`

### Project Structure
- `app/` - Application code
- `tests/` - Unit tests
- `.github/workflows/` - CI/CD pipelines
EOF
print_status "README.md created"

# Show summary
echo ""
echo "========================================="
echo "✅ Setup Complete!"
echo "========================================="
echo ""
echo "📂 Project Location: $(pwd)"
echo ""
echo "📦 Installed Packages:"
pip list --format=freeze | head -5
echo "..."
echo ""
echo "🚀 Next Steps:"
echo "1. Activate environment: ${GREEN}source venv/bin/activate${NC}"
echo "2. Run the app: ${GREEN}python app.py${NC}"
echo "3. Open browser: ${GREEN}http://localhost:5000${NC}"
echo "4. Run tests: ${GREEN}pytest tests/ -v${NC}"
echo "5. Deactivate when done: ${GREEN}deactivate${NC}"
echo ""
echo "========================================="
