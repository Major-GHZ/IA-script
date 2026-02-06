#!/bin/bash

# Script to automatically create GitHub issues from TODO.md tasks

echo "=== Creating GitHub Issues from TODO.md ==="
echo ""

# Check if authenticated
if ! gh auth status &> /dev/null; then
    echo "Please authenticate with GitHub first: gh auth login"
    exit 1
fi

# Read TODO.md and process tasks
while IFS= read -r line; do
    # Check if line is a task (starts with - [ ])
    if [[ $line == -*" "[ ]* ]]; then
        # Extract task description (remove - [ ])
        task=$(echo "$line" | sed 's/^- \[ \] //')
        
        # Skip empty tasks
        if [ -z "$task" ]; then
            continue
        fi
        
        echo "Creating issue: $task"
        
        # Create the GitHub issue
        gh issue create --title "$task" --body "Task from TODO.md" --label "enhancement"
        
        # Add a small delay to avoid rate limiting
        sleep 1
    fi
done < TODO.md

echo ""
echo "✅ All issues created successfully!"
