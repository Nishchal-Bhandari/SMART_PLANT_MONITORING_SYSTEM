#include <ESP8266WiFi.h>
#include <ESP8266WebServer.h>
#include <DHT.h>

const char* ssid = "Your_WiFi_Name";
const char* password = "Your_WiFi_Password";

ESP8266WebServer server(80);

#define SOIL_PIN A0
#define DHTPIN D4
#define DHTTYPE DHT11
#define RELAY_PIN D2

DHT dht(DHTPIN, DHTTYPE);

bool pumpState = false;

void setup() {
  Serial.begin(115200);
  pinMode(RELAY_PIN, OUTPUT);
  digitalWrite(RELAY_PIN, HIGH);
  dht.begin();
  WiFi.begin(ssid, password);
  while (WiFi.status() != WL_CONNECTED) {
    delay(1000);
  }
  server.on("/", handleRoot);
  server.on("/pumpON", handlePumpON);
  server.on("/pumpOFF", handlePumpOFF);
  server.begin();
}

void loop() {
  server.handleClient();
}

void handleRoot() {
  float h = dht.readHumidity();
  float t = dht.readTemperature();
  int soil = analogRead(SOIL_PIN);
  int moisture = map(soil, 1023, 0, 0, 100);

  String html = "<!DOCTYPE html><html><head><title>Smart Plant Monitor</title></head><body>";
  html += "<h1>🌱 Smart Plant Monitoring System</h1>";
  html += "<p><b>Temperature:</b> " + String(t) + " °C</p>";
  html += "<p><b>Humidity:</b> " + String(h) + " %</p>";
  html += "<p><b>Soil Moisture:</b> " + String(moisture) + " %</p>";
  html += "<p><b>Pump Status:</b> " + String(pumpState ? "ON" : "OFF") + "</p>";
  html += "<a href=\"/pumpON\"><button>Turn Pump ON</button></a>";
  html += "<a href=\"/pumpOFF\"><button>Turn Pump OFF</button></a>";
  html += "</body></html>";

  server.send(200, "text/html", html);
}

void handlePumpON() {
  digitalWrite(RELAY_PIN, LOW);
  pumpState = true;
  server.sendHeader("Location", "/");
  server.send(303);
}

void handlePumpOFF() {
  digitalWrite(RELAY_PIN, HIGH);
  pumpState = false;
  server.sendHeader("Location", "/");
  server.send(303);
}
