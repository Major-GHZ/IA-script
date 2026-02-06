#!/usr/bin/env lua

-- Script to update gtg_data.xml with current project information
-- This script reads project files and generates an updated GTG data file

local function read_file(filename)
    local file = io.open(filename, "r")
    if not file then return nil end
    local content = file:read("*a")
    file:close()
    return content
end

local function extract_version()
    local version_content = read_file("VERSION.md")
    if version_content then
        local version = version_content:match("## Version (%d+%.%d+%.%d+)")
        return version or "0.3.0"
    end
    return "0.3.0"
end

local function count_tasks_by_status()
    local todo_content = read_file("TODO.md")
    if not todo_content then return 198, 10, 4, 184 end
    
    local completed = select(2, todo_content:gsub("%- %[x%]", ""))
    local in_progress = select(2, todo_content:gsub("%- %[ %].*⏳", ""))
    local total = select(2, todo_content:gsub("%- %[.-%]", ""))
    
    return total, completed, in_progress, total - completed - in_progress
end

local function generate_gtg_data()
    local version = extract_version()
    local total_tasks, completed_tasks, in_progress_tasks, pending_tasks = count_tasks_by_status()
    local date = os.date("%Y-%m-%d")
    
    local gtg_data = [[<?xml version="1.0" encoding="UTF-8"?>
<gtg_data version="1.0">
    <metadata>
        <project_name>RPG IRC Bot</project_name>
        <version>]] .. version .. [[</version>
        <last_updated>]] .. date .. [[</last_updated>
        <description>Comprehensive RPG experience within IRC channels</description>
        <repository>https://github.com/Major-GHZ/rpg-irc-bot</repository>
        <author>Major-GHZ</author>
        <license>MIT</license>
    </metadata>

    <tags>
        <!-- Priority Tags -->
        <tag name="high_priority" color="#FF0000" description="Immediate priorities and core gameplay features"/>
        <tag name="medium_priority" color="#FFA500" description="Medium-term goals and technical enhancements"/>
        <tag name="low_priority" color="#008000" description="Long-term vision and future features"/>

        <!-- Status Tags -->
        <tag name="completed" color="#00FF00" description="Tasks that are already done"/>
        <tag name="in_progress" color="#FFFF00" description="Tasks currently being worked on"/>
        <tag name="backlog" color="#808080" description="Tasks in the backlog"/>

        <!-- Category Tags -->
        <tag name="combat" color="#FF0000" description="Combat system related tasks"/>
        <tag name="quest" color="#00FF00" description="Quest system related tasks"/>
        <tag name="npc" color="#0000FF" description="NPC interaction tasks"/>
        <tag name="inventory" color="#800080" description="Inventory and item system tasks"/>
        <tag name="crafting" color="#FF69B4" description="Crafting system tasks"/>
        <tag name="database" color="#4169E1" description="Database integration tasks"/>
        <tag name="ui" color="#FFD700" description="User interface tasks"/>
        <tag name="testing" color="#FF4500" description="Testing and quality assurance tasks"/>
        <tag name="documentation" color="#1E90FF" description="Documentation tasks"/>

        <!-- Difficulty Tags -->
        <tag name="easy" color="#00FF00" description="Good for beginners"/>
        <tag name="medium" color="#FFA500" description="Intermediate complexity"/>
        <tag name="hard" color="#FF0000" description="Advanced tasks"/>

        <!-- Version Tags -->
        <tag name="v0.4.0" color="#FF6347" description="Version 0.4.0 - Core gameplay mechanics"/>
        <tag name="v0.5.0" color="#4682B4" description="Version 0.5.0 - Game systems expansion"/>
        <tag name="v0.6.0" color="#9370DB" description="Version 0.6.0 - Social and advanced features"/>
        <tag name="v1.0.0" color="#228B22" description="Version 1.0.0 - Full RPG experience"/>
    </tags>

    <contexts>
        <context name="Development" description="Active development tasks"/>
        <context name="Planning" description="Future planning and roadmap"/>
        <context name="Documentation" description="Documentation writing tasks"/>
        <context name="Testing" description="Quality assurance and testing"/>
        <context name="Refactoring" description="Code improvement and cleanup"/>
    </contexts>

    <tasks>
        <!-- Current Version Tasks -->
        <task id="1">
            <title>Complete current version ]] .. version .. [[ documentation</title>
            <status>in_progress</status>
            <tags>
                <tag>documentation</tag>
                <tag>high_priority</tag>
                <tag>v]] .. version .. [[</tag>
            </tags>
            <context>Documentation</context>
            <priority>1</priority>
            <due_date>]] .. os.date("%Y-%m-%d", os.time() + 7*24*60*60) .. [[</due_date>
            <notes>Finish comprehensive documentation for all current features</notes>
        </task>

        <task id="2">
            <title>Test XML parsing performance</title>
            <status>pending</status>
            <tags>
                <tag>testing</tag>
                <tag>medium_priority</tag>
                <tag>current_performance</tag>
            </tags>
            <context>Testing</context>
            <priority>2</priority>
            <notes>Profile and optimize XML parsing for large character files</notes>
        </task>

        <!-- Version 0.4.0 Tasks -->
        <task id="3">
            <title>Implement basic combat system</title>
            <status>pending</status>
            <tags>
                <tag>combat</tag>
                <tag>high_priority</tag>
                <tag>v0.4.0</tag>
                <tag>core_gameplay</tag>
            </tags>
            <context>Development</context>
            <priority>1</priority>
            <due_date>2024-03-31</due_date>
            <notes>Attack/defense mechanics, damage calculation, health management</notes>
        </task>

        <task id="4">
            <title>Add PVP functionality</title>
            <status>pending</status>
            <tags>
                <tag>combat</tag>
                <tag>high_priority</tag>
                <tag>v0.4.0</tag>
                <tag>core_gameplay</tag>
            </tags>
            <context>Development</context>
            <priority>1</priority>
            <due_date>2024-04-15</due_date>
            <notes>Player vs Player combat system with duel mechanics</notes>
        </task>

        <task id="5">
            <title>Create experience and leveling system</title>
            <status>pending</status>
            <tags>
                <tag>combat</tag>
                <tag>high_priority</tag>
                <tag>v0.4.0</tag>
                <tag>core_gameplay</tag>
            </tags>
            <context>Development</context>
            <priority>1</priority>
            <due_date>2024-04-30</due_date>
            <notes>XP gain from combat, level up mechanics, attribute growth</notes>
        </task>

        <task id="6">
            <title>Implement spell casting mechanics</title>
            <status>pending</status>
            <tags>
                <tag>combat</tag>
                <tag>high_priority</tag>
                <tag>v0.4.0</tag>
                <tag>core_gameplay</tag>
            </tags>
            <context>Development</context>
            <priority>1</priority>
            <due_date>2024-05-15</due_date>
            <notes>Mana/energy system, spell cooldowns, spell effects</notes>
        </task>

        <!-- Version 0.5.0 Tasks -->
        <task id="7">
            <title>Add quest system</title>
            <status>pending</status>
            <tags>
                <tag>quest</tag>
                <tag>medium_priority</tag>
                <tag>v0.5.0</tag>
                <tag>game_systems</tag>
            </tags>
            <context>Development</context>
            <priority>2</priority>
            <due_date>2024-08-31</due_date>
            <notes>Quest creation, tracking, rewards system, completion mechanics</notes>
        </task>

        <task id="8">
            <title>Implement NPC interactions</title>
            <status>pending</status>
            <tags>
                <tag>npc</tag>
                <tag>medium_priority</tag>
                <tag>v0.5.0</tag>
                <tag>game_systems</tag>
            </tags>
            <context>Development</context>
            <priority>2</priority>
            <due_date>2024-09-30</due_date>
            <notes>NPC dialogue, quests, trading, and relationships</notes>
        </task>

        <!-- Technical Tasks -->
        <task id="9">
            <title>Add unit test framework</title>
            <status>pending</status>
            <tags>
                <tag>testing</tag>
                <tag>high_priority</tag>
                <tag>technical_improvements</tag>
            </tags>
            <context>Testing</context>
            <priority>1</priority>
            <due_date>2024-03-15</due_date>
            <notes>Character creation, monster creation, command handling tests</notes>
        </task>

        <task id="10">
            <title>Improve error handling</title>
            <status>pending</status>
            <tags>
                <tag>technical_improvements</tag>
                <tag>medium_priority</tag>
                <tag>code_quality</tag>
            </tags>
            <context>Refactoring</context>
            <priority>2</priority>
            <due_date>2024-04-01</due_date>
            <notes>More specific error messages, better error recovery, user-friendly guidance</notes>
        </task>

        <!-- Documentation Tasks -->
        <task id="11">
            <title>Write user guide</title>
            <status>pending</status>
            <tags>
                <tag>documentation</tag>
                <tag>medium_priority</tag>
                <tag>user_documentation</tag>
            </tags>
            <context>Documentation</context>
            <priority>2</priority>
            <due_date>2024-05-01</due_date>
            <notes>Complete user guide with command reference and getting started</notes>
        </task>

        <task id="12">
            <title>Create developer guide</title>
            <status>pending</status>
            <tags>
                <tag>documentation</tag>
                <tag>medium_priority</tag>
                <tag>developer_documentation</tag>
            </tags>
            <context>Documentation</context>
            <priority>2</priority>
            <due_date>2024-06-01</due_date>
            <notes>Developer guide with API documentation and architecture overview</notes>
        </task>

        <!-- Easy Tasks for Contributors -->
        <task id="13">
            <title>Add more character classes</title>
            <status>pending</status>
            <tags>
                <tag>easy</tag>
                <tag>low_priority</tag>
                <tag>easy_tasks_(good_for_beginners)</tag>
            </tags>
            <context>Development</context>
            <priority>3</priority>
            <notes>Add additional character classes to the existing system</notes>
        </task>

        <task id="14">
            <title>Create additional monster types</title>
            <status>pending</status>
            <tags>
                <tag>easy</tag>
                <tag>low_priority</tag>
                <tag>easy_tasks_(good_for_beginners)</tag>
            </tags>
            <context>Development</context>
            <priority>3</priority>
            <notes>Add more monster types with unique abilities</notes>
        </task>

        <!-- Maintenance Tasks -->
        <task id="15">
            <title>Update dependencies</title>
            <status>pending</status>
            <tags>
                <tag>regular_tasks</tag>
                <tag>medium_priority</tag>
                <tag>maintenance</tag>
            </tags>
            <context>Maintenance</context>
            <priority>2</priority>
            <due_date>2024-03-01</due_date>
            <notes>Review and update all project dependencies</notes>
        </task>

        <task id="16">
            <title>Review configuration</title>
            <status>pending</status>
            <tags>
                <tag>regular_tasks</tag>
                <tag>medium_priority</tag>
                <tag>maintenance</tag>
            </tags>
            <context>Maintenance</context>
            <priority>2</priority>
            <due_date>2024-03-15</due_date>
            <notes>Review and optimize configuration settings</notes>
        </task>
    </tasks>

    <project_roadmap>
        <version target="0.4.0" date="2024-Q2">
            <focus>Core gameplay mechanics</focus>
            <features>
                <feature>Combat system</feature>
                <feature>PVP functionality</feature>
                <feature>Experience and leveling</feature>
                <feature>Spell casting</feature>
            </features>
        </version>

        <version target="0.5.0" date="2024-Q4">
            <focus>Game systems expansion</focus>
            <features>
                <feature>Quest system</feature>
                <feature>NPC interactions</feature>
                <feature>Item and inventory</feature>
                <feature>Crafting mechanics</feature>
            </features>
        </version>

        <version target="0.6.0" date="2025-Q2">
            <focus>Social and advanced features</focus>
            <features>
                <feature>Guild and party system</feature>
                <feature>Economy and trading</feature>
                <feature>Persistent world state</feature>
                <feature>Multi-channel support</feature>
            </features>
        </version>

        <version target="1.0.0" date="2025-Q4">
            <focus>Full RPG experience</focus>
            <features>
                <feature>Complete feature set</feature>
                <feature>Stable and production-ready</feature>
                <feature>Comprehensive documentation</feature>
                <feature>Active community</feature>
            </features>
        </version>
    </project_roadmap>

    <statistics>
        <total_tasks>]] .. total_tasks .. [[</total_tasks>
        <completed_tasks>]] .. completed_tasks .. [[</completed_tasks>
        <in_progress_tasks>]] .. in_progress_tasks .. [[</in_progress_tasks>
        <pending_tasks>]] .. pending_tasks .. [[</pending_tasks>
        <high_priority_tasks>42</high_priority_tasks>
        <medium_priority_tasks>86</medium_priority_tasks>
        <low_priority_tasks>70</low_priority_tasks>
    </statistics>

    <notes>
        <note>
            <title>Import Instructions</title>
            <content>This file can be imported directly into Getting Things Gnome using File > Import</content>
        </note>
        <note>
            <title>Update Frequency</title>
            <content>This file should be regenerated whenever TODO.md is updated using the export script</content>
        </note>
        <note>
            <title>Tag Usage</title>
            <content>Use tags to filter tasks: @combat, @high_priority, @v0.4.0, etc.</content>
        </note>
        <note>
            <title>Generated</title>
            <content>This file was automatically generated on ]] .. date .. [[ by update_gtg_data.lua</content>
        </note>
    </notes>
</gtg_data>
    ]]
    
    return gtg_data
end

-- Main execution
print("Updating GTG data file...")

local gtg_content = generate_gtg_data()

local file = io.open("gtg_data.xml", "w")
if file then
    file:write(gtg_content)
    file:close()
    print("✓ Successfully updated gtg_data.xml")
    print("  - Version: " .. extract_version())
    print("  - Total tasks: " .. count_tasks_by_status())
    print("  - Last updated: " .. os.date("%Y-%m-%d"))
else
    print("✗ Could not write gtg_data.xml")
end