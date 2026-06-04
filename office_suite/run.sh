#!/bin/bash
echo "============================================"
echo "   Office Suite - Pro Max Edition"
echo "   Word / Excel / PowerPoint / AI Chat"
echo "============================================"
echo

# Check Python
if ! command -v python3 &> /dev/null; then
    echo "[ERROR] Python3 not found!"
    exit 1
fi

# Install dependencies
echo "Installing dependencies..."
pip3 install -r requirements.txt --quiet

echo
echo "Starting Office Suite..."
echo

python3 main.py
