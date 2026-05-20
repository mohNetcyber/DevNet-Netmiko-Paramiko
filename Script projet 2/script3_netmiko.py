from netmiko import ConnectHandler
from datetime import datetime
import json
import os
# ── Configuration ──────────────────────────────────────────────
ROUTEURS = [
    {"device_type": "cisco_ios", "host": "192.168.2.150",
    "username": "moh", "password": "traore", "secret": "traore", "name":
    "R1"},
    {"device_type": "cisco_ios", "host": "192.168.2.160",
    "username": "moh", "password": "traore", "secret": "traore", "name":
    "R2"},
    {"device_type": "cisco_ios", "host": "192.168.2.170",
    "username": "moh", "password": "traore", "secret": "traore", "name":
    "R3"},
]

# Commandes à collecter pour chaque routeur
COMMANDES = {
    "version": "show version",
    "interfaces": "show ip interface brief",
    "routes": "show ip route",
    "cpu": "show processes cpu sorted | include [0-9]+\.[1-9]+%",
    "memoire": "show processes memory sorted | include Crypto",
    "voisins_cdp": "show cdp neighbors",
    "config": "show running-config",
}
def collecter_infos(routeur_info):
    """Collecte toutes les informations d'un routeur."""
    nom = routeur_info.pop('name')
    donnees = {"nom": nom, "ip": routeur_info['host'],
    "timestamp": str(datetime.now()), "commandes": {}, "statut": "OK"}
    try:
        print(f"[*] Collecte sur {nom} ({routeur_info['host']})...")
        with ConnectHandler(**routeur_info) as conn:
            conn.enable()
            for cle, cmd in COMMANDES.items():
                print(f" -> {cmd}")
                donnees["commandes"][cle] = conn.send_command(cmd)
        print(f"[+] Collecte terminée pour {nom}")
    except Exception as e:
        donnees['statut'] = f'ERREUR: {e}'
        print(f"[-] Erreur sur {nom} : {e}")
    return donnees

def generer_rapport_txt(rapport):
    """Génère un rapport texte lisible."""
    ts = rapport['date'].replace(':', '-').replace(' ', '_')[:19]
    fichier = f"rapport_reseau_{ts}.txt"
    with open(fichier, 'w', encoding='utf-8') as f:
        f.write('=' * 70 + '\n')
        f.write(f" RAPPORT D'AUDIT RÉSEAU\n")
        f.write(f" Généré le : {rapport['date']}\n")
        f.write(f" Équipements audités : {len(rapport['equipements'])}\n")
        f.write('=' * 70 + '\n')
        for eq in rapport['equipements']:
            f.write(f"\n{'#'*70}\n")
            f.write(f"# Équipement : {eq['nom']} ({eq['ip']})\n")
            f.write(f"# Statut : {eq['statut']}\n")
            f.write(f"# Collecté le: {eq['timestamp']}\n")
            f.write(f"{'#'*70}\n")
            for cle, sortie in eq.get('commandes', {}).items():
                f.write(f"\n>>> {cle.upper()} <<<\n")
                f.write('-' * 40 + '\n')
                f.write(sortie + '\n')
    print(f"[+] Rapport TXT généré : {fichier}")
    return fichier

def generer_rapport_json(rapport):
    """Génère un rapport JSON (pour traitement automatique)."""
    ts = rapport['date'].replace(':', '-').replace(' ', '_')[:19]
    fichier = f"rapport_reseau_{ts}.json"
    with open(fichier, 'w', encoding='utf-8') as f:
        json.dump(rapport, f, indent=2, ensure_ascii=False)
    print(f"[+] Rapport JSON généré : {fichier}")
    return fichier

# ── Programme principal ────────────────────────────────────────
if __name__ == "__main__":
    print("=" * 55)
    print(" AUDIT RÉSEAU — COLLECTE EN COURS")
    print("=" * 55)
    rapport = {
        "date": str(datetime.now()),
        "equipements": []
    }
    for routeur in ROUTEURS:
        infos = collecter_infos(routeur.copy())
        rapport['equipements'].append(infos)
        
    # Générer les rapports
    generer_rapport_txt(rapport)
    generer_rapport_json(rapport)
    print("\n[+] Audit terminé. Rapports disponibles dans le dossier courant.")
    print(f" Fichiers : ls -la rapport_reseau_*")