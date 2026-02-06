#!/usr/bin/env python3

import os
import configparser
import shutil
import subprocess

print("🔧 Réparation Complète de GTG")
print("=" * 50)

# Chemin du fichier de configuration GTG
GTG_CONFIG_DIR = os.path.expanduser('~/.config/gtg')
GTG_CONFIG_FILE = os.path.join(GTG_CONFIG_DIR, 'gtg.cfg')
GTG_PLUGINS_DIR = os.path.expanduser('~/.local/share/gtg/plugins')

print("📋 Diagnostic et réparation en cours...")

# 1. Créer le répertoire de configuration
os.makedirs(GTG_CONFIG_DIR, exist_ok=True)

# 2. Désactiver tous les plugins problématiques
print("🔄 Désactivation des plugins...")
config = configparser.ConfigParser()

if os.path.exists(GTG_CONFIG_FILE):
    config.read(GTG_CONFIG_FILE)

if not config.has_section('plugins'):
    config.add_section('plugins')

# Désactiver tous les plugins potentiellement problématiques
plugins_to_disable = [
    'hamster',
    'evolution2',
    'tomboy',
    'bugzilla',
    'caldav',
    'signals'
]

for plugin in plugins_to_disable:
    config.set('plugins', plugin, 'False')

# Sauvegarder la configuration
with open(GTG_CONFIG_FILE, 'w') as f:
    config.write(f)

print("✅ Plugins désactivés dans la configuration")

# 3. Vérifier si le problème persiste
print("🔍 Test de GTG après désactivation des plugins...")

try:
    result = subprocess.run(
        ['gtg', '--debug'],
        capture_output=True,
        text=True,
        timeout=10
    )
    
    # Vérifier si l'erreur Hamster persiste
    if 'org.gnome.Hamster' in result.stderr:
        print("⚠️  Le plugin Hamster est toujours actif")
        print("   Essayons une approche plus agressive...")
        
        # 4. Renommer le dossier des plugins pour les désactiver complètement
        if os.path.exists(GTG_PLUGINS_DIR):
            backup_dir = GTG_PLUGINS_DIR + '_backup'
            shutil.move(GTG_PLUGINS_DIR, backup_dir)
            print(f"✅ Dossier des plugins renommé: {backup_dir}")
            print("   Tous les plugins sont maintenant désactivés")
        else:
            print("ℹ️  Aucun dossier de plugins trouvé")
    else:
        print("✅ GTG semble fonctionner sans l'erreur Hamster")
        
except subprocess.TimeoutExpired:
    print("⏳ GTG a démarré mais n'a pas terminé (probablement en attente)")
    print("   Cela peut indiquer que GTG fonctionne maintenant")
except Exception as e:
    print(f"❌ Erreur lors du test: {e}")

print("\n" + "=" * 50)
print("🎯 Solutions appliquées:")
print("1. Désactivation des plugins dans la configuration")
print("2. Renommage du dossier des plugins si nécessaire")
print("3. Création d'une configuration propre")
print()
print("📋 Prochaines étapes:")
print("1. Essayez de lancer GTG normalement: gtg")
print("2. Si ça fonctionne, vous pouvez réactiver les plugins un par un")
print("3. Pour réactiver les plugins, renommez le dossier:")
print(f"   mv {GTG_PLUGINS_DIR}_backup {GTG_PLUGINS_DIR}")
print()
print("⚠️  Si vous souhaitez utiliser Hamster plus tard:")
print("   sudo apt-get install hamster-applet")
print("   Puis réactivez-le dans la configuration")