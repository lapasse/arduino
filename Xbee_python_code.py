import serial
import time
import paho.mqtt.client as mqtt

#Configuration MQTT
MQTT_BROKER = "localhost"
MQTT_PORT = 1883
MQTT_TOPIC = "capteur/xbee"

#Configuration du port serie
port = "/dev/serial0"
baudrate = 9600

#Initiation du client MQTT
client = mqtt.Client()

try :
	#Connexion au broker Mosquitto
	client.connect(MQTT_BROKER,MQTT_PORT, 60)
	#Demarre le thread réseau en arrière plan 
	print(f"Connecté au broker MQTT {MQTT_BROKER}")
	
# Intialisation de la connexion 
	ser = serial.Serial(port,baudrate=baudrate,timeout=1)
	print(f"Connecté au port {port} à {baudrate} baud.")

	while True:
#Vérifier si les donée sont en attente 
		if ser.in_waiting > 0:
#Lecture de la ligne reçue
			donnee_brute = ser.readline ()
#Décodage (on retire les espaces et les caractères de fin de ligne)
			try:
				message = donnee_brute.decode('utf-8').strip()
				if message:
					print(f"Reçu: {message}")
# Envoi ver Mosquitto
					client.publish(MQTT_TOPIC, message)
					print(f"Publié sur MQTT : {MQTT_TOPIC} -> {message}")
			except UnicodeDecodeError:
				print("Erreur de décodage des donées reçue.")
		time.sleep(0.1) #petite pause pour liberer le brocesseur 

except KeybordInterrupt:
	print("\nArrêt du programme...")
finally:
	ser.close()
	client.loop_stop()
	client.disconnect()
	print("Connexion fermées.")

