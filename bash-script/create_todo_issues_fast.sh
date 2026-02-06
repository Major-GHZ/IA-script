#!/bin/bash

# Fast script to create GitHub issues from TODO.md tasks
REPO="Major-GHZ/rpg-irc-bot"

# Function to determine section based on line number
get_section() {
    local line_num=$1
    
    if [ $line_num -ge 38 ] && [ $line_num -le 42 ]; then
        echo "Combat System"
    elif [ $line_num -ge 45 ] && [ $line_num -le 49 ]; then
        echo "PVP Functionality"
    elif [ $line_num -ge 52 ] && [ $line_num -le 56 ]; then
        echo "Experience and Leveling"
    elif [ $line_num -ge 59 ] && [ $line_num -le 63 ]; then
        echo "Spell Casting"
    elif [ $line_num -ge 68 ] && [ $line_num -le 73 ]; then
        echo "Unit Testing"
    elif [ $line_num -ge 76 ] && [ $line_num -le 79 ]; then
        echo "Error Handling"
    elif [ $line_num -ge 82 ] && [ $line_num -le 85 ]; then
        echo "Logging System"
    elif [ $line_num -ge 92 ] && [ $line_num -le 97 ]; then
        echo "Quest System"
    elif [ $line_num -ge 100 ] && [ $line_num -le 104 ]; then
        echo "NPC Interactions"
    elif [ $line_num -ge 107 ] && [ $line_num -le 111 ]; then
        echo "Inventory System"
    elif [ $line_num -ge 114 ] && [ $line_num -le 118 ]; then
        echo "Crafting Mechanics"
    elif [ $line_num -ge 123 ] && [ $line_num -le 127 ]; then
        echo "Database Integration"
    elif [ $line_num -ge 130 ] && [ $line_num -le 135 ]; then
        echo "Web Interface"
    elif [ $line_num -ge 138 ] && [ $line_num -le 141 ]; then
        echo "Multi-Server Support"
    elif [ $line_num -ge 148 ] && [ $line_num -le 152 ]; then
        echo "Guild System"
    elif [ $line_num -ge 155 ] && [ $line_num -le 159 ]; then
        echo "Economy System"
    elif [ $line_num -ge 162 ] && [ $line_num -le 166 ]; then
        echo "Persistent World"
    elif [ $line_num -ge 171 ] && [ $line_num -le 174 ]; then
        echo "Code Quality"
    elif [ $line_num -ge 177 ] && [ $line_num -le 180 ]; then
        echo "Architecture"
    elif [ $line_num -ge 185 ] && [ $line_num -le 188 ]; then
        echo "User Documentation"
    elif [ $line_num -ge 191 ] && [ $line_num -le 194 ]; then
        echo "Developer Documentation"
    elif [ $line_num -ge 197 ] && [ $line_num -le 200 ]; then
        echo "Admin Documentation"
    else
        echo "General"
    fi
}

# Function to determine priority
get_priority() {
    local line_num=$1
    
    if [ $line_num -ge 38 ] && [ $line_num -le 85 ]; then
        echo "High (Version 0.4.0)"
    elif [ $line_num -ge 88 ] && [ $line_num -le 145 ]; then
        echo "Medium (Version 0.5.0)"
    else
        echo "Low (Future Versions)"
    fi
}

# Create issues in batches to avoid rate limiting
counter=0
grep -n "^- \[ \] " TODO.md | while read -r line; do
    line_num=$(echo "$line" | cut -d: -f1)
    task=$(echo "$line" | cut -d: -f2 | sed 's/^- \[ \] //')
    
    section=$(get_section "$line_num")
    priority=$(get_priority "$line_num")
    
    echo "Creating issue $counter: $task"
    
    # Create the issue
    gh issue create \
        --repo "$REPO" \
        --title "$task" \
        --body "**Task Details:**\n\n- **Section:** $section\n- **Priority:** $priority\n- **Source:** TODO.md line $line_num\n\n**Description:**\nThis task is part of the comprehensive development roadmap.\n\n**Related:** Issue #213 (TODO.md Roadmap)" \
        --label "enhancement" > /dev/null 2>&1
    
    # Increment counter
    counter=$((counter + 1))
    
    # Small delay every 10 issues to avoid rate limiting
    if [ $((counter % 10)) -eq 0 ]; then
        echo "Created $counter issues, pausing briefly..."
        sleep 5
    fi
    
done

echo "Issue creation completed! Created $counter GitHub issues from TODO.md tasks."