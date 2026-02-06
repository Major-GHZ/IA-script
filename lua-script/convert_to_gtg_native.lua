#!/usr/bin/env lua

-- Convertisseur de format GTG pour RPG IRC Bot
-- Convertit notre format d'export en format natif GTG

local function generate_uuid()
    local template ='xxxxxxxx-xxxx-4xxx-yxxx-xxxxxxxxxxxx'
    return string.gsub(template, '[xy]', function(c)
        local v = (c == 'x') and math.random(0, 0xf) or math.random(8, 0xb)
        return string.format('%x', v)
    end)
end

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

local function parse_export_xml(xml_content)
    local tasks = {}
    local task_id = 1
    
    -- Simple XML parsing for tasks
    for task_start in xml_content:gmatch("(<task.-</task>)") do
        local title = task_start:match('<title>(.-)</title>') or "Untitled Task"
        local description = task_start:match('<description>(.-)</description>') or "No description"
        local status = task_start:match('<status>(.-)</status>') or "Active"
        local priority = task_start:match('<priority>(.-)</priority>') or "medium"
        local context = task_start:match('<context>(.-)</context>') or "development"
        
        -- Map status to GTG status
        if status == "completed" then
            status = "Done"
        elseif status == "backlog" then
            status = "Active"
        end
        
        table.insert(tasks, {
            id = task_id,
            title = title,
            description = description,
            status = status,
            priority = priority,
            context = context
        })
        
        task_id = task_id + 1
    end
    
    return tasks
end

local function generate_gtg_native(tasks)
    local xml = '<?xml version=\'1.0\' encoding=\'UTF-8\'?>\n'
    xml = xml .. '<gtgData appVersion="0.6" xmlVersion="2">\n'
    
    -- Add taglist with common tags
    xml = xml .. '  <taglist>\n'
    xml = xml .. '    <tag id="' .. generate_uuid() .. '" name="priority_high" color="#FF0000"/>\n'
    xml = xml .. '    <tag id="' .. generate_uuid() .. '" name="priority_medium" color="#FFA500"/>\n'
    xml = xml .. '    <tag id="' .. generate_uuid() .. '" name="priority_low" color="#00FF00"/>\n'
    xml = xml .. '    <tag id="' .. generate_uuid() .. '" name="status_completed" color="#008000"/>\n'
    xml = xml .. '    <tag id="' .. generate_uuid() .. '" name="status_active" color="#0000FF"/>\n'
    xml = xml .. '    <tag id="' .. generate_uuid() .. '" name="category_gameplay" color="#FF69B4"/>\n'
    xml = xml .. '    <tag id="' .. generate_uuid() .. '" name="category_technical" color="#00FFFF"/>\n'
    xml = xml .. '  </taglist>\n'
    
    xml = xml .. '  <searchlist/>\n'
    
    -- Add tasklist
    xml = xml .. '  <tasklist>\n'
    
    -- Use existing GTG tag UUIDs for consistency
    local tag_mappings = {
        priority_high = "d6cce35c-487a-458f-bab2-9032c2621f38",
        priority_medium = "d94a87f4-c8c6-4e45-be1f-813ae510713f",
        priority_low = "ed486c8a-807e-4eb4-aa5b-27ed53e5af9a",
        status_completed = "d7e6dae7-3fe2-4ea6-a4c4-7334862e127c",
        status_active = "fea6b543-932b-42c2-a1f0-823cbafac128",
        category_gameplay = "1137d9c0-2f3e-42f0-b10e-9226ed5897a1",
        category_technical = "8c4f9eba-0bde-4ddf-aefa-72de1a3a3b55",
        category_documentation = "1618dd35-dfb6-416e-9d74-423834c1d251",
        category_community = "53ccebce-11e6-4c04-a9cc-4144945f07ab"
    }
    
    for i, task in ipairs(tasks) do
        local task_uuid = generate_uuid()
        local added_date = os.date("%Y-%m-%d")
        
        -- Determine which tags to apply
        local task_tags = {}
        
        -- Add priority tag
        if task.priority == "high" then
            table.insert(task_tags, tag_mappings.priority_high)
        elseif task.priority == "medium" then
            table.insert(task_tags, tag_mappings.priority_medium)
        else
            table.insert(task_tags, tag_mappings.priority_low)
        end
        
        -- Add status tag
        if task.status == "Done" then
            table.insert(task_tags, tag_mappings.status_completed)
        else
            table.insert(task_tags, tag_mappings.status_active)
        end
        
        -- Add category tag
        if task.context == "development" then
            table.insert(task_tags, tag_mappings.category_technical)
        elseif task.context == "documentation" then
            table.insert(task_tags, tag_mappings.category_documentation)
        elseif task.context == "community" then
            table.insert(task_tags, tag_mappings.category_community)
        else
            table.insert(task_tags, tag_mappings.category_gameplay)
        end
        
        xml = xml .. '    <task id="' .. task_uuid .. '" status="' .. task.status .. '">\n'
        xml = xml .. '      <title>' .. task.title:gsub("&", "&amp;") .. '</title>\n'
        xml = xml .. '      <content>' .. task.description:gsub("&", "&amp;") .. '</content>\n'
        xml = xml .. '      <tags>\n'
        
        -- Add all applicable tags
        for _, tag_id in ipairs(task_tags) do
            xml = xml .. '        <tag>' .. tag_id .. '</tag>\n'
        end
        
        xml = xml .. '      </tags>\n'
        xml = xml .. '      <dates>\n'
        xml = xml .. '        <added>' .. added_date .. '</added>\n'
        xml = xml .. '        <recurring_enabled>false</recurring_enabled>\n'
        xml = xml .. '        <modified>' .. added_date .. '</modified>\n'
        xml = xml .. '      </dates>\n'
        xml = xml .. '      <recurring enabled="false">\n'
        xml = xml .. '        <term>None</term>\n'
        xml = xml .. '      </recurring>\n'
        xml = xml .. '      <subtasks/>\n'
        xml = xml .. '    </task>\n'
    end
    
    xml = xml .. '  </tasklist>\n'
    xml = xml .. '</gtgData>'
    
    return xml
end

-- Main conversion process
local function convert_to_native()
    print("🔄 Converting to GTG native format...")
    
    -- Read export file
    local export_content = read_file("todo_export_gtg.xml")
    if not export_content then
        print("❌ Error: Could not read todo_export_gtg.xml")
        return false
    end
    
    -- Parse tasks
    local tasks = parse_export_xml(export_content)
    print("✅ Found " .. #tasks .. " tasks to convert")
    
    -- Generate native GTG format
    local native_xml = generate_gtg_native(tasks)
    
    -- Write to file
    if write_file("gtg_native_export.xml", native_xml) then
        print("✅ Successfully created GTG native format: gtg_native_export.xml")
        print("💡 You can now import this file into GTG")
        return true
    else
        print("❌ Error: Could not write native GTG file")
        return false
    end
end

-- Run conversion
convert_to_native()