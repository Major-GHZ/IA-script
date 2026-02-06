#!/usr/bin/env python3

import json

# Lire le fichier JSON final qui contient toutes les tâches
with open('todos_final.json', 'r') as f:
    todos = json.load(f)

print("📋 Liste complète des todos ajoutés au système :")
print("=" * 60)
print(f"Total : {len(todos)} tâches\n")

# Afficher les tâches par catégories
for i, todo in enumerate(todos, 1):
    print(f"{i:2d}. [{todo['priority'].upper()}] {todo['content']}")
    
print("\n" + "=" * 60)
print("📊 Statistiques :")
print(f"- Total des tâches : {len(todos)}")

# Compter par priorité
priorities = {'high': 0, 'medium': 0, 'low': 0}
for todo in todos:
    priorities[todo['priority']] += 1

print(f"- Priorité Haute : {priorities['high']}")
print(f"- Priorité Moyenne : {priorities['medium']}")
print(f"- Priorité Basse : {priorities['low']}")

print("\n✅ Toutes les tâches sont prêtes à être gérées !")