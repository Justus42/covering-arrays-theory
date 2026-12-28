// Data part 1: outer Baer lines, pencil of Baer subplanes through the origin, free points and
// free Baer sublines for the arcs K(u) of real DD selections (p = 7) and of their subselections.
// Usage: zeugen <witness file> [subsets]
#include "geo.h"
using namespace geo;

struct Sel { std::string name; std::vector<M2> D, A, B; std::vector<int> m; };

std::vector<Sel> read_sel(const char *fn) {
  std::vector<Sel> out;
  FILE *f = fopen(fn, "r");
  if (!f) { perror(fn); exit(1); }
  char line[8192];
  while (fgets(line, sizeof line, f)) {
    if (line[0] == '#' || line[0] == '\n') continue;
    Sel s;
    char *p = strstr(line, ": ");  // names may contain ':' (e.g. andre:5@2,4_14)
    if (!p) continue;
    s.name = std::string(line, p - line);
    p++;
    int d, a, n;
    while (sscanf(p, " %d/%d%n", &d, &a, &n) == 2) {
      M2 D = dec(d), A = dec(a);
      s.D.push_back(D); s.A.push_back(A); s.B.push_back(mmul(A, D)); s.m.push_back(slope_of(D));
      p += n;
    }
    out.push_back(s);
  }
  fclose(f);
  return out;
}

bool check_dd(const Sel &s) {
  int n = (int)s.D.size();
  for (int i = 0; i < n; i++)
    for (int j = i + 1; j < n; j++) {
      if (s.m[i] == s.m[j]) return false;
      if (!mdet(msub(s.A[i], s.A[j])) || !mdet(msub(s.B[i], s.B[j]))) return false;
      if (!mdet(s.A[i])) return false;
    }
  for (int i = 0; i < n; i++)
    for (int j = i + 1; j < n; j++)
      for (int k = j + 1; k < n; k++) {
        M2 D[3] = {s.D[i], s.D[j], s.D[k]}, B[3] = {s.B[i], s.B[j], s.B[k]};
        if (!dd6(D, B)) return false;
      }
  return true;
}

std::vector<std::array<int, 2>> ureps() {
  std::vector<std::array<int, 2>> r;
  for (int k = 0; k < 7; k++) r.push_back({1, k});
  r.push_back({0, 1});
  return r;
}

struct Stats {
  int arc_ok = 0, zb_ok = 0, trace_ok = 0;
  std::map<int, int> outer_size, outer_maxconc, outer_fullpencil;
  std::map<int, int> nonzb_planes;       // number of pencil subplanes (of 8) with a secant
  std::map<int, int> b0free;             // number of free points on b0
  std::map<int, int> nfree, nsub;
  long long vert_pencil = 0;             // total secant lines of the pencil subplanes
  int satzF_agree = 0, satzF_free = 0;
};

int main(int argc, char **argv) {
  init_plane();
  setvbuf(stdout, nullptr, _IOLBF, 0);
  if (argc < 2) { fprintf(stderr, "usage\n"); return 1; }
  bool subsets = argc > 2;
  auto sels = read_sel(argv[1]);
  auto lams = lam_reps();
  std::vector<std::vector<int>> BL(8);
  for (int i = 0; i < 8; i++) BL[i] = baer_lines(lams[i]);
  int vinf = pidx(VINF);
  // b0 = Pi_0 cap Pi_1 minus V: [s:0:1], [1:0:0]
  std::vector<int> b0;
  for (int s = 0; s < 7; s++) b0.push_back(pidx(V3{fe(s, 0), 0, 1}));
  b0.push_back(pidx(V3{1, 0, 0}));
  // Pi_0 points other than V (for pencil statistics of outer lines)
  auto P0 = baer_points(1), P1 = baer_points(TH);
  auto us = ureps();
  Rng rng(20261228);

  printf("Zeugen: Bogen K(u) je u in PG(1,7) (8 Vertreter), Baer-Buendel Pi_lam (8 Teilebenen durch 0)\n");
  for (auto &s0 : sels) {
    std::vector<Sel> work = {s0};
    if (subsets) {  // random subselections of sizes n-2, n-4 (3 each)
      for (int drop : {2, 4})
        for (int r = 0; r < 3; r++) {
          Sel t = s0; t.name = s0.name + "-" + std::to_string(drop) + "." + std::to_string(r);
          for (int k = 0; k < drop; k++) {
            int i = rng.below((int)t.D.size());
            t.D.erase(t.D.begin() + i); t.A.erase(t.A.begin() + i); t.B.erase(t.B.begin() + i); t.m.erase(t.m.begin() + i);
          }
          work.push_back(t);
        }
    }
    for (auto &s : work) {
      bool dd = check_dd(s);
      int n = (int)s.D.size();
      Stats st;
      // pair forms: Z(m,j) = #{u in PG(1,7): u dA || u dB}
      std::map<int, int> Zdist;
      for (int i = 0; i < n; i++)
        for (int j = i + 1; j < n; j++) {
          M2 dA = msub(s.A[i], s.A[j]), dB = msub(s.B[i], s.B[j]);
          int z = 0;
          for (auto u : us) {
            auto x = vm(u, dA), y = vm(u, dB);
            if (md(x[0] * y[1] - x[1] * y[0]) == 0) z++;
          }
          Zdist[z]++;
        }
      // pencil rotation: (A_m, B_m) -> (A_m E_m, B_m E_m), E_m = a' I + b' N D_m, 1/lam = a' + b' theta
      int rot_dd = 0, rot_spread = 0;
      for (int li = 0; li < 8; li++) {
        int il = INV[lams[li]], a1 = re(il), b1 = im(il);
        Sel t = s;
        for (int i = 0; i < n; i++) {
          M2 E = madd(mk(a1, 0, 0, a1), msc(s.D[i], b1 * NN));
          t.A[i] = mmul(s.A[i], E); t.B[i] = mmul(t.A[i], s.D[i]);
          if (enc(t.B[i]) != enc(mmul(s.B[i], E))) { fprintf(stderr, "E kommutiert nicht\n"); return 1; }
        }
        bool tri = true, spr = true;
        for (int i = 0; i < n; i++)
          for (int j = i + 1; j < n; j++) {
            if (!mdet(msub(t.A[i], t.A[j]))) spr = false;
            for (int k = j + 1; k < n; k++) {
              M2 D3[3] = {t.D[i], t.D[j], t.D[k]}, B3[3] = {t.B[i], t.B[j], t.B[k]};
              if (!dd6(D3, B3)) tri = false;
            }
          }
        rot_dd += tri; rot_spread += spr;
      }
      for (auto u : us) {
        std::vector<int> K = {vinf};
        for (int i = 0; i < n; i++) {
          auto v = vm(u, s.A[i]);
          K.push_back(kpoint(s.m[i], v[0], v[1]));
        }
        ArcInfo ai = analyse(K);
        st.arc_ok += ai.arc;
        // pencil subplanes: secant lines
        int nonzb = 0;
        bool zb01 = true;
        for (int li = 0; li < 8; li++) {
          int secs = 0;
          for (int l : BL[li]) if (ai.cnt[l] >= 2) secs++;
          if (secs) nonzb++;
          if ((li == 0 || lams[li] == TH) && secs) zb01 = false;
          st.vert_pencil += secs;
        }
        st.zb_ok += zb01;
        st.nonzb_planes[nonzb]++;
        // Satz F per slice: (1) b0 free  (2) no pencil subplane has a secant  (3) no pair with u dA || u dB
        bool c3 = true;
        for (int i = 0; i < n && c3; i++)
          for (int j = i + 1; j < n && c3; j++) {
            auto x = vm(u, msub(s.A[i], s.A[j])), y = vm(u, msub(s.B[i], s.B[j]));
            if (md(x[0] * y[1] - x[1] * y[0]) == 0) c3 = false;
          }
        bool c1 = true;
        for (int p : b0) if (ai.sec[p] != 0) c1 = false;
        bool c2 = nonzb == 0;
        st.satzF_agree += (c1 == c2 && c2 == c3);
        st.satzF_free += c1;
        // trace formula: Pi_lam-line through K-point of label m <-> u (a' A + b' N B), 1/lam = a' + b' theta
        bool tr = true;
        for (int li = 0; li < 8; li++) {
          int il = INV[lams[li]], a1 = re(il), b1 = im(il);
          for (int i = 0; i < n; i++) {
            auto v = vm(u, s.A[i]);
            int c = SUB[fe(v[1], 0)][MUL[s.m[i]][fe(v[0], 0)]];
            int cl = MUL[c][il];  // c / lam = Y - m X
            int a = re(s.m[i]), b = im(s.m[i]);
            int X = md(-im(cl) * inv7(b)), Y = md(re(cl) + a * X);
            M2 C = madd(msc(s.A[i], a1), msc(s.B[i], b1 * NN));
            auto w = vm(u, C);
            if (w[0] != X || w[1] != Y) tr = false;
          }
        }
        st.trace_ok += tr;
        // outer lines of Pi_0 / Pi_1 and their concurrency
        for (int which = 0; which < 2; which++) {
          auto &L = which ? BL[std::find(lams.begin(), lams.end(), TH) - lams.begin()] : BL[0];
          auto &PP = which ? P1 : P0;
          std::set<int> outer;
          for (int l : L) if (ai.cnt[l] == 0) outer.insert(l);
          int mx = 0, full = 0;
          for (int p : PP) {
            if (p == vinf) continue;
            int c = 0;
            for (int l : outer) if (dot(PT[l], PT[p]) == 0) c++;
            mx = std::max(mx, c);
            if (c == 7) full++;
          }
          st.outer_size[(int)outer.size()]++;
          st.outer_maxconc[mx]++;
          st.outer_fullpencil[full]++;
        }
        // free points, b0, free sublines
        std::vector<char> fr(NPT, 0);
        int nf = 0;
        for (int p = 0; p < NPT; p++) if (ai.sec[p] == 0) { fr[p] = 1; nf++; }
        int fb = 0;
        for (int p : b0) fb += fr[p];
        st.b0free[fb]++;
        st.nfree[nf]++;
        // free Baer sublines are only counted for |M| >= 10 (below that the count is uninformative and slow)
        st.nsub[n >= 10 ? free_sublines(fr, nullptr) : -1]++;
      }
      auto pm = [](const char *t, std::map<int, int> &m) {
        printf("    %s:", t);
        for (auto &kv : m) printf(" %d:%d", kv.first, kv.second);
        printf("\n");
      };
      printf("%s |M|=%d DD=%s Bogen=%d/8 ZB(Pi0,Pi1)=%d/8 Spurformel=%d/8 Sekanten im Buendel (Summe)=%lld\n",
             s.name.c_str(), n, dd ? "ja" : "nein", st.arc_ok, st.zb_ok, st.trace_ok, st.vert_pencil);
      printf("    Drehung (A,B)->(AE,BE): DD erhalten %d/8, gedrehtes A partieller Spreizsatz %d/8\n", rot_dd, rot_spread);
      printf("    Satz F je Scheibe: drei Kriterien gleich %d/8, b0 frei an %d/8\n", st.satzF_agree, st.satzF_free);
      pm("Paarformen Z (Anzahl u mit u dA || u dB)", Zdist);
      pm("Teilebenen des Buendels mit Sekante (je u)", st.nonzb_planes);
      pm("aeussere Pi-Geraden (Anzahl, je u und Pi0/Pi1)", st.outer_size);
      pm("max. aeussere Geraden durch einen Punkt != V", st.outer_maxconc);
      pm("volle Buendel (7 aeussere durch einen Punkt)", st.outer_fullpencil);
      pm("freie Punkte auf b0 (von 8)", st.b0free);
      pm("freie Punkte gesamt", st.nfree);
      pm("freie Baer-Teilgeraden (-1: nicht gezaehlt, |M| < 10)", st.nsub);
    }
  }
  return 0;
}
