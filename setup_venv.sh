#!/bin/bash

echo "Creating Python virtual environment..."
python3 -m venv venv

echo "Activating virtual environment..."
source venv/bin/activate

echo "Upgrading pip..."
pip install --upgrade pip

echo "Installing dependencies..."
pip install -r requirements.txt

echo ""
echo "✓ Virtual environment setup complete!"
echo ""
echo "Next steps:"
echo "  1. Set your API key in .env file:"
echo "     echo 'GEMINI_API_KEY=your-api-key' > .env"
echo ""
echo "  2. Run the FAQ Q&A system:"
echo "     python3 faq_qa_system.py"
echo ""
echo "To activate the virtual environment in the future:"
echo "  source venv/bin/activate"
echo ""
echo "To deactivate:"
echo "  deactivate"
