#!/usr/bin/env lua

-- RPG IRC Bot Project Management System
-- Complete project management with task tracking, priorities, and scheduling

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

local function parse_project_file()
    local content = read_file("irc-bot-project.planner")
    if not content then
        print("❌ Error: Could not read project file")
        return nil
    end
    
    local tasks = {}
    local current_priority = ""
    
    for line in content:gmatch("[^\r\n]+") do
        -- Skip comments and empty lines
        if line:match("^#") or line:match("^$") then
            -- Skip
        -- Detect priority sections
        elseif line:match("^%[High%]") then
            current_priority = "High"
        elseif line:match("^%[Medium%]") then
            current_priority = "Medium"
        elseif line:match("^%[Low%]") then
            current_priority = "Low"
        -- Parse tasks - new format
        elseif line:match("^%- .+") then
            local task = line:match("^%- (.+)")
            if task then
                table.insert(tasks, {
                    title = task,
                    priority = current_priority,
                    time = "8h",  -- Default time
                    dependencies = "None",
                    notes = ""
                })
            end
        end
    end
    
    return tasks
end

local function manage_project()
    print("📋 RPG IRC Bot Project Management System")
    print("========================================")
    
    local tasks = parse_project_file()
    if not tasks then
        return false
    end
    
    print("✅ Found " .. #tasks .. " tasks in the project plan")
    
    -- Organize tasks by priority
    local high_priority = {}
    local medium_priority = {}
    local low_priority = {}
    
    for _, task in ipairs(tasks) do
        if task.priority == "High" then
            table.insert(high_priority, task)
        elseif task.priority == "Medium" then
            table.insert(medium_priority, task)
        else
            table.insert(low_priority, task)
        end
    end
    
    print("\n📋 Task Breakdown:")
    print("High Priority: " .. #high_priority .. " tasks")
    print("Medium Priority: " .. #medium_priority .. " tasks")
    print("Low Priority: " .. #low_priority .. " tasks")
    
    -- Calculate total estimated time
    local total_time = 0
    for _, task in ipairs(tasks) do
        local hours = tonumber(task.time:match("(%d+)")) or 0
        total_time = total_time + hours
    end
    
    print("\n📊 Total Estimated Time: " .. total_time .. " hours")
    print("📅 Estimated Completion: " .. math.ceil(total_time / 40) .. " weeks")
    
    return true
end

-- Run project management
manage_project()