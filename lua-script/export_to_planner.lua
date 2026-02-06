#!/usr/bin/env lua

-- Exportateur pour Planner (GNOME Planner)
-- Crée un fichier XML compatible avec l'import de Planner

local function read_file(file_path)
    local file = io.open(file_path, "r")
    if not file then return nil end
    local content = file:read("*all")
    file:close()
    return content
end

local function write_file(file_path, content)
    local file = io.open(file_path, "w")
    if not file then return false end
    file:write(content)
    file:close()
    return true
end

local function parse_todo_md()
    local content = read_file("TODO.md")
    if not content then
        print("❌ Error: Could not read TODO.md")
        return nil
    end
    
    local tasks = {}
    local current_section = ""
    local current_priority = "Normal"
    local current_category = "General"
    
    -- Parse TODO.md format
    for line in content:gmatch("[^\r\n]+") do
        -- Detect sections
        if line:match("^## .+") then
            current_section = line:match("^## (.+)")
            
            -- Determine priority based on section
            if current_section:match("Immediate Priorities") or current_section:match("High") then
                current_priority = "High"
            elseif current_section:match("Medium") then
                current_priority = "Normal"
            elseif current_section:match("Low") then
                current_priority = "Low"
            end
            
            -- Determine category based on section
            if current_section:match("Gameplay") or current_section:match("Combat") then
                current_category = "Gameplay"
            elseif current_section:match("Technical") then
                current_category = "Technical"
            elseif current_section:match("Documentation") then
                current_category = "Documentation"
            elseif current_section:match("Community") then
                current_category = "Community"
            elseif current_section:match("Monster") then
                current_category = "Monster"
            elseif current_section:match("Player") then
                current_category = "Player"
            elseif current_section:match("IRC") then
                current_category = "IRC"
            else
                current_category = "General"
            end
        
        -- Extract tasks
        elseif line:match("^- %[.+%]") then
            local status, title
            
            if line:match("^- %[x%]") then
                status = "Completed"
            else
                status = "Not Started"
            end
            
            title = line:gsub("^- %[.+%]", ""):gsub("^%s*", ""):gsub("%s*$", "")
            
            table.insert(tasks, {
                title = title,
                description = "Task from " .. current_section,
                status = status,
                priority = current_priority,
                category = current_category
            })
        end
    end
    
    return tasks
end

local function generate_planner_xml(tasks)
    local xml = '<?xml version="1.0" encoding="UTF-8"?>\n'
    xml = xml .. '<project name="RPG IRC Bot" company="Major-GHZ" version="1.0">\n'
    xml = xml .. '  <tasks>\n'
    
    for i, task in ipairs(tasks) do
        xml = xml .. '    <task id="' .. i .. '">\n'
        xml = xml .. '      <name>' .. task.title:gsub("&", "&amp;") .. '</name>\n'
        xml = xml .. '      <description>' .. task.description:gsub("&", "&amp;") .. '</description>\n'
        xml = xml .. '      <status>' .. task.status .. '</status>\n'
        xml = xml .. '      <priority>' .. task.priority .. '</priority>\n'
        xml = xml .. '      <category>' .. task.category .. '</category>\n'
        
        -- Add specific tags based on content
        if task.title:lower():match("monster") then
            xml = xml .. '      <tag>Monster</tag>\n'
        end
        if task.title:lower():match("player") then
            xml = xml .. '      <tag>Player</tag>\n'
        end
        if task.title:lower():match("irc") then
            xml = xml .. '      <tag>IRC</tag>\n'
        end
        
        xml = xml .. '      <start>' .. os.date("%Y-%m-%d") .. '</start>\n'
        xml = xml .. '      <end>' .. os.date("%Y-%m-%d") .. '</end>\n'
        xml = xml .. '    </task>\n'
    end
    
    xml = xml .. '  </tasks>\n'
    xml = xml .. '</project>'
    
    return xml
end

-- Main export process
local function export_to_planner()
    print("📤 Exporting tasks to Planner format...")
    
    local tasks = parse_todo_md()
    if not tasks then
        return false
    end
    
    print("✅ Found " .. #tasks .. " tasks to export")
    
    local planner_xml = generate_planner_xml(tasks)
    
    if write_file("planner_export.xml", planner_xml) then
        print("✅ Successfully created Planner export: planner_export.xml")
        print("💡 You can now import this file into Planner")
        return true
    else
        print("❌ Error: Could not write Planner export file")
        return false
    end
end

-- Run export
export_to_planner()