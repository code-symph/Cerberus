#!/usr/bin/env bash
# Cerberus Container Build Script
# Compatible with both Podman and Docker

set -e

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Detect container runtime
if command -v podman &> /dev/null; then
    CONTAINER_CMD="podman"
    echo -e "${GREEN}✓ Using Podman${NC}"
elif command -v docker &> /dev/null; then
    CONTAINER_CMD="docker"
    echo -e "${YELLOW}⚠ Using Docker (consider switching to Podman)${NC}"
else
    echo -e "${RED}✗ Neither Podman nor Docker found!${NC}"
    echo "Please install Podman: https://podman.io/getting-started/installation"
    exit 1
fi

IMAGE_NAME="cerberus"
IMAGE_TAG="${1:-latest}"
FULL_IMAGE="${IMAGE_NAME}:${IMAGE_TAG}"

echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo -e "${BLUE}  Building Cerberus Container Image${NC}"
echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo ""
echo -e "Runtime:    ${GREEN}${CONTAINER_CMD}${NC}"
echo -e "Image Name: ${GREEN}${FULL_IMAGE}${NC}"
echo ""

# Build the container image
echo -e "${YELLOW}Building image...${NC}"
$CONTAINER_CMD build -t "$FULL_IMAGE" -f Containerfile .

if [ $? -eq 0 ]; then
    echo ""
    echo -e "${GREEN}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
    echo -e "${GREEN}✓ Build successful!${NC}"
    echo -e "${GREEN}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
    echo ""
    echo "To run the container:"
    echo -e "  ${BLUE}$CONTAINER_CMD run --rm -it $FULL_IMAGE${NC}"
    echo ""
    echo "To get a shell inside the container:"
    echo -e "  ${BLUE}$CONTAINER_CMD run --rm -it --entrypoint /bin/bash $FULL_IMAGE${NC}"
else
    echo -e "${RED}✗ Build failed!${NC}"
    exit 1
fi
