#include <Arduino.h>
#include <WiFi.h>
#include <WiFiUdp.h>
#include <NTPClient.h>
#include <TFT_eSPI.h>
#include <ArduinoJson.h>

// Replace with your network credentials
const char* ssid = "YOUR_SSID";
const char* password = "YOUR_PASSWORD";

TFT_eSPI tft = TFT_eSPI();
WiFiUDP ntpUDP;
NTPClient timeClient(ntpUDP, "pool.ntp.org", 0, 60000);

void connectWiFi() {
  Serial.print("Connecting to ");
  Serial.println(ssid);
  WiFi.begin(ssid, password);
  unsigned long start = millis();
  while (WiFi.status() != WL_CONNECTED) {
    delay(500);
    Serial.print('.');
    if (millis() - start > 20000) {
      Serial.println("\nFailed to connect");
      return;
    }
  }
  Serial.println("\nConnected! IP: ");
  Serial.println(WiFi.localIP());
}

void setup() {
  Serial.begin(115200);
  delay(100);
  connectWiFi();

  tft.init();
  tft.setRotation(1);
  tft.fillScreen(TFT_BLACK);
  tft.setTextColor(TFT_WHITE);
  tft.setTextSize(2);
  tft.setCursor(0, 0);
  tft.println("Bhondu");

  timeClient.begin();
}

void loop() {
  timeClient.update();
  unsigned long epoch = timeClient.getEpochTime();
  time_t rawtime = (time_t)epoch;
  struct tm * ti;
  ti = localtime(&rawtime);
  char buf[32];
  strftime(buf, sizeof(buf), "%H:%M:%S", ti);

  tft.fillRect(0, 30, 240, 40, TFT_BLACK);
  tft.setCursor(0, 30);
  tft.setTextSize(3);
  tft.print(buf);

  delay(1000);
}
