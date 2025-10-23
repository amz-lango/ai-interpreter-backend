#!/bin/bash
# Setup script for AI Interpreter Backend

echo "🚀 Setting up AI Interpreter Backend..."

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "📥 Installing dependencies..."
pip install -r requirements.txt

# Initialize Alembic
echo "🗄️ Initializing database migrations..."
alembic revision --autogenerate -m "Initial migration"

# Apply migrations
echo "🔄 Applying database migrations..."
alembic upgrade head

echo "✅ Setup complete!"
echo ""
echo "To start the server:"
echo "  source venv/bin/activate"
echo "  python start_server.py"
echo ""
echo "Or using uvicorn directly:"
echo "  uvicorn app.main:app --reload"
