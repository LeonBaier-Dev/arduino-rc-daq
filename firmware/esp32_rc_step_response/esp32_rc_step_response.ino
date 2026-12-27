const int CHARGE_PIN = 13; // Pin A12 Board
const int SENSE_PIN  = 32; // Pin A7 Board

void setup() {
  Serial.begin(115200);
  pinMode(CHARGE_PIN, OUTPUT);
  digitalWrite(CHARGE_PIN, LOW);
  delay(1000);
  Serial.println("Zeit_ms,Spannung_V");
}

void loop() {
  digitalWrite(CHARGE_PIN, LOW);
  delay(500);

  unsigned long startMicros = micros();
  digitalWrite(CHARGE_PIN, HIGH);

  for (int i = 0; i < 40; i++) {
    unsigned long elapsedMs = (micros() - startMicros) / 1000;
    int raw = analogRead(SENSE_PIN);
    float voltage = raw * (3.3 / 4095.0);

    Serial.print(elapsedMs);
    Serial.print(",");
    Serial.println(voltage, 3);

    delay(2);
  }

  delay(2000); 
}
