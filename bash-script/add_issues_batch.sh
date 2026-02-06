#!/bin/bash

# Batch script to add GitHub issues to project in smaller chunks
PROJECT_NUMBER="4"
OWNER="Major-GHZ"

echo "Starting batch addition of issues to RPG IRC Bot Development project..."

# Add issues in batches of 5 to avoid timeouts
for start in $(seq 214 5 367); do
    end=$((start + 4))
    if [ $end -gt 367 ]; then
        end=367
    fi
    
    echo "Processing batch: issues $start to $end"
    
    for issue_number in $(seq $start $end); do
        echo "  Adding issue #$issue_number..."
        gh project item-add "$PROJECT_NUMBER" --owner "$OWNER" --url "https://github.com/Major-GHZ/rpg-irc-bot/issues/$issue_number" > /dev/null 2>&1
        
        if [ $? -eq 0 ]; then
            echo "    ✓ Issue #$issue_number added successfully"
        else
            echo "    ✗ Failed to add issue #$issue_number"
        fi
        
        sleep 1  # Small delay between issues
    done
    
    echo "  Batch completed, pausing before next batch..."
    sleep 3
    
done

echo "All batches processed! Issues should now be added to the project."