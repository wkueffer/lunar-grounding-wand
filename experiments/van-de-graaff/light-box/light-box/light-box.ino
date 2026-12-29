// Cup light and voltmeter for the bench. Arduino Uno, ADS1115 at 0x48, 0.96 inch SSD1306 display, 5 V relay module.
// Library: U8g2 by oliver. Wiring: ../../README.md, "Light box".
// AMBER = power on, waiting. GREEN = both are true:
//   1. the path current has stayed under 0.2 microamp for 1 second
//   2. a 45 volt step pushes the current that a dummy on an unbroken path would take, twice in a row.
//      Once is not enough: a wand that lands in the middle of a check can fake it
// Serial, 115200: milliseconds, nanoamps, volts, last step in nanoamps, word on the display.
// VOLTS = path current x path resistance. It means nothing without a proven path, so the number is blank in WAIT and NO PATH.
#include <Wire.h>
#include <U8x8lib.h>

// ---- set these three from your own measurements
const float R_PATH_G = 2.40;      // modules 1 to 4 added up, gigaohms
const float CAL      = 1.00;      // true current / shown current, from the 10 megohm check
const bool  RELAY_ON = HIGH;      // LOW if your relay module switches on a low signal

const byte RELAY = 7, AMBER = 5, GREEN = 6, ADS = 0x48;
const float QUIET_NA = 200, STEP_MIN = 9, STEP_MAX = 25;   // nanoamps
U8X8_SSD1306_128X64_NONAME_HW_I2C lcd(U8X8_PIN_NONE);
bool fine = false, green = false; byte quiet = 0, passes = 0; float volts = 0, stepNA = 0;

void adc(bool f) {                                         // continuous, AIN0 minus AIN1, 860 per second
  Wire.beginTransmission(ADS); Wire.write(1); Wire.write(f ? 0x0A : 0x04); Wire.write(0xE3); Wire.endTransmission();
  Wire.beginTransmission(ADS); Wire.write(0); Wire.endTransmission(); fine = f; delay(4);
}
int raw() { Wire.requestFrom((int)ADS, 2); int hi = Wire.read(); return (int16_t)((hi << 8) | Wire.read()); }

float block() {                                            // mean current over 100 ms, nanoamps. Six cycles of 60 Hz, five of 50 Hz
  for (;;) {
    long sum = 0, n = 0; bool over = false; unsigned long t = micros();
    while (micros() - t < 100000UL) { int x = raw(); sum += x; n++; if (abs(x) > 30000) over = true; delayMicroseconds(900); }
    if (fine && over) { adc(false); continue; }            // too big for the fine range: read again on the coarse one
    float v = (float)sum / n * (fine ? 7.8125e-6 : 62.5e-6);
    float na = -v / 1e5 * (fine ? 1.155 : 1.022) * 1e9 * CAL;   // 100 kilohm sense resistor; second factor = load of the ADC itself
    if (!fine && fabs(na) < 1500) adc(true);
    return na;
  }
}

void show(const char *word) {
  char b[9]; float v = fabs(volts); digitalWrite(GREEN, green); digitalWrite(AMBER, !green);
  lcd.draw2x2String(0, 0, word);
  if (word[0] == 'N' || word[0] == 'W') strcpy(b, "        "); else { dtostrf(v >= 1000 ? v / 1000 : v, 5, v >= 1000 ? 2 : 0, b); strcat(b, v >= 1000 ? " kV" : " V "); }
  lcd.draw2x2String(0, 4, b);
  Serial.print(millis()); Serial.print(','); Serial.print(volts / R_PATH_G, 1); Serial.print(','); Serial.print(volts, 0); Serial.print(','); Serial.print(stepNA, 1); Serial.print(','); Serial.println(word);
}

float third(bool on, bool &bad) {                          // 0.4 s at one level; the first 0.1 s is dropped, the bare wand charges in it. Stops at once if a drain starts
  digitalWrite(RELAY, on ? RELAY_ON : !RELAY_ON); float s = 0;
  for (byte k = 0; k < 4; k++) { float i = block(); if (fabs(i) >= QUIET_NA) { bad = true; return 0; } if (k) s += i / 3; }
  return s;
}

void setup() {
  digitalWrite(RELAY, !RELAY_ON); pinMode(RELAY, OUTPUT); pinMode(AMBER, OUTPUT); pinMode(GREEN, OUTPUT);
  Serial.begin(115200); Wire.begin(); Wire.setClock(400000); lcd.begin(); lcd.setFont(u8x8_font_chroma48medium8_r);
  adc(false); show("WAIT    ");
}

void loop() {
  float i = block(); volts = i * R_PATH_G;
  if (fabs(i) >= QUIET_NA) { quiet = passes = 0; green = false; show("DRAINING"); return; }
  if (quiet < 10) { quiet++; show(green ? "GREEN   " : "WAIT    "); return; }
  bool bad = false; float v[3];
  for (byte k = 0; k < 3; k++) { v[k] = third(k == 1, bad); if (bad) { digitalWrite(RELAY, !RELAY_ON); quiet = passes = 0; green = false; return; } }
  stepNA = v[1] - (v[0] + v[2]) / 2;
  passes = stepNA > STEP_MIN && stepNA < STEP_MAX ? min(passes + 1, 2) : 0; green = passes == 2; volts = v[0] * R_PATH_G;
  show(green ? "GREEN   " : passes ? "CHECKING" : "NO PATH ");
}
