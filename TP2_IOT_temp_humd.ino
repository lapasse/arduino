#include "DHT.h"
#define DHTPIN 2     
#define DHTTYPE DHT11   

DHT dht(DHTPIN, DHTTYPE);

void setup() {
  Serial.begin(9600);
  dht.begin();
}

void loop() {
  // Attendre quelques secondes entre les mesures
  delay(2000);

  // Lecture de l'humidité
  float h = dht.readHumidity();
  // Lecture de la température en Celsius
  float t = dht.readTemperature();


  // Affichage des résultats sur le moniteur série
  Serial.print("Humidité: ");
  Serial.print(h);
  Serial.print("%  |  ");
  Serial.print("Température: ");
  Serial.print(t);
  Serial.println("°C");
}
