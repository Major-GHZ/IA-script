#!/bin/bash

# Script to add GitHub issues to the RPG IRC Bot Development project using correct CLI
PROJECT_NUMBER="4"
OWNER="Major-GHZ"

# Function to add an issue to the project
add_issue_to_project() {
    local issue_number=$1
    local issue_url="https://github.com/Major-GHZ/rpg-irc-bot/issues/$issue_number"
    
    echo "Adding issue #$issue_number to project..."
    
    # Use the correct GitHub CLI command to add the issue to the project
    gh project item-add "$PROJECT_NUMBER" --owner "$OWNER" --url "$issue_url" > /dev/null 2>&1
    
    if [ $? -eq 0 ]; then
        echo "✓ Successfully added issue #$issue_number"
        return 0
    else
        echo "✗ Failed to add issue #$issue_number"
        return 1
    fi
}

# Get all issues created today (the ones we just created)
echo "Finding issues to add to project..."
success_count=0
fail_count=0

# Start from issue 214 (first one we created) up to the latest
total_issues=0
for issue_number in $(seq 214 367); do
    if add_issue_to_project "$issue_number"; then
        success_count=$((success_count + 1))
    else
        fail_count=$((fail_count + 1))
    fi
    
    total_issues=$((total_issues + 1))
    
    # Small delay every 10 issues to avoid rate limiting
    if [ $((total_issues % 10)) -eq 0 ]; then
        echo "Processed $total_issues issues ($success_count successful, $fail_count failed)..."
        sleep 3
    fi
    
done

echo "Project update completed!"
echo "Total issues processed: $total_issues"
echo "Successfully added: $success_count"
echo "Failed to add: $fail_count"