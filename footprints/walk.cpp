// A walker on a square grid who never steps on a visited square.
// They choose at random among the free neighbours, except that they look ahead:
//   steps k : sees whether k more steps are possible after this one (k=0: no foresight)
//   room  a : sees whether the free region they'd be walking into has at least a squares
//             (counting the square stepped on; a=1: no foresight)
// If no neighbour is good enough they take one of the best, and walk on until stuck.
// Usage: walk steps|room VALUE WALKS [SEED]
// Prints: value, walks, mean steps, standard error, median, longest, mean distance from
// the start when stuck, walks that never got stuck within the step limit.
#include <algorithm>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <random>
#include <vector>
const int S = 8192, LIMIT = 4000000;
static unsigned char used[S * S];
static int seen[S * S], stamp = 0;
const int D[4] = {1, -1, S, -S};

// Size of the free region containing p, capped. Also counts each checkerboard colour
// (only meaningful when the cap is not reached).
int region(int p, int cap, int colour[2]) {
    static std::vector<int> q;
    q.clear(); q.push_back(p); seen[p] = ++stamp;
    colour[0] = colour[1] = 0;
    for (size_t i = 0; i < q.size(); i++) {
        int c = q[i];
        colour[(c % S + c / S) & 1]++;
        if ((int)q.size() >= cap) return cap;
        for (int d : D) if (!used[c + d] && seen[c + d] != stamp) {
            seen[c + d] = stamp; q.push_back(c + d);
        }
    }
    return q.size();
}

// Longest self-avoiding path from p (p itself not counted), stopping early at k.
int depth(int p, int k) {
    if (k == 0) return 0;
    int col[2], cap = 4 * k + 4, r = region(p, cap, col);
    if (r < cap) {  // colours alternate along a path, which bounds its length
        int own = col[(p % S + p / S) & 1], other = r - own;
        k = std::min(k, own > other ? 2 * other : 2 * own - 1);
        if (k == 0) return 0;
    }
    used[p] = 1;
    int best = 0;
    for (int d : D) if (!used[p + d]) {
        best = std::max(best, 1 + depth(p + d, k - 1));
        if (best >= k) break;
    }
    used[p] = 0;
    return best;
}

int main(int argc, char **argv) {
    if (argc < 4) return 1;
    bool steps = !strcmp(argv[1], "steps");
    int v = atoi(argv[2]), walks = atoi(argv[3]);
    std::mt19937_64 rng(argc > 4 ? atoi(argv[4]) : 1);
    std::vector<int> path, lengths;
    double sum = 0, sq = 0, dist = 0; int unfinished = 0;
    for (int w = 0; w < walks; w++) {
        int p = S / 2 * S + S / 2;
        path.assign(1, p); used[p] = 1;
        while (true) {
            int opt[4], n = 0, best = -1, col[2];
            for (int d : D) if (!used[p + d]) {
                int s = steps ? depth(p + d, v) : region(p + d, v, col);
                if (s > best) best = s, n = 0;
                if (s == best) opt[n++] = p + d;
            }
            if (!n) break;
            p = opt[rng() % n];
            used[p] = 1; path.push_back(p);
            int x = p % S, y = p / S;
            if ((int)path.size() > LIMIT || x < 3 || y < 3 || x > S - 4 || y > S - 4) { unfinished++; break; }
        }
        double L = path.size() - 1;
        sum += L; sq += L * L; lengths.push_back(L);
        dist += std::hypot(p % S - S / 2, p / S - S / 2);
        for (int c : path) used[c] = 0;
    }
    double m = sum / walks;
    std::sort(lengths.begin(), lengths.end());
    printf("%s %4d  walks %7d  mean %9.1f +- %.1f  median %7d  longest %8d  distance %7.1f  unfinished %d\n",
           argv[1], v, walks, m, std::sqrt((sq / walks - m * m) / walks), lengths[walks / 2],
           lengths.back(), dist / walks, unfinished);
}
