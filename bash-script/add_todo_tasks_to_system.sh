#!/bin/bash

# Script pour extraire les tâches du TODO.md et les formater pour le système de todos
echo "Extraction des tâches du TODO.md..."

# Créer un fichier JSON pour les todos
todos_json=$(mktemp)
echo "[" > "$todos_json"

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
        id="todo-$(echo "$task" | sed 's/[^a-zA-Z0-9]/_/g' | cut -c1-20)-$count"
        
        # Ajouter au JSON (sauf pour la première entrée)
        if [ $count -gt 0 ]; then
            echo "," >> "$todos_json"
        fi
        
        # Échapper les guillemets dans le contenu
        task_escaped=$(echo "$task" | sed 's/"/\\"/g')
        
        cat <<'EOF' >> "$todos_json"
  {
    "id": "$id",
    "content": "$task_escaped",
    "status": "pending",
    "priority": "medium"
  }
EOF
        
        ((count++))
    fi
done < TODO.md

echo "" >> "$todos_json"
echo "]" >> "$todos_json"

echo ""
echo "✅ Extraction terminée!"
echo "- $count tâches extraites du TODO.md"
echo "- Fichier JSON créé: $todos_json"
echo ""
echo "Vous pouvez utiliser ce fichier pour ajouter les tâches au système avec :"
echo "todo action='write' todos=\"\$(cat $todos_json)\""

# Afficher un exemple
echo ""
echo "Exemple des 5 premières tâches :"
head -30 "$todos_json" | tail -25