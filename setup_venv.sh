#!/bin/bash

echo "Creating Python virtual environment..."
python3 -m venv venv

echo "Activating virtual environment..."
source venv/bin/activate

echo "Upgrading pip..."
pip install --upgrade pip

echo "Installing dependencies..."
pip install -r requirements.txt

if [ ! -f .env ]; then
    echo "Creating .env file template..."
    echo "GEMINI_API_KEY=your-api-key-here" > .env
    echo "✓ .env file created"
    echo "  Please edit .env and add your Gemini API key"
else
    echo "✓ .env file already exists"
fi

echo ""
echo "✓ Virtual environment setup complete!"
echo ""
echo "Next steps:"
echo "  1. Edit .env file and add your API key:"
echo "     nano .env  # or use your preferred editor"
echo ""
echo "  2. Activate virtual environment:"
echo "     source venv/bin/activate"
echo ""
echo "  3. Run the FAQ Q&A system:"
echo "     python3 faq_qa_system.py"
echo ""
echo "To deactivate:"
echo "  deactivate"
