#!/usr/bin/env lua

-- Exportateur pour MS Project XML
-- Crée un fichier compatible avec Microsoft Project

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
    local current_priority = 1  -- 1=High, 2=Normal, 3=Low
    
    -- Parse TODO.md format
    for line in content:gmatch("[^\r\n]+") do
        -- Detect sections
        if line:match("^## .+") then
            current_section = line:match("^## (.+)")
            
            -- Determine priority based on section
            if current_section:match("Immediate Priorities") or current_section:match("High") then
                current_priority = 1
            elseif current_section:match("Medium") then
                current_priority = 2
            elseif current_section:match("Low") then
                current_priority = 3
            end
        
        -- Extract tasks
        elseif line:match("^- %[.+%]") then
            local status, title
            
            if line:match("^- %[x%]") then
                status = 100  -- Completed
            else
                status = 0   -- Not started
            end
            
            title = line:gsub("^- %[.+%]", ""):gsub("^%s*", ""):gsub("%s*$", "")
            
            table.insert(tasks, {
                title = title,
                description = "Task from " .. current_section,
                status = status,
                priority = current_priority
            })
        end
    end
    
    return tasks
end

local function generate_msproject_xml(tasks)
    local xml = '<?xml version="1.0" encoding="UTF-8"?>\n'
    xml = xml .. '<Project xmlns="http://schemas.microsoft.com/project">\n'
    xml = xml .. '  <SaveVersion>14</SaveVersion>\n'
    xml = xml .. '  <Name>RPG IRC Bot</Name>\n'
    xml = xml .. '  <Tasks>\n'
    
    for i, task in ipairs(tasks) do
        xml = xml .. '    <Task>\n'
        xml = xml .. '      <UID>' .. i .. '</UID>\n'
        xml = xml .. '      <ID>' .. i .. '</ID>\n'
        xml = xml .. '      <Name>' .. task.title:gsub("&", "&amp;") .. '</Name>\n'
        xml = xml .. '      <Type>0</Type>\n'
        xml = xml .. '      <IsNull>0</IsNull>\n'
        xml = xml .. '      <CreateDate>' .. os.date("%Y-%m-%dT%H:%M:%S") .. '</CreateDate>\n'
        xml = xml .. '      <WBS></WBS>\n'
        xml = xml .. '      <OutlineNumber>' .. i .. '</OutlineNumber>\n'
        xml = xml .. '      <OutlineLevel>1</OutlineLevel>\n'
        xml = xml .. '      <Priority>' .. task.priority .. '</Priority>\n'
        xml = xml .. '      <Start>' .. os.date("%Y-%m-%dT08:00:00") .. '</Start>\n'
        xml = xml .. '      <Finish>' .. os.date("%Y-%m-%dT17:00:00") .. '</Finish>\n'
        xml = xml .. '      <Duration>PT8H0M0S</Duration>\n'
        xml = xml .. '      <DurationFormat>7</DurationFormat>\n'
        xml = xml .. '      <Work>PT8H0M0S</Work>\n'
        xml = xml .. '      <Stop>' .. os.date("%Y-%m-%dT17:00:00") .. '</Stop>\n'
        xml = xml .. '      <Resume>' .. os.date("%Y-%m-%dT08:00:00") .. '</Resume>\n'
        xml = xml .. '      <ResumeValid>0</ResumeValid>\n'
        xml = xml .. '      <EffortDriven>1</EffortDriven>\n'
        xml = xml .. '      <Recurring>0</Recurring>\n'
        xml = xml .. '      <OverAllocated>0</OverAllocated>\n'
        xml = xml .. '      <Estimated>0</Estimated>\n'
        xml = xml .. '      <Milestone>0</Milestone>\n'
        xml = xml .. '      <Summary>0</Summary>\n'
        xml = xml .. '      <Critical>0</Critical>\n'
        xml = xml .. '      <IsSubproject>0</IsSubproject>\n'
        xml = xml .. '      <IsSubprojectReadOnly>0</IsSubprojectReadOnly>\n'
        xml = xml .. '      <ExternalTask>0</ExternalTask>\n'
        xml = xml .. '      <FixedCostAccrual>2</FixedCostAccrual>\n'
        xml = xml .. '      <PercentComplete>' .. task.status .. '</PercentComplete>\n'
        xml = xml .. '      <PercentWorkComplete>' .. task.status .. '</PercentWorkComplete>\n'
        xml = xml .. '      <ConstraintType>0</ConstraintType>\n'
        xml = xml .. '      <CalendarUID>-1</CalendarUID>\n'
        xml = xml .. '      <ConstraintDate>1970-01-01T00:00:00</ConstraintDate>\n'
        xml = xml .. '      <LevelingDelay>0</LevelingDelay>\n'
        xml = xml .. '      <LevelingCanSplit>0</LevelingCanSplit>\n'
        xml = xml .. '      <LevelingDelayFormat>7</LevelingDelayFormat>\n'
        xml = xml .. '      <IgnoreResourceCalendar>0</IgnoreResourceCalendar>\n'
        xml = xml .. '      <HideBar>0</HideBar>\n'
        xml = xml .. '      <Rollup>0</Rollup>\n'
        xml = xml .. '      <BCWS>0</BCWS>\n'
        xml = xml .. '      <BCWP>0</BCWP>\n'
        xml = xml .. '      <ActualCost>0</ActualCost>\n'
        xml = xml .. '      <ActualWork>PT0H0M0S</ActualWork>\n'
        xml = xml .. '      <RegularWork>PT8H0M0S</RegularWork>\n'
        xml = xml .. '      <RemainingCost>0</RemainingCost>\n'
        xml = xml .. '      <RemainingWork>PT8H0M0S</RemainingWork>\n'
        xml = xml .. '      <ACWP>0</ACWP>\n'
        xml = xml .. '      <CV>0</CV>\n'
        xml = xml .. '      <Notes>' .. task.description:gsub("&", "&amp;") .. '</Notes>\n'
        xml = xml .. '      <HideBar>0</HideBar>\n'
        xml = xml .. '      <Rollup>0</Rollup>\n'
        xml = xml .. '      <BCWS>0</BCWS>\n'
        xml = xml .. '      <BCWP>0</BCWP>\n'
        xml = xml .. '    </Task>\n'
    end
    
    xml = xml .. '  </Tasks>\n'
    xml = xml .. '</Project>'
    
    return xml
end

-- Main export process
local function export_to_msproject()
    print("📤 Exporting tasks to MS Project format...")
    
    local tasks = parse_todo_md()
    if not tasks then
        return false
    end
    
    print("✅ Found " .. #tasks .. " tasks to export")
    
    local msproject_xml = generate_msproject_xml(tasks)
    
    if write_file("msproject_export.xml", msproject_xml) then
        print("✅ Successfully created MS Project export: msproject_export.xml")
        print("💡 You can now import this file into MS Project")
        return true
    else
        print("❌ Error: Could not write MS Project export file")
        return false
    end
end

-- Run export
export_to_msproject()