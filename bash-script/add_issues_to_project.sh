#!/bin/bash

# Script to add GitHub issues to the RPG IRC Bot Development project
PROJECT_ID="PVT_kwHODxAQ-c4BOcb1"
REPO="Major-GHZ/rpg-irc-bot"

# Function to add an issue to the project
add_issue_to_project() {
    local issue_number=$1
    echo "Adding issue #$issue_number to project..."
    
    # Use GitHub CLI to add the issue to the project
    gh api \
        --method POST \
        -H "Accept: application/vnd.github+json" \
        -H "X-GitHub-Api-Version: 2022-11-28" \
        "/projects/$PROJECT_ID/columns/1/cards" \
        -f 'content_id="$issue_number"' \
        -f 'content_type="Issue"' > /dev/null 2>&1
    
    if [ $? -eq 0 ]; then
        echo "✓ Successfully added issue #$issue_number"
    else
        echo "✗ Failed to add issue #$issue_number"
    fi
}

# Get all issues created today (the ones we just created)
echo "Finding issues to add to project..."
gh issue list --search "created:>=2026-02-06" --limit 200 | while read -r line; do
    issue_number=$(echo "$line" | awk '{print $1}' | tr -d '#')
    add_issue_to_project "$issue_number"
    sleep 1  # Small delay to avoid rate limiting
    
done

echo "Project update completed!"