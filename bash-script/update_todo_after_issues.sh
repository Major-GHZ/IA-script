#!/bin/bash

# Script pour mettre à jour TODO.md après création des issues GitHub
echo "Mise à jour du TODO.md après création des issues..."

# Vérifier que nous avons les outils nécessaires
if ! command -v gh &> /dev/null; then
    echo "❌ GitHub CLI non installé - impossible de vérifier les issues existantes"
    exit 1
fi

# Créer un fichier temporaire pour le nouveau TODO
temp_file=$(mktemp)

# Lire le TODO.md original et mettre à jour les statuts
while IFS= read -r line; do
    # Si la ligne est une tâche incomplète (commence par - [ ])
    if [[ $line =~ ^\-\ \[\ \]\ .* ]]; then
        task=$(echo "$line" | sed 's/^- \[ \] //')
        
        # Vérifier si cette tâche existe déjà comme issue GitHub
        if gh issue list --state all --json title --jq ".[] | select(.title == \"$task\")" &> /dev/null; then
            # Si l'issue existe, marquer comme complète
            echo "- [x] $task" >> "$temp_file"
            echo "✅ Marqué comme complet: $task"
        else
            # Sinon, garder comme incomplet
            echo "$line" >> "$temp_file"
        fi
    else
        # Conserver les autres lignes inchangées
        echo "$line" >> "$temp_file"
    fi
done < TODO.md

# Créer le nouveau fichier TODO
echo ""
echo "Création de TODO_updated.md..."
cp "$temp_file" TODO_updated.md

# Nettoyer
echo ""
echo "✅ Mise à jour terminée!"
echo "- Fichier original: TODO.md (inchangé)"
echo "- Fichier mis à jour: TODO_updated.md"
echo ""
echo "Vous pouvez vérifier les différences avec:"
echo "diff TODO.md TODO_updated.md"

# Supprimer le fichier temporaire
rm "$temp_file"