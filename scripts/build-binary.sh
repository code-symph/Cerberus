#!/usr/bin/env bash
# Cerberus Binary Build Script
# Builds a standalone executable using PyInstaller

set -e

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
CYAN='\033[0;36m'
NC='\033[0m' # No Color

echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo -e "${BLUE}  Cerberus Binary Build Script${NC}"
echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo ""

# Step 1: Check dependencies
echo -e "${CYAN}[1/4] Checking dependencies...${NC}"

if ! command -v python3 &> /dev/null; then
    echo -e "${RED}✗ Python 3 not found!${NC}"
    exit 1
fi

if ! command -v cmake &> /dev/null; then
    echo -e "${RED}✗ CMake not found!${NC}"
    exit 1
fi

echo -e "${GREEN}✓ Dependencies OK${NC}"
echo ""

# Step 2: Install Python build dependencies
echo -e "${CYAN}[2/4] Installing Python dependencies...${NC}"
python3 -m pip install --quiet --upgrade pip
python3 -m pip install --quiet scikit-build-core pybind11 pyinstaller colorama
echo -e "${GREEN}✓ Dependencies installed${NC}"
echo ""

# Step 3: Build C++ extension
echo -e "${CYAN}[3/4] Building C++ extension...${NC}"
python3 -m pip install --no-build-isolation -e .
if [ $? -ne 0 ]; then
    echo -e "${RED}✗ C++ build failed!${NC}"
    exit 1
fi
echo -e "${GREEN}✓ C++ extension built${NC}"
echo ""

# Step 4: Build standalone binary
echo -e "${CYAN}[4/4] Building standalone binary with PyInstaller...${NC}"
pyinstaller --clean --noconfirm cerberus.spec

if [ $? -eq 0 ]; then
    echo ""
    echo -e "${GREEN}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
    echo -e "${GREEN}✓ Build successful!${NC}"
    echo -e "${GREEN}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
    echo ""
    echo "Binary location:"
    echo -e "  ${YELLOW}$(pwd)/dist/cerberus${NC}"
    echo ""
    echo "To run the binary:"
    echo -e "  ${BLUE}./dist/cerberus${NC}"
    echo ""
    
    # Get binary size
    if [ -f "dist/cerberus" ]; then
        SIZE=$(du -h dist/cerberus | cut -f1)
        echo -e "Binary size: ${YELLOW}${SIZE}${NC}"
    fi
else
    echo -e "${RED}✗ PyInstaller build failed!${NC}"
    exit 1
fi
