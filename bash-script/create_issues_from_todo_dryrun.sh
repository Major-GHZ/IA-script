#!/bin/bash

# Script to preview GitHub issues that would be created from TODO.md tasks

echo "🔍 Previewing GitHub issues that would be created from TODO.md..."

# Check if gh CLI is installed
if ! command -v gh &> /dev/null; then
    echo "❌ Error: GitHub CLI (gh) is not installed. Please install it first."
    echo "Installation instructions: https://cli.github.com/"
    exit 1
fi

# Check if user is authenticated with GitHub
if ! gh auth status &> /dev/null; then
    echo "❌ Error: Not authenticated with GitHub. Please run 'gh auth login' first."
    exit 1
fi

# Check if we're in a GitHub repository
if [ ! -d ".git" ]; then
    echo "❌ Error: Not in a Git repository. Please run this script from your project directory."
    exit 1
fi

# Read TODO.md and extract tasks
issue_count=0

while IFS= read -r line; do
    # Check if line is an incomplete task (starts with - [ ])
    if [[ $line =~ ^\-\ \[\ \]\ .* ]]; then
        # Extract task description (remove - [ ])
        task=$(echo "$line" | sed 's/^- \[ \] //')
        
        # Skip empty tasks
        if [ -z "$task" ]; then
            continue
        fi
        
        echo "📋 Would create issue #$((issue_count + 1)): $task"
        echo "   Command: gh issue create --title \"$task\" --body \"Task from TODO.md\" --label \"enhancement\""
        echo ""
        
        ((issue_count++))
    fi
done < TODO.md

echo ""
echo "📊 Preview Summary:"
echo "- Total issues that would be created: $issue_count"
echo ""
echo "✅ Preview complete!"
echo ""
echo "To actually create these issues, run: ./create_issues_from_todo.sh"