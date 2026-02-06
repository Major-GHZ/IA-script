#!/bin/bash

# RPG IRC Bot - GitHub Project Setup Script
# This script helps set up a GitHub project board for the RPG IRC Bot repository

echo "=== RPG IRC Bot - GitHub Project Setup ==="
echo ""

# Check if GitHub CLI is installed
if ! command -v gh &> /dev/null; then
    echo "GitHub CLI (gh) is not installed."
    echo ""
    echo "Please install it first:"
    echo "  Ubuntu/Debian: sudo apt install gh"
    echo "  macOS: brew install gh"
    echo "  Windows: winget install --id GitHub.cli"
    echo ""
    exit 1
fi

# Authenticate with GitHub
echo "Authenticating with GitHub..."
gh auth login

if [ $? -ne 0 ]; then
    echo "Authentication failed. Please try again."
    exit 1
fi

# Create project board
echo "Creating GitHub project board..."
gh project create --title "RPG IRC Bot Development" --owner Major-GHZ

if [ $? -ne 0 ]; then
    echo "Failed to create project board."
    exit 1
fi

echo ""
echo "✅ Successfully created GitHub project board: RPG IRC Bot Development"
echo ""
echo "Next steps:"
echo "1. Add issues to the project board using:"
echo "   gh project item add --project 'RPG IRC Bot Development' --owner Major-GHZ <issue-number>"
echo ""
echo "2. Organize issues by moving them to appropriate columns:"
echo "   gh project item update --project 'RPG IRC Bot Development' --owner Major-GHZ --id <item-id> --field 'Status' --value 'To Do'"
echo ""
echo "3. View the project board:"
echo "   gh project view 'RPG IRC Bot Development' --owner Major-GHZ"
