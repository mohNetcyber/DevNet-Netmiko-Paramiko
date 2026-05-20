from netmiko import ConnectHandler
import time # Module pour time.sleep() et time.strftime()
device = {
    'device_type': 'cisco_ios',
    'host': '192.168.2.140',
    'username': 'moh',
    'password': 'traore',
    'secret': 'cisco123',
}

print('=== MONITORING DES INTERFACES ===')
print('(Ctrl+C pour arrêter)\n')
net_connect = ConnectHandler(**device) # Connexion établie UNE SEULE FOIS
# On garde la connexion ouverte pendant tout le monitoring
try:
    while True: # Boucle infinie
        output = net_connect.send_command('show ip interface brief')
        timestamp = time.strftime('%H:%M:%S') # ex: '14:30:22'
        print(f'\n[{timestamp}]') # Afficher l'heure
        print(output) # Afficher l'etat des interfaces
        time.sleep(10) # Attendre 10 secondes
except KeyboardInterrupt: # L'utilisateur a appuye sur Ctrl+C
    print('\n\nMonitoring arrete par l\'utilisateur')
finally: # Execute toujours, erreur ou pas
    net_connect.disconnect() # Fermer proprement la session
    print('Deconnexion effectuee')