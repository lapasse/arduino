int capteurLumiere = A0; 
int valeurLumiere;      

void setup() {
  Serial.begin(9600);
}

void loop() {
  valeurLumiere = analogRead(capteurLumiere);
  Serial.print("Luminosité : ");
  Serial.println(valeurLumiere);
  delay(500); 
}
