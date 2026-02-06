#!/usr/bin/env lua

-- RPG IRC Bot Planner File Converter
-- Converts .planner files to CSV, JSON, and Markdown formats
-- Usage: lua convert_planner.lua input.planner output.format

local function trim(s)
    return s:match("^%s*(.-)%s*$")
end

local function split(s, delimiter)
    local result = {}
    for match in (s..delimiter):gmatch("(.-)"..delimiter) do
        table.insert(result, trim(match))
    end
    return result
end

local function parse_planner_line(line)
    -- Skip comments and empty lines
    if line:match("^#") or line:match("^%s*$") then
        return nil
    end
    
    -- Extract priority marker
    local priority_marker = line:match("^%[([^%]]+)%]")
    if not priority_marker then
        return nil
    end
    
    -- Remove priority marker from line
    local content = line:gsub("^%[([^%]]+)%]%s*", "")
    
    -- Split by pipe delimiter
    local parts = split(content, "|")
    
    if #parts >= 5 then
        return {
            priority_marker = priority_marker,
            task = parts[1],
            priority = parts[2],
            time = parts[3],
            dependencies = parts[4],
            assigned_to = parts[5],
            notes = parts[6] or ""
        }
    end
    
    return nil
end

local function read_planner_file(filename)
    local tasks = {}
    local file = io.open(filename, "r")
    
    if not file then
        print("Error: Could not open file " .. filename)
        return nil
    end
    
    for line in file:lines() do
        local task = parse_planner_line(line)
        if task then
            table.insert(tasks, task)
        end
    end
    
    file:close()
    return tasks
end

local function write_csv(tasks, filename)
    local file = io.open(filename, "w")
    
    -- Write CSV header
    file:write("Priority Marker,Task,Priority,Time,Dependencies,Assigned To,Notes\n")
    
    -- Write tasks
    for _, task in ipairs(tasks) do
        file:write(string.format("%s,\"%s\",%s,%s,\"%s\",\"%s\",\"%s\"\n",
            task.priority_marker,
            task.task:gsub("\"", "\"\""),
            task.priority,
            task.time,
            task.dependencies:gsub("\"", "\"\""),
            task.assigned_to:gsub("\"", "\"\""),
            task.notes:gsub("\"", "\"\"")
        ))
    end
    
    file:close()
    print("CSV file written to: " .. filename)
end

local function write_json(tasks, filename)
    local file = io.open(filename, "w")
    
    file:write("{\n")
    file:write("  \"version\": \"1.0\",\n")
    file:write("  \"last_updated\": \"2024-03-15\",\n")
    file:write("  \"project\": \"RPG IRC Bot\",\n")
    file:write("  \"tasks\": [\n")
    
    for i, task in ipairs(tasks) do
        file:write("    {\n")
        file:write(string.format("      \"priority_marker\": \"%s\",\n", task.priority_marker))
        file:write(string.format("      \"task\": \"%s\",\n", task.task:gsub("\"", "\\\"")))
        file:write(string.format("      \"priority\": \"%s\",\n", task.priority))
        file:write(string.format("      \"time\": \"%s\",\n", task.time))
        file:write(string.format("      \"dependencies\": \"%s\",\n", task.dependencies:gsub("\"", "\\\"")))
        file:write(string.format("      \"assigned_to\": \"%s\",\n", task.assigned_to:gsub("\"", "\\\"")))
        file:write(string.format("      \"notes\": \"%s\"\n", task.notes:gsub("\"", "\\\"")))
        
        if i < #tasks then
            file:write("    },\n")
        else
            file:write("    }\n")
        end
    end
    
    file:write("  ]\n")
    file:write("}\n")
    
    file:close()
    print("JSON file written to: " .. filename)
end

local function write_markdown(tasks, filename)
    local file = io.open(filename, "w")
    
    file:write("# RPG IRC Bot Project Plan - Markdown Export\n\n")
    file:write("## Summary\n\n")
    file:write(string.format("- Total Tasks: %d\n", #tasks))
    file:write("- Generated: 2024-03-15\n\n"))
    
    -- Group tasks by priority
    local priorities = {High = {}, Medium = {}, Low = {}, Completed = {}}
    
    for _, task in ipairs(tasks) do
        if priorities[task.priority_marker] then
            table.insert(priorities[task.priority_marker], task)
        else
            if task.priority == "High" then
                table.insert(priorities.High, task)
            elseif task.priority == "Medium" then
                table.insert(priorities.Medium, task)
            elseif task.priority == "Low" then
                table.insert(priorities.Low, task)
            elseif task.priority_marker == "Completed" then
                table.insert(priorities.Completed, task)
            end
        end
    end
    
    -- Write completed tasks
    if #priorities.Completed > 0 then
        file:write("## ✅ Completed Tasks\n\n")
        file:write("| Task | Time | Assigned To | Notes |\n")
        file:write("|------|------|-------------|-------|\n")
        
        for _, task in ipairs(priorities.Completed) do
            file:write(string.format("| %s | %s | %s | %s |\n", 
                task.task, task.time, task.assigned_to, task.notes))
        end
        file:write("\n")
    end
    
    -- Write high priority tasks
    if #priorities.High > 0 then
        file:write("## 🔴 High Priority Tasks\n\n")
        file:write("| Task | Time | Dependencies | Assigned To | Notes |\n")
        file:write("|------|------|--------------|-------------|-------|\n")
        
        for _, task in ipairs(priorities.High) do
            file:write(string.format("| %s | %s | %s | %s | %s |\n", 
                task.task, task.time, task.dependencies, task.assigned_to, task.notes))
        end
        file:write("\n")
    end
    
    -- Write medium priority tasks
    if #priorities.Medium > 0 then
        file:write("## 🟡 Medium Priority Tasks\n\n")
        file:write("| Task | Time | Dependencies | Assigned To | Notes |\n")
        file:write("|------|------|--------------|-------------|-------|\n")
        
        for _, task in ipairs(priorities.Medium) do
            file:write(string.format("| %s | %s | %s | %s | %s |\n", 
                task.task, task.time, task.dependencies, task.assigned_to, task.notes))
        end
        file:write("\n")
    end
    
    -- Write low priority tasks
    if #priorities.Low > 0 then
        file:write("## 🟢 Low Priority Tasks\n\n")
        file:write("| Task | Time | Dependencies | Assigned To | Notes |\n")
        file:write("|------|------|--------------|-------------|-------|\n")
        
        for _, task in ipairs(priorities.Low) do
            file:write(string.format("| %s | %s | %s | %s | %s |\n", 
                task.task, task.time, task.dependencies, task.assigned_to, task.notes))
        end
        file:write("\n")
    end
    
    file:close()
    print("Markdown file written to: " .. filename)
end

local function main()
    if #arg < 2 then
        print("Usage: lua " .. arg[0] .. " input.planner output.format")
        print("Supported formats: csv, json, md (markdown)")
        print("Example: lua convert_planner.lua rpg-irc-bot.planner rpg-irc-bot.csv")
        return
    end
    
    local input_file = arg[1]
    local output_file = arg[2]
    
    print("Reading planner file: " .. input_file)
    local tasks = read_planner_file(input_file)
    
    if not tasks or #tasks == 0 then
        print("No tasks found in the planner file.")
        return
    end
    
    print(string.format("Found %d tasks in the planner file.", #tasks))
    
    -- Determine output format from file extension
    local extension = output_file:match(".+%.(.+)$"):lower()
    
    if extension == "csv" then
        write_csv(tasks, output_file)
    elseif extension == "json" then
        write_json(tasks, output_file)
    elseif extension == "md" then
        write_markdown(tasks, output_file)
    else
        print("Unsupported output format: " .. extension)
        print("Supported formats: csv, json, md")
    end
end

-- Run the main function
main()