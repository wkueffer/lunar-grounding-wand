// Runs the real light-box.ino against a model of the bench, so its rules are tested before anything is built.
// clang++ -O2 -std=c++17 -o /tmp/bench_sim bench_sim.cpp && /tmp/bench_sim
#include <cstdio>
#include <cstdint>
#include <cstring>
#include <cmath>
#include <random>
#include <string>
#include <vector>
#include <algorithm>
typedef uint8_t byte;
enum { LOW = 0, HIGH = 1, OUTPUT = 1 };
std::mt19937 rng(1);
template <class A, class C> int min(A a, C b) { return a < b ? a : b; }
double U(double a, double b) { return std::uniform_real_distribution<double>(a, b)(rng); }
struct Bench {                                   // the rig, 50 microseconds per step
  double C = 206e-12, R1 = .6e9, R23 = 1.2e9, R4 = .6e9, leak = 1e18, strike = 90, out = 60, CL = 4.7e-9, belt = 0, mains = 5e-9;
  double Cw = 20e-12, Ct = 5e-12, Cp = 10e-12;   // stray capacitance of wand lead, tip and pad: assumed
  double V0 = 0, in = 0, off = 1e9;              // start volts, time the wand goes in and comes out
  bool openClip = false, shortSense = false, openSense = false, deadLamp = false;
  double t = 0, Vd, Vw, Vt, Vp, Vl = 0, Vm = 0, I = 0; int flashes = 0; bool relay = false;
  void start() { Vd = V0; Vw = Vt = openClip ? 0 : V0; Vp = 0; }
  void step(double dt) {
    bool touch = t >= in && t < off; double src = relay ? 45 : 0, i1 = openClip ? 0 : (Vd - Vw) / R1, i2 = (Vw - Vt) / R23, i4 = (Vp - Vl - Vm - src) / R4;
    Vd += dt * (-i1 + belt - Vd / leak) / C; Vw += dt * (i1 - i2) / Cw;
    if (touch) { double v = (Vt * Ct + Vp * Cp) / (Ct + Cp); v += dt * (i2 - i4) / (Ct + Cp); Vt = Vp = v; } else { Vt += dt * i2 / Ct; Vp += dt * -i4 / Cp; }
    Vl += dt * i4 / CL; Vm += dt * i4 / 50e-6; I = -i4;           // I: current out of the box and up the path
    double s = deadLamp ? 200 : strike, o = deadLamp ? 140 : out; if (fabs(Vl) >= s) { Vl = copysign(o, Vl); if (!deadLamp) flashes++; }
    t += dt;
  }
  double volts() {                               // across the sense resistor, AIN0 minus AIN1
    if (shortSense) return 0; if (openSense) return fabs(I) > 1e-9 ? copysign(1.6, -I) : -I * 5e6;
    return std::clamp(-(I + mains * sin(2 * M_PI * 60 * t)) * 1e5, -1.6, 1.6);
  }
} B;
void run(double s) { double e = B.t + s; while (B.t < e - 1e-9) B.step(5e-5); }
unsigned long micros() { return B.t * 1e6; } unsigned long millis() { return B.t * 1e3; }
void delay(int ms) { run(ms * 1e-3); } void delayMicroseconds(int u) { run(u * 1e-6); }
int pins[20]; void pinMode(int, int) {} void digitalWrite(int p, int v) { pins[p] = v; if (p == 7) B.relay = v; }
struct W { int reg = 0, n = 0, hi = 0, r = 0, val = 0; bool fine = false; std::vector<int> b;
  void begin() {} void setClock(long) {} void beginTransmission(int) { b.clear(); } void write(int x) { b.push_back(x); }
  void endTransmission() { if (b.size() == 3 && b[0] == 1) fine = (b[1] & 0x0E) == 0x0A; }
  void requestFrom(int, int) { run(2e-4); double lsb = fine ? 7.8125e-6 : 62.5e-6, load = fine ? 1 / 1.155 : 1 / 1.022;
    double x = B.volts() * load / lsb + std::normal_distribution<double>(0, 1)(rng) + 1; val = std::clamp((int)lround(x), -32768, 32767); r = 0; }
  int read() { return r++ ? val & 255 : (val >> 8) & 255; } } Wire;
struct S { void begin(long) {} template <class T> void print(T, int = 0) {} template <class T> void println(T) {} } Serial;
std::string word_, num_;
struct U8X8_SSD1306_128X64_NONAME_HW_I2C { U8X8_SSD1306_128X64_NONAME_HW_I2C(int) {} void begin() {} void setFont(int) {}
  void draw2x2String(int, int y, const char *s) { (y ? num_ : word_) = s; run(8e-3); } };
enum { U8X8_PIN_NONE = 0, u8x8_font_chroma48medium8_r = 0 };
char *dtostrf(double v, int w, int p, char *b) { sprintf(b, "%*.*f", w, p, v); return b; }
#define Wire_h
#include "ino_body.h"
struct R { double tg = -1, vg = 0; int fl = 0; std::string last; double err = 0, s0 = 1e9, s1 = -1e9, d1 = 0, d2 = 0, miss = 0; };
R trial(Bench b, double T) {                      // T seconds after contact. tg = seconds from contact to green
  B = b; quiet = passes = 0; green = false; fine = false; volts = 0; memset(pins, 0, sizeof pins); B.start(); setup(); R r; double e = b.in + T;
  stepNA = 0; while (B.t < e) { double before = B.Vd, ts = B.t; loop(); if (ts > b.in + .2 && B.t - ts > 1) { r.s0 = std::min(r.s0, (double)stepNA); r.s1 = std::max(r.s1, (double)stepNA); } if (word_ == "DRAINING" && B.t > b.in + .4 && B.t < b.off) r.err = std::max(r.err, fabs(fabs(volts) - fabs((before + B.Vd) / 2)));
    if (word_ == "DRAINING" && B.t > b.in + .2) { r.d2 = r.d1; r.d1 = fabs(volts); }
    if (pins[GREEN] && r.tg < 0 && B.t > b.in) { r.tg = B.t - b.in; r.vg = fabs(B.Vd); } }
  { double V = fabs(B.Vd), lo = std::min(r.d1, r.d2), hi = std::max(r.d1, r.d2); r.miss = std::max({0., lo - V, V - hi}); }   // pulled early: is the volts left between the last two readings?
  r.fl = B.flashes; r.last = word_ + num_; return r;
}
void go(const char *name, Bench b, double T, int N = 200) {
  int g = 0, f = 0; double t0 = 1e9, t1 = 0, v = 0, er = 0, mi = 0, a = 1e9, z = -1e9; R r;
  for (int k = 0; k < N; k++) { b.in = U(3, 6); if (b.off < 1e8) b.off = b.in + 1; r = trial(b, T); if (r.tg >= 0) { g++; t0 = std::min(t0, r.tg); t1 = std::max(t1, r.tg); v = std::max(v, r.vg); } er = std::max(er, r.err); mi = std::max(mi, r.miss); a = std::min(a, r.s0); z = std::max(z, r.s1); f = r.fl; }
  printf("%-44s green in %2d of %d", name, g, N); if (g) printf(", %.1f to %.1f s after contact, at most %.0f V left", t0, t1, v); if (er) printf(", meter off by at most %.0f V", er); if (b.off < 1e8) printf(", volts left outside the last two readings by at most %.0f V", mi); if (a < 1e8) printf(" | step %.1f to %.1f nA", a, z); printf(" | %d flashes | ends on %s\n", f, r.last.c_str());
}
int main() {
  Bench b; char s[80];
  for (double V : {6e3, 12e3, 18e3, 24e3}) { Bench x = b; x.V0 = -V; sprintf(s, "good path, %.0f kV", V / 1e3); go(s, x, 12); }
  Bench x = b; x.V0 = 24e3; go("good path, 24 kV, dome positive", x, 12);
  x = b; go("good path, dummy not charged", x, 8);
  x = b; x.V0 = -24e3; x.deadLamp = true; go("good path, 24 kV, counting lamp dead", x, 12);
  x = b; x.V0 = -24e3; x.C = 250e-12; x.R1 *= 1.05; x.R23 *= 1.05; x.R4 *= 1.05; go("24 kV, 250 pF, resistors 5 percent high", x, 12);
  x = b; x.V0 = -24e3; x.C = 180e-12; x.R1 *= .95; x.R23 *= .95; x.R4 *= .95; go("24 kV, 180 pF, resistors 5 percent low", x, 12);
  x = b; x.V0 = -24e3; x.mains = 50e-9; go("24 kV, ten times the mains pickup", x, 12);
  x = b; x.V0 = -24e3; x.Cw = 60e-12; go("24 kV, wand lead stores three times as much", x, 12);
  puts("The rest must never turn green:");
  x = b; x.in = 1e9; x.V0 = -24e3; { B = x; R r; int g = 0; for (int k = 0; k < 20; k++) { x.in = 1e6; Bench y = x; B = y; B.start(); quiet = passes = 0; green = false; memset(pins, 0, sizeof pins); setup(); while (B.t < 30) { loop(); if (pins[GREEN]) g = 1; } } printf("%-44s %s in 20 runs of 30 s\n", "wand parked, dummy at 24 kV", g ? "TURNED GREEN" : "never green"); }
  x = b; x.V0 = -12e3; x.openClip = true; go("path open at the dummy, 12 kV", x, 15);
  x.Cw = 60e-12; go("same, wand lead stores three times as much", x, 15);
  x = b; x.V0 = -12e3; x.off = 0; go("wand pulled out after 1 s, 12 kV", x, 15);
  x = b; x.V0 = -24e3; x.off = 0; go("wand pulled out after 1 s, 24 kV", x, 15);
  x = b; x.V0 = -12e3; x.shortSense = true; go("sense resistor shorted, 12 kV", x, 15);
  x = b; x.shortSense = true; go("sense resistor shorted, not charged", x, 15);
  x = b; x.V0 = -12e3; x.openSense = true; go("sense resistor open, 12 kV", x, 15);
  x = b; x.V0 = -24e3; x.belt = -5e-6; go("motor left on, 5 microamps", x, 15);
}
