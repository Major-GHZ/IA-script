#!/bin/bash

# Script to create GitHub issues from TODO.md tasks

echo "Creating GitHub issues from TODO.md..."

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
success_count=0
max_issues=50  # Safety limit to prevent creating too many issues at once

while IFS= read -r line; do
    # Check if line is an incomplete task (starts with - [ ])
    if [[ $line =~ ^\-\ \[\ \]\ .* ]]; then
        # Extract task description (remove - [ ])
        task=$(echo "$line" | sed 's/^- \[ \] //')
        
        # Skip empty tasks
        if [ -z "$task" ]; then
            continue
        fi
        
        # Check if we've reached the safety limit
        if [ $issue_count -ge $max_issues ]; then
            echo "⚠️  Safety limit reached. Stopping at $max_issues issues to prevent overwhelming the repository."
            echo "   Remaining tasks will need to be created manually or in separate batches."
            break
        fi
        
        echo "Creating issue $((issue_count + 1))/$max_issues: $task"
        
        # Create the issue using GitHub CLI
        if gh issue create --title "$task" --body "Task from TODO.md" --label "enhancement"; then
            echo "✅ Successfully created issue: $task"
            ((success_count++))
        else
            echo "❌ Failed to create issue: $task"
        fi
        
        ((issue_count++))
        echo ""
        
        # Add a small delay to avoid hitting rate limits
        sleep 1
    fi
done < TODO.md

echo ""
echo "📊 Summary:"
echo "- Total tasks processed: $issue_count/$max_issues (safety limit)"
echo "- Issues created successfully: $success_count"
echo "- Issues failed: $((issue_count - success_count))"
echo ""

if [ $issue_count -eq $max_issues ]; then
    echo "⚠️  Safety limit reached. $((issue_count - success_count)) issues remaining in TODO.md"
    echo "   To create more issues, run the script again or create them manually."
fi

echo ""
echo "✅ Task creation complete!"

if [ $success_count -eq 0 ]; then
    echo "⚠️  No issues were created. Check the errors above."
fi