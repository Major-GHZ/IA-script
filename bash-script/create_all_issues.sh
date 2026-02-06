#!/bin/bash

# Script simplifié pour créer TOUTES les issues sans limite
echo "Création de toutes les issues GitHub..."

# Vérification basique
if ! command -v gh &> /dev/null; then
    echo "Erreur: GitHub CLI non installé"
    exit 1
fi

count=0
while IFS= read -r line; do
    if [[ $line =~ ^\-\ \[\ \]\ .* ]]; then
        task=$(echo "$line" | sed 's/^- \[ \] //')
        if [ -z "$task" ]; then
            continue
        fi
        
        echo "Création de l'issue $((count + 1)): $task"
        if gh issue create --title "$task" --body "Task from TODO.md" --label "enhancement"; then
            echo "✅ Succès"
        else
            echo "❌ Échec"
        fi
        echo ""
        ((count++))
        sleep 1  # Délai pour éviter les limites
    fi
done < TODO.md

echo "Terminé! $count issues créées ou tentées."