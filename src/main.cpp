#include <Arduino.h>

String inputLine = "";

void setup() {
  Serial.begin(115200);

  pinMode(13, OUTPUT); // Built-in LED on many Arduino boards
}

void handleCommand(String cmd) {
  cmd.trim();

  Serial.print("Received command: [");
  Serial.print(cmd);
  Serial.println("]");

  if (cmd == "LED_ON") {
    digitalWrite(13, HIGH);
    Serial.println("Arduino received: LED_ON");
  } 
  else if (cmd == "LED_OFF") {
    digitalWrite(13, LOW);
    Serial.println("Arduino received: LED_OFF");
  }
  else if (cmd == "STOP") {
    Serial.println("Arduino received: STOP");
  }
  else {
    Serial.print("Unknown command: ");
    Serial.println(cmd);
  }
}

void loop() {
  while (Serial.available()) {
    char c = Serial.read();

    if (c == '\r') {
      continue;
    }

    if (c == '\n') {
      handleCommand(inputLine);
      inputLine = "";
    } else {
      inputLine += c;
    }
  }
}

