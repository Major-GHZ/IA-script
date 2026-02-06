#!/usr/bin/env lua

-- Final script to export TODO.md tasks to GTG (Getting Things Gnome) format
-- This script parses the TODO.md file and creates structured formats for GTG import

local function trim(str)
    return str:match("^%s*(.-)%s*$")
end

local function extract_tasks_from_file(filename)
    local file = io.open(filename, "r")
    if not file then
        print("Error: Could not open file " .. filename)
        return nil
    end

    local all_tasks = {}
    local current_section_name = ""
    local current_indent_level = 0

    for line in file:lines() do
        -- Check for section headers
        if line:match("^##") then
            local section = line:match("##%s+(.+)")
            if section then
                current_section_name = trim(section)
                -- Remove emoji from section name
                current_section_name = current_section_name:gsub("^[^%a]+%s*", "")
            end
        end

        -- Check for task lines (with checkboxes)
        local task, status = line:match("^%s*%-%s*(%[.-%])%s*(.+)")
        if task then
            -- Determine indent level
            local leading_spaces = line:match("^(%s*)")
            current_indent_level = #leading_spaces / 2  -- Assuming 2 spaces per indent level

            -- Extract task description (status contains the actual task description)
            local task_desc = status:gsub("^[^%a]+%s*", "")  -- Remove emoji
            task_desc = trim(task_desc)

            -- Determine tags
            local task_tags = {}
            
            -- Add section as tag if it's a valid string
            if current_section_name and type(current_section_name) == "string" and current_section_name ~= "" then
                local section_tag = current_section_name:lower():gsub(" ", "_")
                table.insert(task_tags, section_tag)
            end

            -- Add priority tags based on section
            if current_section_name:match("Immediate Priorities") or 
               current_section_name:match("Core Gameplay") or
               current_section_name:match("Technical Improvements") then
                table.insert(task_tags, "high_priority")
            elseif current_section_name:match("Medium%-Term Goals") or
                   current_section_name:match("Technical Enhancements") then
                table.insert(task_tags, "medium_priority")
            elseif current_section_name:match("Long%-Term Vision") then
                table.insert(task_tags, "low_priority")
            end

            -- Add status tags
            local is_completed = status == "[x]"
            local is_in_progress = status == "[ ]" and (task:match("⏳") or task:match("In Progress"))
            
            if is_completed then
                table.insert(task_tags, "completed")
            elseif is_in_progress then
                table.insert(task_tags, "in_progress")
            else
                table.insert(task_tags, "backlog")
            end

            -- Add category tags based on content
            if task:match("combat") or task:match("Combat") then
                table.insert(task_tags, "combat")
            elseif task:match("quest") or task:match("Quest") then
                table.insert(task_tags, "quest")
            elseif task:match("NPC") then
                table.insert(task_tags, "npc")
            elseif task:match("inventory") or task:match("item") then
                table.insert(task_tags, "inventory")
            elseif task:match("crafting") then
                table.insert(task_tags, "crafting")
            elseif task:match("database") or task:match("Database") then
                table.insert(task_tags, "database")
            elseif task:match("web") or task:match("interface") then
                table.insert(task_tags, "ui")
            elseif task:match("test") or task:match("Test") then
                table.insert(task_tags, "testing")
            elseif task:match("documentation") or task:match("Documentation") then
                table.insert(task_tags, "documentation")
            end

            -- Add difficulty tags
            if current_section_name:match("Easy Tasks") then
                table.insert(task_tags, "easy")
            elseif current_section_name:match("Medium Tasks") then
                table.insert(task_tags, "medium")
            elseif current_section_name:match("Advanced Tasks") then
                table.insert(task_tags, "hard")
            end

            -- Determine status
            local status_text = is_completed and "completed" or (is_in_progress and "in_progress" or "pending")

            table.insert(all_tasks, {
                description = task_desc,
                status = status_text,
                tags = task_tags,
                section = current_section_name,
                indent_level = current_indent_level
            })
        end
    end

    file:close()
    return all_tasks
end

local function generate_gtg_xml_export(tasks)
    local output = {}
    table.insert(output, "<?xml version=\"1.0\" encoding=\"UTF-8\"?>")
    table.insert(output, "<tasks version=\"1.0\">")

    for _, task in ipairs(tasks) do
        table.insert(output, "  <task>")
        table.insert(output, "    <title><![CDATA[" .. task.description .. "]]></title>")
        table.insert(output, "    <status>" .. task.status .. "</status>")
        
        -- Add tags
        if #task.tags > 0 then
            table.insert(output, "    <tags>")
            for _, tag in ipairs(task.tags) do
                table.insert(output, "      <tag>" .. tag .. "</tag>")
            end
            table.insert(output, "    </tags>")
        end
        
        -- Add section as context
        if task.section and task.section ~= "" then
            table.insert(output, "    <context><![CDATA[" .. task.section .. "]]></context>")
        end
        
        -- Add indent level as priority (higher indent = lower priority)
        local priority = 3 - math.min(task.indent_level, 2)  -- 1-3 scale
        table.insert(output, "    <priority>" .. priority .. "</priority>")
        
        table.insert(output, "  </task>")
    end

    table.insert(output, "</tasks>")
    return table.concat(output, "\n")
end

local function generate_csv_export(tasks)
    local output = {}
    table.insert(output, "Title,Status,Tags,Section,Priority")

    for _, task in ipairs(tasks) do
        local tags_str = table.concat(task.tags, ",")
        local priority = 3 - math.min(task.indent_level, 2)
        local status = task.status
        
        -- Escape CSV fields
        local title = task.description:gsub(",", "\",")
        local section = task.section or ""
        section = section:gsub(",", "\",")
        
        table.insert(output, string.format("%s,%s,\"%s\",%s,%d",
            title, status, tags_str, section, priority))
    end

    return table.concat(output, "\n")
end

-- Main execution
local tasks = extract_tasks_from_file("TODO.md")

if not tasks or #tasks == 0 then
    print("No tasks found in TODO.md")
    os.exit(1)
end

print("Found " .. #tasks .. " tasks in TODO.md")

-- Generate different export formats
local xml_content = generate_gtg_xml_export(tasks)
local csv_content = generate_csv_export(tasks)

-- Write XML file (GTG native format)
local xml_file = io.open("todo_export_gtg.xml", "w")
if xml_file then
    xml_file:write(xml_content)
    xml_file:close()
    print("✓ Exported to todo_export_gtg.xml (GTG XML format)")
else
    print("✗ Could not write XML file")
end

-- Write CSV file (alternative format)
local csv_file = io.open("todo_export.csv", "w")
if csv_file then
    csv_file:write(csv_content)
    csv_file:close()
    print("✓ Exported to todo_export.csv (CSV format)")
else
    print("✗ Could not write CSV file")
end

print("\nExport completed! You can now import these files into GTG:")
print("- todo_export_gtg.xml: Native GTG XML format")
print("- todo_export.csv: CSV format (can be imported into many task managers)")

print("\nSample tasks:")
for i = 1, math.min(5, #tasks) do
    local task = tasks[i]
    print(string.format("%d. %s [%s] - Tags: %s", 
        i, task.description, task.status, table.concat(task.tags, ", ")))
end

print("\nAll tags used:")
local all_tags = {}
for _, task in ipairs(tasks) do
    for _, tag in ipairs(task.tags) do
        if not all_tags[tag] then
            all_tags[tag] = true
            print("- " .. tag)
        end
    end
end