#!/usr/bin/env lua

-- RPG IRC Bot Planner File Generator
-- Creates .planner files for project management
-- Usage: lua create_planner.lua [output_file.planner] [format]
-- Supported formats: standard, gnome, simple

local function trim(s)
    return s:match("^%s*(.-)%s*$")
end

local function write_planner_file(filename, format)
    local file = io.open(filename, "w")
    
    if format == "gnome" then
        -- GNOME Planner format (INI-style)
        file:write("# RPG IRC Bot Project - GNOME Planner Format\n")
        file:write("# Format optimized for GNOME Planner (MRProject compatible)\n")
        file:write("# Encoding: UTF-8\n")
        file:write("# Version: 1.0\n")
        file:write("# Generated: " .. os.date("%Y-%m-%d") .. "\n")
        file:write("# Project Manager: Jack Sparrow\n\n")
        
        file:write("[Project]\n")
        file:write("Name=RPG IRC Bot\n")
        file:write("Description=Complete RPG experience within IRC channels\n")
        file:write("Version=1.0.0\n")
        file:write("StartDate=2024-03-15\n")
        file:write("EndDate=2025-12-31\n")
        file:write("Status=In Progress\n")
        file:write("Priority=High\n")
        file:write("Category=Game Development\n")
        file:write("Manager=Jack Sparrow\n\n")
        
        file:write("[Resources]\n")
        file:write("Resource1=Jack Sparrow,Developer,Lead,2024-03-15,2025-12-31,100%\n")
        file:write("Resource2=Team,Developer,Team,2024-03-15,2025-12-31,100%\n\n")
        
        file:write("[Tasks]\n\n")
        
        -- Core Gameplay Phase
        file:write("# ============================================\n")
        file:write("# 🎯 PHASE 1: Core Gameplay (Q2 2024)\n")
        file:write("# ============================================\n\n")
        
        file:write("[Task]\n")
        file:write("ID=1\n")
        file:write("Name=Phase 1: Core Gameplay\n")
        file:write("Type=Phase\n")
        file:write("StartDate=2024-04-01\n")
        file:write("EndDate=2024-06-30\n")
        file:write("Duration=60d\n")
        file:write("Priority=High\n")
        file:write("Completion=0%\n")
        file:write("Resource=Jack Sparrow\n\n")
        
        -- Add core tasks
        local core_tasks = {
            {"Implement basic combat system", "2", "10d", "High", "Core gameplay feature"},
            {"Add attack/defense mechanics", "3", "2d", "High", "Basic combat logic"},
            {"Implement damage calculation", "4", "1d", "High", "Math formulas"},
            {"Add PVP functionality", "7", "8d", "High", "Player vs Player system"},
            {"Create experience and leveling system", "12", "7d", "High", "Character progression"}
        }
        
        local task_id = 2
        for _, task in ipairs(core_tasks) do
            file:write("[Task]\n")
            file:write("ID=" .. task_id .. "\n")
            file:write("Name=" .. task[1] .. "\n")
            file:write("Type=Task\n")
            file:write("Phase=1\n")
            file:write("Duration=" .. task[3] .. "\n")
            file:write("Priority=" .. task[4] .. "\n")
            file:write("Completion=0%\n")
            file:write("Resource=Jack Sparrow\n")
            file:write("Dependencies=" .. task[2] .. "\n")
            file:write("Notes=" .. task[5] .. "\n\n")
            task_id = task_id + 1
        end
        
        file:write("[Statistics]\n")
        file:write("TotalTasks=198\n")
        file:write("CompletedTasks=10\n")
        file:write("ProjectCompletion=8%\n\n")
        
    elseif format == "simple" then
        -- Simple format
        file:write("# RPG IRC Bot Project - Simple Format\n")
        file:write("# Generated: " .. os.date("%Y-%m-%d") .. "\n\n")
        
        file:write("Project: RPG IRC Bot\n")
        file:write("Manager: Jack Sparrow\n")
        file:write("Start: 2024-03-15\n")
        file:write("End: 2025-12-31\n\n")
        
        file:write("## Core Tasks\n\n")
        
        local simple_tasks = {
            {"Implement combat system", "High", "40h"},
            {"Add PVP functionality", "High", "30h"},
            {"Create experience system", "High", "25h"},
            {"Implement spell casting", "High", "35h"},
            {"Add quest system", "Medium", "40h"}
        }
        
        for _, task in ipairs(simple_tasks) do
            file:write("- [ ] " .. task[1] .. " | Priority: " .. task[2] .. " | Time: " .. task[3] .. "\n")
        end
        
    else
        -- Standard format
        file:write("# RPG IRC Bot Project Plan\n")
        file:write("# Format: [Priority] Task | Priority | Estimated Time | Dependencies | Assigned To | Notes\n")
        file:write("# Version: 1.0\n")
        file:write("# Last Updated: " .. os.date("%Y-%m-%d") .. "\n")
        file:write("# Project Manager: Jack Sparrow\n\n")
        
        file:write("# ============================================\n")
        file:write("# 🚀 VERSION 0.4.0 - CORE GAMEPLAY (Q2 2024)\n")
        file:write("# ============================================\n\n")
        
        local standard_tasks = {
            {"High", "Implement basic combat system", "40h", "None", "Core gameplay"},
            {"High", "Add PVP functionality", "30h", "Combat system", "Player vs Player"},
            {"High", "Create experience and leveling system", "25h", "None", "Character progression"},
            {"High", "Implement spell casting mechanics", "35h", "None", "Magic system"}
        }
        
        for _, task in ipairs(standard_tasks) do
            file:write("[" .. task[1] .. "] " .. task[2] .. " | " .. task[1] .. " | " .. task[3] .. " | " .. task[4] .. " | Jack Sparrow | " .. task[5] .. "\n")
        end
        
        file:write("\n# ============================================\n")
        file:write("# 📅 VERSION 0.5.0 - GAME SYSTEMS (Q4 2024)\n")
        file:write("# ============================================\n\n")
        
        local medium_tasks = {
            {"Medium", "Add quest system", "40h", "None", "Game content"},
            {"Medium", "Implement NPC interactions", "30h", "None", "Story content"},
            {"Medium", "Create item and inventory system", "25h", "None", "Game mechanics"}
        }
        
        for _, task in ipairs(medium_tasks) do
            file:write("[" .. task[1] .. "] " .. task[2] .. " | " .. task[1] .. " | " .. task[3] .. " | " .. task[4] .. " | Jack Sparrow | " .. task[5] .. "\n")
        end
    end
    
    file:write("\n# ============================================\n")
    file:write("# 🎉 PROJECT COMPLETION TARGET: Q4 2025\n")
    file:write("# ============================================\n")
    
    file:close()
    print("Planner file created: " .. filename)
    print("Format: " .. format)
end

local function main()
    local format = "standard" -- default format
    local output_file = "rpg-irc-bot.planner"
    
    if #arg >= 1 then
        output_file = arg[1]
    end
    
    if #arg >= 2 then
        format = arg[2]:lower()
    end
    
    print("Creating planner file: " .. output_file)
    print("Using format: " .. format)
    
    write_planner_file(output_file, format)
    
    print("\nFile created successfully!")
    print("You can now open it with:")
    print("- GNOME Planner: planner " .. output_file)
    print("- Text editor: nano " .. output_file)
    print("- Or import it into your favorite project management tool")
end

-- Run the main function
main()