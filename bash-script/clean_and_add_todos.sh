#!/bin/bash

# Script pour nettoyer le JSON et ajouter toutes les tâches
echo "Nettoyage du fichier JSON..."

# Créer un nouveau fichier JSON propre
clean_file="todos_clean.json"
echo "[" > "$clean_file"

# Lire le fichier original et nettoyer
first=true
while IFS= read -r line; do
    # Ignorer les lignes vides et les virgules isolées
    if [[ -z "$line" ]] || [[ "$line" == "," ]]; then
        continue
    fi
    
    # Ajouter une virgule avant si ce n'est pas la première entrée
    if [ "$first" = false ]; then
        echo "," >> "$clean_file"
    else
        first=false
    fi
    
    # Ajouter la ligne
    echo "$line" >> "$clean_file"
done < todos_from_todo.md.json

# Fermer le JSON
echo "" >> "$clean_file"
echo "]" >> "$clean_file"

echo "✅ Fichier JSON nettoyé: $clean_file"
echo ""
echo "Le fichier contient maintenant $(grep -c "\"id\"" "$clean_file") tâches"
echo ""
echo "Vous pouvez maintenant ajouter toutes les tâches avec :"
echo "todo action='write' todos='$(cat "$clean_file")'"