#include <WiFi.h>
#include <HTTPClient.h>
#include "DHT.h"

// Fill these in locally. Do not commit real Wi-Fi credentials to GitHub.
const char* WIFI_SSID = "YOUR_WIFI_NAME";
const char* WIFI_PASSWORD = "YOUR_WIFI_PASSWORD";
// Use your computer LAN IP, e.g. http://192.168.1.20:5000/api/readings
const char* SERVER_URL = "http://192.168.1.20:5000/api/readings";
const char* DEVICE_ID = "esp32-sensor-01";
#define DHTPIN 4
#define DHTTYPE DHT22
DHT dht(DHTPIN, DHTTYPE);
unsigned long lastSend = 0;

void setup() {
  Serial.begin(115200);
  dht.begin();
  WiFi.begin(WIFI_SSID, WIFI_PASSWORD);
  while (WiFi.status() != WL_CONNECTED) { delay(500); Serial.print("."); }
  Serial.println("\nWi-Fi connected");
}

void loop() {
  if (millis() - lastSend < 15000) { delay(100); return; }
  lastSend = millis();
  float h = dht.readHumidity(), t = dht.readTemperature();
  if (isnan(h) || isnan(t)) { Serial.println("DHT read failed"); return; }
  if (WiFi.status() != WL_CONNECTED) { WiFi.reconnect(); return; }
  HTTPClient http;
  http.begin(SERVER_URL);
  http.addHeader("Content-Type", "application/json");
  String body = "{\"device_id\":\"" + String(DEVICE_ID) +
    "\",\"temperature_c\":" + String(t, 2) +
    ",\"humidity_pct\":" + String(h, 2) + "}";
  int code = http.POST(body);
  Serial.printf("HTTP %d\n", code);
  Serial.println(http.getString());
  http.end();
}
