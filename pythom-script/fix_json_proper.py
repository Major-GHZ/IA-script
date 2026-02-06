#!/usr/bin/env python3

import json
import re

# Lire le fichier JSON original
with open('todos_from_todo.md.json', 'r') as f:
    content = f.read()

# Nettoyer le contenu - supprimer les virgules isolées et les lignes vides
lines = content.split('\n')
clean_lines = []
for line in lines:
    stripped = line.strip()
    if stripped and stripped != ',':  # Garder les lignes non vides qui ne sont pas juste des virgules
        clean_lines.append(line)

# Reconstruire le contenu nettoyé
clean_content = '\n'.join(clean_lines)

# Corriger le problème des virgules manquantes entre les objets
# Remplacer "}\n  {" par "},\n  {"
clean_content = clean_content.replace('}\n  {', '},\n  {')
clean_content = clean_content.replace('}\n {', '},\n {')

# Essayer de parser le JSON
try:
    data = json.loads(clean_content)
    
    # Vérifier que c'est une liste
    if isinstance(data, list):
        # Sauvegarder le JSON propre
        with open('todos_final.json', 'w') as f:
            json.dump(data, f, indent=2)
        
        print(f"✅ Succès ! {len(data)} tâches extraites et sauvegardées dans todos_final.json")
        print(f"\nExemple des 5 premières tâches :")
        for i, task in enumerate(data[:5]):
            print(f"{i+1}. {task['content']}")
            
        # Afficher le total
        print(f"\nTotal : {len(data)} tâches prêtes à être ajoutées au système")
    else:
        print("❌ Erreur : Le JSON ne contient pas une liste de tâches")
        
except json.JSONDecodeError as e:
    print(f"❌ Erreur de parsing JSON : {e}")
    print("\nContenu nettoyé (pour débogage) :")
    print(clean_content[:500] + "..." if len(clean_content) > 500 else clean_content)