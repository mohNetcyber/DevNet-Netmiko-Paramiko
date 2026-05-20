from netmiko import ConnectHandler
import logging

device = {
    'device_type': 'cisco_ios',
    'host': '192.168.2.140',
    'username': 'moh',
    'password': 'traore',
    'secret': 'traore',
}
print('=== CONFIGURATION AUTOMATIQUE ===\n')
net_connect = ConnectHandler(**device)


# ── Configuration a appliquer ───────────────────────────────────
# Liste de commandes IOS exactement comme on les taperait en CLI
config_commands = [
    'interface FastEthernet0/0',
    'description Lien WAN configure par script',
    'no shutdown',
    'interface FastEthernet1/0',
    'description Interface LAN automatisee ',
    'ip address 10.10.10.1 255.255.255.0',
    'no shutdown',
]

logging.basicConfig(filename='netmiko_debug.log', level=logging.DEBUG)
logger = logging.getLogger("netmiko")


# send_config_set() fait automatiquement :
# 1. configure terminal
# 2. Chaque commande de la liste
# 3. end (retour en mode exec)
print('Application de la configuration...')
output = net_connect.send_config_set(config_commands)
print(output)


# ── Vérification après configuration ───────────────────────────
# Bonne pratique : toujours vérifier que la config est bien appliquée
print('\n=== VERIFICATION ===')
verif = net_connect.send_command('show ip interface brief')
print(verif)
print('\n=== DESCRIPTIONS DES INTERFACES ===')
descriptions = net_connect.send_command('show interfaces description')
print(descriptions)


# ── Sauvegarde ─────────────────────────────────────────────────
# save_config() execute 'write memory' → sauvegarde dans la NVRAM
# Sans cette ligne, la config est perdue au prochain redemarrage !
print('\nSauvegarde de la configuration...')
net_connect.save_config(confirm=True)
net_connect.disconnect()
print('\n Configuration terminee et sauvegardee !')