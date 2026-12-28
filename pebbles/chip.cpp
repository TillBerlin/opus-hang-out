// Chip a flat (2D) stone at random and watch its shape.
//   g++ -O2 -o /tmp/chip chip.cpp
//   /tmp/chip DELTA ROLL ASPECT HALVINGS STONES [WOBBLE] [SEED] [draw]
// Each chip is a straight cut that removes DELTA of the stone's present area.
// With probability ROLL the cut faces a uniformly random direction (the stone
// tumbles on flat ground). Otherwise a random point of the outline is hit and
// the cut lies along the face there, give or take WOBBLE radians (sandblasting).
// With "draw", the corners of the first stone are printed instead (see draw.py).
// The stone starts as an ASPECT : 1 ellipse with 720 sides.
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <random>
#include <vector>
#include <algorithm>
using namespace std;
struct P { double x, y; };
typedef vector<P> Poly;

double area(const Poly& p) {
  double a = 0; size_t n = p.size();
  for (size_t i = 0; i < n; i++) { const P &q = p[i], &r = p[(i + 1) % n]; a += q.x * r.y - r.x * q.y; }
  return a / 2;
}
// keep the part with x*c + y*s <= h
void clip(const Poly& p, double c, double s, double h, Poly& out) {
  out.clear(); size_t n = p.size();
  for (size_t i = 0; i < n; i++) {
    const P &q = p[i], &r = p[(i + 1) % n];
    double a = q.x * c + q.y * s - h, b = r.x * c + r.y * s - h;
    if (a <= 0) out.push_back(q);
    if ((a < 0 && b > 0) || (a > 0 && b < 0)) { double t = a / (a - b); out.push_back({q.x + t * (r.x - q.x), q.y + t * (r.y - q.y)}); }
  }
}
// second moments about the centroid: signed stretch along x, and unsigned aspect ratio
void shape(const Poly& p, double& signedQ, double& aspect) {
  double A = 0, cx = 0, cy = 0, xx = 0, yy = 0, xy = 0; size_t n = p.size();
  for (size_t i = 0; i < n; i++) {
    const P &q = p[i], &r = p[(i + 1) % n]; double w = q.x * r.y - r.x * q.y;
    A += w / 2; cx += w * (q.x + r.x) / 6; cy += w * (q.y + r.y) / 6;
    xx += w * (q.x * q.x + q.x * r.x + r.x * r.x) / 12;
    yy += w * (q.y * q.y + q.y * r.y + r.y * r.y) / 12;
    xy += w * (q.x * r.y + 2 * q.x * q.y + 2 * r.x * r.y + r.x * q.y) / 24;
  }
  cx /= A; cy /= A; xx = xx / A - cx * cx; yy = yy / A - cy * cy; xy = xy / A - cx * cy;
  double d = hypot(xx - yy, 2 * xy);
  signedQ = (xx - yy) / (xx + yy);
  aspect = sqrt((xx + yy + d) / (xx + yy - d));
}
int main(int c, char** v) {
  if (c < 6) { puts("usage: chip DELTA ROLL ASPECT HALVINGS STONES [WOBBLE] [SEED] [draw]"); return 1; }
  double delta = atof(v[1]), roll = atof(v[2]), asp = atof(v[3]); int H = atoi(v[4]), S = atoi(v[5]);
  double wob = c > 6 ? atof(v[6]) : 0.15; mt19937_64 g(c > 7 ? atoi(v[7]) : 1);
  uniform_real_distribution<> U(0, 1); normal_distribution<> N(0, 1);
  int per = max(1, (int)lround(log(2.0) / -log1p(-delta)));   // chips per halving
  vector<double> q(H + 1), q2(H + 1), a(H + 1), sides(H + 1);
  for (int s = 0; s < S; s++) {
    Poly p, t; double L = sqrt(asp);
    for (int i = 0; i < 720; i++) { double w = 2 * M_PI * (i + .5) / 720; p.push_back({L * cos(w), sin(w) / L}); }
    for (int k = 0; k <= H; k++) {
      double sq, as; shape(p, sq, as);
      q[k] += sq; q2[k] += sq * sq; a[k] += as; sides[k] += p.size();
      if (c > 8 && s == 0) { for (auto& z : p) printf("%.4f,%.4f ", z.x, z.y); puts(""); }
      if (k == H) break;
      for (int j = 0; j < per; j++) {
        double th;
        if (U(g) < roll) th = 2 * M_PI * U(g);
        else {
          double tot = 0; size_t n = p.size(), i;
          for (i = 0; i < n; i++) tot += hypot(p[(i + 1) % n].x - p[i].x, p[(i + 1) % n].y - p[i].y);
          double r = U(g) * tot;
          for (i = 0; i < n - 1; i++) { r -= hypot(p[(i + 1) % n].x - p[i].x, p[(i + 1) % n].y - p[i].y); if (r < 0) break; }
          th = atan2(p[(i + 1) % n].y - p[i].y, p[(i + 1) % n].x - p[i].x) - M_PI / 2 + wob * N(g);
        }
        double C = cos(th), D = sin(th), hi = -1e9, lo = 1e9, A = area(p);
        for (auto& z : p) { double h = z.x * C + z.y * D; hi = max(hi, h); lo = min(lo, h); }
        double top = hi, w = hi - lo;
        while (top - lo > 1e-9 * w) {                          // bisect for the cut depth
          double m = (top + lo) / 2; clip(p, C, D, m, t);
          if (area(t) > (1 - delta) * A) top = m; else lo = m;
          if (top - lo < 1e-3 * (hi - top)) break;
        }
        clip(p, C, D, (top + lo) / 2, t); p.swap(t);
      }
      double A = area(p), f = sqrt(M_PI / A), mx = 0, my = 0;  // rescale so numbers stay sane
      for (auto& z : p) { mx += z.x; my += z.y; }
      mx /= p.size(); my /= p.size();
      for (auto& z : p) z = {(z.x - mx) * f, (z.y - my) * f};
    }
  }
  if (c > 8) return 0;
  puts("halvings  stretch(signed)  +-       mean aspect  sides");
  for (int k = 0; k <= H; k++) {
    double m = q[k] / S, e = sqrt(max(0.0, q2[k] / S - m * m) / S);
    printf("%5d     %9.5f     %8.5f   %7.4f    %6.1f\n", k, m, e, a[k] / S, sides[k] / S);
  }
}
