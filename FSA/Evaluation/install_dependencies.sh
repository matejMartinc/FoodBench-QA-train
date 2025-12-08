#!/bin/bash
# Installation script for FSA Evaluator dependencies

echo "FSA Evaluator - Installing Dependencies"
echo "========================================"
echo ""

# Check if pip is available
if ! command -v pip &> /dev/null && ! command -v pip3 &> /dev/null; then
    echo "Error: pip is not installed. Please install pip first."
    exit 1
fi

# Use pip3 if available, otherwise pip
PIP_CMD=$(command -v pip3 || command -v pip)

echo "Using pip: $PIP_CMD"
echo ""

# Try standard installation first
echo "Attempting standard installation..."
$PIP_CMD install -r requirements.txt

# If that fails, try with --break-system-packages
if [ $? -ne 0 ]; then
    echo ""
    echo "Standard installation failed. Trying with --break-system-packages..."
    $PIP_CMD install -r requirements.txt --break-system-packages
fi

# Check if installation was successful
if [ $? -eq 0 ]; then
    echo ""
    echo "✓ Dependencies installed successfully!"
    echo ""
    echo "You can now run the evaluator:"
    echo "  python fsa_evaluator.py predictions.json ground_truth.json"
else
    echo ""
    echo "✗ Installation failed. Please try manually:"
    echo "  pip install scikit-learn numpy pandas"
    echo "  or"
    echo "  pip install scikit-learn numpy pandas --break-system-packages"
    exit 1
fi
