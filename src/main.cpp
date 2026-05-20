#include <Arduino.h>

#define FWD   8
#define REV   9
#define LEFT  12
#define RIGHT 11

String inputLine = "";

void setup() {
  Serial.begin(115200);
  pinMode(13, OUTPUT);

  pinMode(FWD, OUTPUT);
  pinMode(REV, OUTPUT);
  pinMode(RIGHT, OUTPUT);
  pinMode(LEFT, OUTPUT);
  digitalWrite(FWD, LOW);
  digitalWrite(REV, LOW);
  digitalWrite(RIGHT, LOW);
  digitalWrite(LEFT, LOW);

  delay(1000);

  digitalWrite(FWD, HIGH);
  delay(1000);
  digitalWrite(FWD, LOW);
}

void handleCommand(String cmd) {
  cmd.trim();
  Serial.println("Arduino Received: " + cmd);
  digitalWrite(13, HIGH);
  delay(100);
  digitalWrite(13, LOW);

  if (cmd == "LED_ON") digitalWrite(13, HIGH); 
  else if (cmd == "LED_OFF") digitalWrite(13, LOW); 
  else if (cmd == "GO") digitalWrite(FWD, HIGH);
  else if (cmd == "BACK") digitalWrite(REV, HIGH);
  else if (cmd == "LEFT") digitalWrite(LEFT, HIGH);
  else if (cmd == "RIGHT") digitalWrite(RIGHT, HIGH);
  else if (cmd == "STOP") {
    digitalWrite(FWD, LOW);
    digitalWrite(REV, LOW);
  }
  else Serial.print("Unknown command");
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

