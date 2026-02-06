#!/bin/bash

# Script pour extraire les tâches du TODO.md et créer un JSON valide
echo "Extraction des tâches du TODO.md..."

# Créer un fichier JSON pour les todos
output_file="todos_from_todo.md.json"
echo "[" > "$output_file"

count=0
while IFS= read -r line; do
    # Si la ligne est une tâche incomplète (commence par - [ ])
    if [[ $line =~ ^\-\ \[\ \]\ .* ]]; then
        task=$(echo "$line" | sed 's/^- \[ \] //')
        
        # Skip empty tasks
        if [ -z "$task" ]; then
            continue
        fi
        
        # Créer un ID unique
        id="todo-$(echo "$task" | sed 's/[^a-zA-Z0-9]/_/g' | cut -c1-30)-$count"
        
        # Ajouter une virgule avant si ce n'est pas la première entrée
        if [ $count -gt 0 ]; then
            echo "," >> "$output_file"
        fi
        
        # Échapper les guillemets et caractères spéciaux
        task_escaped=$(echo "$task" | sed 's/"/\\"/g' | sed 's/\\/\\\\/g')
        
        # Écrire la tâche au format JSON
        echo "  {" >> "$output_file"
        echo "    \"id\": \"$id\"," >> "$output_file"
        echo "    \"content\": \"$task_escaped\"," >> "$output_file"
        echo "    \"status\": \"pending\"," >> "$output_file"
        echo "    \"priority\": \"medium\"" >> "$output_file"
        echo "  }" >> "$output_file"
        
        ((count++))
    fi
done < TODO.md

echo "" >> "$output_file"
echo "]" >> "$output_file"

echo ""
echo "✅ Extraction terminée!"
echo "- $count tâches extraites du TODO.md"
echo "- Fichier JSON créé: $output_file"
echo ""
echo "Vous pouvez maintenant ajouter ces tâches au système avec :"
echo "todo action='write' todos='$(cat $output_file)'"
echo ""
echo "Les 5 premières tâches extraites :"
head -30 "$output_file" | tail -25