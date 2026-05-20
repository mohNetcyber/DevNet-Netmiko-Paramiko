# ── BLOC A : Imports ───────────────────────────────────────────
from netmiko import ConnectHandler # Bibliotheque de connexion reseau
from datetime import datetime # Pour horodater le fichier de rapport


# ── BLOC B : Parametres de connexion ───────────────────────────
device = {
    'device_type': 'cisco_ios', # Netmiko connait la syntaxe Cisco IOS
    'host': '192.168.2.140',# IP de R1 dans GNS3
    'username': 'moh',
    'password': 'traore',
    'secret': 'cisco123', # Mot de passe mode 'enable'
}
print('=== AUDIT DU ROUTEUR ===\n')


# ── BLOC C : Connexion SSH ──────────────────────────────────────
net_connect = ConnectHandler(**device)
# **device deplie le dict en arguments : host='...', username='...' etc.


# ── BLOC D : Execution des commandes et ecriture du rapport ────
commands = [ # Liste des commandes a executer
    'show version', # Infos systeme IOS
    'show ip interface brief', # Etat de toutes les interfaces
    'show running-config', # Configuration active
    'show ip route', # Table de routage
    'show memory statistics', # Utilisation memoire
    'show processes cpu', # Utilisation CPU
]
# Nom du fichier avec date et heure : audit_R1_20240101_143022.txt
timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
filename = f'audit_R1_{timestamp}.txt'
with open(filename, 'w') as f: # Ouvrir/creer le fichier en ecriture
    f.write(f"RAPPORT D'AUDIT - {datetime.now()}\n")
    f.write('='*50 + '\n\n')
    for cmd in commands: # Boucle sur chaque commande
        print(f"Execution : {cmd}") # Afficher la progression
        output = net_connect.send_command(cmd) # Envoyer et attendre la reponse
        f.write(f"\n{'='*50}\n")
        f.write(f'COMMANDE : {cmd}\n')
        f.write(f"{'='*50}\n")
        f.write(output + '\n') # Ecrire la sortie dans le fichier


# ── BLOC E : Deconnexion ───────────────────────────────────────
net_connect.disconnect()
print(f'\n Audit termine ! Fichier cree : {filename}')