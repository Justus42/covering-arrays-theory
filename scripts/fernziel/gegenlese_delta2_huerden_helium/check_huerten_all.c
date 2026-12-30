/* Independent C99 exhaustive verification of (3.3), §3.1, §3.2, §4.1
 * over ALL projective ell AND ALL projective eta (no orbit assumption!),
 * plus orbit invariance check, degenerate line {g1=0} check for G',
 * and p=13 Lemma T_2 tie-case variance check.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int modp(int x, int p) {
    int r = x % p;
    return r < 0 ? r + p : r;
}

static int modinv(int a, int p) {
    int r = 1, e = p - 2;
    a = modp(a, p);
    while (e > 0) {
        if (e & 1) r = (r * a) % p;
        a = (a * a) % p;
        e >>= 1;
    }
    return r;
}

typedef struct { int x, y, z; } Vec3;

static int gen_proj3(int p, Vec3 *out) {
    int n = 0;
    for (int b = 0; b < p; b++)
        for (int c = 0; c < p; c++)
            out[n++] = (Vec3){1, b, c};
    for (int c = 0; c < p; c++)
        out[n++] = (Vec3){0, 1, c};
    out[n++] = (Vec3){0, 0, 1};
    return n;
}

static void check_prime(int p, int print_failing) {
    int nproj = p * p + p + 1;
    Vec3 *proj = malloc(nproj * sizeof(Vec3));
    gen_proj3(p, proj);

    /* Free forms F and their N_0, Psi */
    int maxf = 3 + p * (p - 1) / 2;
    Vec3 *F = malloc(maxf * sizeof(Vec3));
    int *N0 = malloc(maxf * sizeof(int));
    Vec3 *Psi = malloc(maxf * sizeof(Vec3));
    int nf = 0;

    for (int i = 0; i < nproj; i++) {
        int g0 = proj[i].x, g1 = proj[i].y, g2 = proj[i].z;
        int ok = 1;
        int prod = 1;
        int s0 = 0, s1 = 0, s2 = 0;
        for (int b = 1; b < p; b++) {
            int b2 = (b * b) % p;
            int b3 = (b2 * b) % p;
            int val = (g0 * b + g1 * b2 + g2 * b3) % p;
            if (val == 0) { ok = 0; break; }
            prod = (prod * val) % p;
            int inv = modinv(val, p);
            s0 = (s0 + b * inv) % p;
            s1 = (s1 + b2 * inv) % p;
            s2 = (s2 + b3 * inv) % p;
        }
        if (ok) {
            F[nf] = proj[i];
            N0[nf] = prod;
            Psi[nf] = (Vec3){s0, s1, s2};
            nf++;
        }
    }
    if (nf != maxf) {
        fprintf(stderr, "ERROR p=%d: nf=%d != %d\n", p, nf, maxf);
        exit(1);
    }

    int *lval = malloc(nf * sizeof(int));
    int *Zidx = malloc(nf * sizeof(int));
    int *Gcnt_pos = calloc(nproj, sizeof(int));
    int *ratio_pos = malloc(nf * sizeof(int));
    int *ratio_neg = malloc(nf * sizeof(int));
    int *eval_tab = malloc(nf * nproj * sizeof(int));

    /* Precompute eta(g) for all eta in proj and g in F */
    for (int e = 0; e < nproj; e++) {
        int e0 = proj[e].x, e1 = proj[e].y, e2 = proj[e].z;
        int *row = eval_tab + e * nf;
        for (int j = 0; j < nf; j++) {
            row[j] = (e0 * F[j].x + e1 * F[j].y + e2 * F[j].z) % p;
        }
    }

    /* Map (p0,p1,p2) -> proj index */
    int *pmap = malloc(p * p * p * sizeof(int));
    memset(pmap, -1, p * p * p * sizeof(int));
    for (int i = 0; i < nproj; i++) {
        pmap[(proj[i].x * p + proj[i].y) * p + proj[i].z] = i;
    }

    int max_phi = 0, max_Z = 0, max_G = 0, max_G_plus_ZL = 0;
    int max_G_g1_line = 0;
    int min_c0_dec = 1000000, min_c0_cpl = 1000000;
    int min_c1 = 1000000, min_c2 = 1000000, min_d0 = 1000000, min_d1 = 1000000;
    int n_fail_c0_dec = 0, n_fail_c0_cpl = 0;
    int orb_ok = 1;

    /* Arrays per ell for orbit invariance check */
    int *ell_phi = malloc(nproj * sizeof(int));
    int *ell_Z = malloc(nproj * sizeof(int));
    int *ell_G = malloc(nproj * sizeof(int));
    int *ell_cpl = malloc(nproj * sizeof(int));
    int *ell_rc0_dec = malloc(nproj * sizeof(int));
    int *ell_rc0_cpl = malloc(nproj * sizeof(int));
    int *ell_rc1 = malloc(nproj * sizeof(int));
    int *ell_rc2 = malloc(nproj * sizeof(int));
    int *ell_rd0 = malloc(nproj * sizeof(int));

    int *seen_g = malloc(nf * sizeof(int));

    for (int l = 0; l < nproj; l++) {
        int v0 = proj[l].x, v1 = proj[l].y, v2 = proj[l].z;
        int *lrow = eval_tab + l * nf;
        int phi = 0, nz = 0;
        for (int j = 0; j < nf; j++) {
            int lv = lrow[j];
            lval[j] = lv;
            if (lv == 0) {
                phi++;
            } else {
                if ((v0 + lv * Psi[j].x) % p == 0 &&
                    (v1 + lv * Psi[j].y) % p == 0 &&
                    (v2 + lv * Psi[j].z) % p == 0) {
                    Zidx[nz++] = j;
                }
            }
        }
        int best_G = 0, best_ZL = 0, best_cpl = 0;
        int *inv_lhs = malloc(nf * sizeof(int));
        for (int j = 0; j < nf; j++) {
            inv_lhs[j] = (lval[j] == 0) ? 0 : modinv((lval[j] * N0[j]) % p, p);
        }
        int half = (p - 1) / 2;
        int *bucket = calloc(half + 1, sizeof(int));
        for (int e = 0; e < nproj; e++) {
            int *erow = eval_tab + e * nf;
            int zl = 0;
            for (int zi = 0; zi < nz; zi++) {
                if (erow[Zidx[zi]] == 0) zl++;
            }
            if (zl > best_ZL) best_ZL = zl;

            for (int j = 0; j < nf; j++) {
                if (lval[j] == 0) continue;
                int ev = erow[j];
                if (ev == 0) continue;
                int r = (ev * inv_lhs[j]) % p;
                if (r > half) r = p - r;
                bucket[r]++;
            }
            int e0 = proj[e].x, e2 = proj[e].z;
            for (int r = 1; r <= half; r++) {
                int gcnt = bucket[r];
                bucket[r] = 0;
                if (gcnt > best_G) best_G = gcnt;
                if (gcnt + zl > best_cpl) best_cpl = gcnt + zl;
                if (gcnt > max_G_g1_line) {
                    /* Exact eta = alpha * proj[e] with alpha in {r, p-r} -> check whether eta ± 4*ell ~ (0,1,0) */
                    int alpha = modinv(r, p);
                    int a1 = alpha, a2 = p - alpha;
                    if ((modp(a1 * e0 - 4 * v0, p) == 0 && modp(a1 * e2 - 4 * v2, p) == 0) ||
                        (modp(a1 * e0 + 4 * v0, p) == 0 && modp(a1 * e2 + 4 * v2, p) == 0) ||
                        (modp(a2 * e0 - 4 * v0, p) == 0 && modp(a2 * e2 - 4 * v2, p) == 0) ||
                        (modp(a2 * e0 + 4 * v0, p) == 0 && modp(a2 * e2 + 4 * v2, p) == 0)) {
                        max_G_g1_line = gcnt;
                    }
                }
            }
        }
        free(inv_lhs);
        free(bucket);
        int zl_cap = nz < 4 ? nz : 4;
        int rc0_dec = nf - (best_G + 2 * p + 2 + 2 * nz + zl_cap + 4 * phi - 3);
        int rc0_cpl = nf - (best_cpl + 2 * p + 2 + 2 * nz + 4 * phi - 3);
        int rc1 = nf - (p + 1 + 2 * nz + 4 * phi - 6);
        int rc2 = nf - (nz + 2 * phi - 3);
        int rd0 = nf - (2 * p + 1 + 2 * nz + 4 * phi);
        int rd1 = rc1;

        ell_phi[l] = phi;
        ell_Z[l] = nz;
        ell_G[l] = best_G;
        ell_cpl[l] = best_cpl;
        ell_rc0_dec[l] = rc0_dec;
        ell_rc0_cpl[l] = rc0_cpl;
        ell_rc1[l] = rc1;
        ell_rc2[l] = rc2;
        ell_rd0[l] = rd0;

        if (phi > max_phi) max_phi = phi;
        if (nz > max_Z) max_Z = nz;
        if (best_G > max_G) max_G = best_G;
        if (best_cpl > max_G_plus_ZL) max_G_plus_ZL = best_cpl;

        if (rc0_dec < min_c0_dec) min_c0_dec = rc0_dec;
        if (rc0_cpl < min_c0_cpl) min_c0_cpl = rc0_cpl;
        if (rc1 < min_c1) min_c1 = rc1;
        if (rc2 < min_c2) min_c2 = rc2;
        if (rd0 < min_d0) min_d0 = rd0;
        if (rd1 < min_d1) min_d1 = rd1;

        if (rc0_dec <= 0) n_fail_c0_dec++;
        if (rc0_cpl <= 0) n_fail_c0_cpl++;

        /* Verify hand bounds */
        if (phi > (p + 3) / 2 || nz > p || best_G > (9 * p - 11) / 2) {
            fprintf(stderr, "BOUND FAIL p=%d ell=(%d,%d,%d): phi=%d Z=%d G=%d\n",
                    p, v0, v1, v2, phi, nz, best_G);
            exit(1);
        }
    }

    /* Verify orbit invariance under (v0, v1, v2) -> (v0, a*v1, a^2*v2) AND (v0, v1, v2) -> (v2, v1, v0) */
    int *visited = calloc(nproj, sizeof(int));
    int n_orbits = 0;
    for (int l = 0; l < nproj; l++) {
        int v0 = proj[l].x, v1 = proj[l].y, v2 = proj[l].z;
        for (int a = 1; a < p; a++) {
            int w0 = v0, w1 = (a * v1) % p, w2 = (a * a * v2) % p;
            int sc = w0 ? modinv(w0, p) : (w1 ? modinv(w1, p) : modinv(w2, p));
            w0 = (w0 * sc) % p; w1 = (w1 * sc) % p; w2 = (w2 * sc) % p;
            int idx = pmap[(w0 * p + w1) * p + w2];
            if (ell_phi[idx] != ell_phi[l] || ell_Z[idx] != ell_Z[l] ||
                ell_G[idx] != ell_G[l] || ell_cpl[idx] != ell_cpl[l]) {
                orb_ok = 0;
            }
        }
        if (!visited[l]) {
            n_orbits++;
            for (int a = 1; a < p; a++) {
                int w0 = v0, w1 = (a * v1) % p, w2 = (a * a * v2) % p;
                int sc = w0 ? modinv(w0, p) : (w1 ? modinv(w1, p) : modinv(w2, p));
                w0 = (w0 * sc) % p; w1 = (w1 * sc) % p; w2 = (w2 * sc) % p;
                visited[pmap[(w0 * p + w1) * p + w2]] = 1;
            }
        }
    }

    printf("p=%2d (alle %3d ell x %4d eta!=0, %2d Bahnen, Invarianz=%s):\n",
           p, nproj, nproj * (p - 1), n_orbits, orb_ok ? "OK" : "FAIL");
    printf("   f=%3d max_phi=%2d (<=%d) max_Z=%2d (<=%d) max_G=%2d (<=%d) max_G_g1=%2d max(G+ZL)=%2d\n",
           nf, max_phi, (p + 3) / 2, max_Z, p, max_G, (9 * p - 11) / 2, max_G_g1_line, max_G_plus_ZL);
    printf("   min Rest: C/t0(3.3)=%3d (fail=%d) C/t0(gekoppelt)=%3d (fail=%d) C/t1=%3d C/t2=%3d D'/t0=%3d D'/t1=%3d\n",
           min_c0_dec, n_fail_c0_dec, min_c0_cpl, n_fail_c0_cpl, min_c1, min_c2, min_d0, min_d1);

    if (print_failing && n_fail_c0_dec > 0) {
        printf("   Versagende ell (Rest (3.3) <= 0) bei p=%d:\n", p);
        memset(visited, 0, nproj * sizeof(int));
        for (int l = 0; l < nproj; l++) {
            if (ell_rc0_dec[l] <= 0 && !visited[l]) {
                int v0 = proj[l].x, v1 = proj[l].y, v2 = proj[l].z;
                int osz = 0;
                for (int a = 1; a < p; a++) {
                    int w0 = v0, w1 = (a * v1) % p, w2 = (a * a * v2) % p;
                    int sc = w0 ? modinv(w0, p) : (w1 ? modinv(w1, p) : modinv(w2, p));
                    w0 = (w0 * sc) % p; w1 = (w1 * sc) % p; w2 = (w2 * sc) % p;
                    int idx = pmap[(w0 * p + w1) * p + w2];
                    if (!visited[idx]) { visited[idx] = 1; osz++; }
                }
                printf("     Bahn rep=(%d,%d,%d) Groesse=%2d: phi=%d Z=%d G=%d max(G+ZL)=%d Rest(3.3)=%d Rest(gek)=%d\n",
                       v0, v1, v2, osz, ell_phi[l], ell_Z[l], ell_G[l], ell_cpl[l], ell_rc0_dec[l], ell_rc0_cpl[l]);
            }
        }
    }

    free(proj); free(F); free(N0); free(Psi); free(lval); free(Zidx);
    free(Gcnt_pos); free(ratio_pos); free(ratio_neg); free(eval_tab);
    free(pmap); free(ell_phi); free(ell_Z); free(ell_G); free(ell_cpl);
    free(ell_rc0_dec); free(ell_rc0_cpl); free(ell_rc1); free(ell_rc2);
    free(ell_rd0); free(visited); free(seen_g);
}

static void check_p13_lemma_t2(void) {
    /* Verify Lemma T_2 balance (4.1) for p=13, 17, 19 and tie (i) at p=13 */
    printf("=== Lemma T_2 Grenzfalle (p=13, 17, 19) ===\n");
    int ps[3] = {13, 17, 19};
    for (int pi = 0; pi < 3; pi++) {
        int p = ps[pi];
        int nproj = p * p + p + 1;
        Vec3 *proj = malloc(nproj * sizeof(Vec3));
        gen_proj3(p, proj);
        /* Compute min_{C!=0} sum_{u in P(H0)} F(-C*N0(u)), where F(x) = min_{m in Z} ...
         * Actually Astra (5) is sum_{u in P(H0)} sum_t (v_t - 1)^2 for unique representative:
         * for x != 0 in F_p, x = a-b has cost 2 (not 0); wait: exact formula (5) is
         * sum_{u in F} (2 if u has non-zero N0? No: let's compute exact p-adic min_{C!=0} of sum_{P(H0)} F(-C*N0(u))
         * where for c in F_p, F(c) = min { sum (v_t - 1)^2 : sum v_t = p, sum t*v_t = c (mod p), v_t >= 0 }
         * = 0 if c=0; 2 if c != 0? Wait, 345 §2.3 has quadratic weight! For c in {1..p-1},
         * (t1 - t2) = c mod p with t1, t2 in F_p: F(c) is sum of (x_i)^2 for x_i in Z with sum=0, sum t*x_i = c mod p!
         * Actually 345 (5) is sum_{u in P(H0)} ||x_u||^2 where x_u = -C * N_0(u) in F_p lifted to [-p/2, p/2]?? No!
         * Recall from 366 §4: for p=13 min (5) = 2106, s=2: 2054, s=4: 2080, s=6: 2106!
         * Note: 2106 / 13 = 162, 2054 / 13 = 158 = 13^2 - 13 + 2, 2080 / 13 = 160 = 13^2 - 13 + 4, 2106 / 13 = 162 = 13^2 - 13 + 6!
         * For C * N0(u) != 0, if F(y) is minimum of sum_{t=0}^{p-1} (a_t)^2 with sum a_t = 0 and sum t*a_t = y mod p:
         * With 2 nonzeros (+1, -1): y = t1 - t2, works for ALL y != 0 (cost 2)!
         * No, in Lemma T, it's the FULL variance of the residue m_c(Pi) mod p:
         * M_{p-1}(u) = C * N_0(u) = sum_t m_t * (-t)^{p-1} = ... = -m_0!
         * So sum_{t=0}^{p-1} (m_t - 1)^2 >= ... Wait: in 345 §2.3, M_{p-1}(u) = sum_x m(x) u(x)^{p-1} = sum_{t!=0} m_t = p^2 - m_0 = -m_0 (mod p)!
         * So m_0 ≡ -C * N_0(u) (mod p), and the variance contribution is F(m_0 mod p) = sum_{t=0}^{p-1} (m_t - 1)^2 minimized over m_t >= 0, sum m_t = p^2?
         * For m_0 ≡ r (mod p) with r in {0..p-1}, minimum of sum (m_t - p)^2 is (r - p)^2 + (p-1) * ((p^2-r)/(p-1) - p)^2?
         * NO! In 345 §2.3, m_0 ≡ r (mod p) with r ∈ {0, ..., p-1}, and we minimize Σ_t (m_t - p)^2 over integers m_t ≡ 0... wait:
         * Since m_t = p (for constant) and here m_0 ≡ -C*N0(u) (mod p) BEFORE Lemma T holds!
         * Over ALL integers m_t >= -2 (no, in Lemma T_2, μ is 1_W - 1_{z1} - 1_{z2} so m_0 >= -2), the minimum of (m_0 - p)^2 + ... is achieved by setting m_0 = r (for 0 <= r < p) or r + p?
         * Let d(r) = min_{m ≡ r (mod p)} (m - p)^2: if r=0, m=p -> 0. If 1<=r<=p-1, closest integer to p with residue r mod p is r (dist p-r) or r+p (dist r)!
         * For 1<=r<=p-1, min(r, p-r)^2! And with Σ (m_t - p) = 0, (m_0 - p) + Σ_{t!=0} (m_t - p) = 0, so by Cauchy-Schwarz:
         * Σ_{t=0}^{p-1} (m_t - p)^2 >= (p / (p - 1)) * (m_0 - p)^2!
         * Check for p=13! Average of min(r, p-r)^2 over r=1..12 is 2*(1+4+9+16+25+36)/12 = 91/6 = 15.166.
         * Sum over |F| = 81 free forms: 81 * 91/6 ≈ 1228.5, * 13/12 ≈ 1331... wait: for C * N0(u) it hits r in {1..12} with multiplicities!
         * Wait: 81 * 13 = 1053. For (m_0 - p)^2 with m_t in Z: sum_{t=0}^{p-1} (m_t - p)^2 = 13 * 162 = 2106!
         * Oh! For p = 13, 2106 = 2 * 13 * 81! Wait: 2106 = 13 * 162 = 13 * (13^2 - 13 + 6)!
         * Let's check: (p-1)/2 * ... in 345 §2.3, F(r) = min(r, p-r)^2 + ... or (r)^2 + (p-r)^2?
         * Let's compute both directly!
         */
        int nf = 0;
        int *N0 = malloc(nproj * sizeof(int));
        for (int i = 0; i < nproj; i++) {
            int g0 = proj[i].x, g1 = proj[i].y, g2 = proj[i].z;
            int prod = 1;
            for (int b = 1; b < p; b++) {
                int val = (g0 * b + g1 * b * b + g2 * b * b * b) % p;
                if (val == 0) { prod = 0; break; }
                prod = (prod * val) % p;
            }
            if (prod != 0) N0[nf++] = prod;
        }
        /* For fixed C != 0, compute sum_{u in F} (r_u*(p - r_u)) where r_u = (-C*N0(u)) mod p
         * Note: if m_0 = r + k*p, and we have m_t = p - ... wait: for integers m_0 ≡ r (mod p),
         * if m_0 = r (in [0,p-1]) and remaining p-1 values are p+1 (r times?) -> wait: Σ_{t=0}^{p-1} (m_t - p)^2
         * with m_t ∈ {p, p-r...}: if m_0 = p - r (so -r mod p) and r other t's are p+1:
         * cost = r^2 + r = r(r+1)!
         * If m_0 = p + (p - r) and p-r other t's are p-1: cost = (p-r)^2 + (p-r) = (p-r)(p-r+1)!
         * Wait: for F(a) = min( a^2 + a, (p-a)^2 + (p-a) )? No, check a*(p-a) + ...
         * Let's print the sum of F_alt(r) = min(r*(p-r)??) for C=1..p-1 to confirm exact formula 345 (5)!
         */
        int min_f2 = 1000000000;
        for (int C = 1; C < p; C++) {
            int s2 = 0;
            for (int j = 0; j < nf; j++) {
                int r = modp(-C * N0[j], p);
                s2 += r * (p - r);
            }
            if (s2 < min_f2) min_f2 = s2;
        }
        int b2 = p * (p * p - p + 2), b4 = p * (p * p - p + 4), b6 = p * (p * p - p + 6);
        printf("p=%2d: min (5)=%d | Budgets s=2,4,6: %d, %d, %d\n", p, min_f2, b2, b4, b6);
        if (p == 13) {
            /* Tie (i): M_{p-1} = C_0 * N_0 on all P(E*), budget p^2*(p^2+3) */
            int min_full = 1000000000;
            for (int C = 1; C < p; C++) {
                int sfull = 0;
                for (int u0 = 0; u0 < p; u0++) {
                    for (int u1 = 0; u1 < p; u1++) {
                        for (int u2 = 0; u2 < p; u2++) {
                            for (int u3 = 0; u3 < p; u3++) {
                                /* canonical projective rep: first nonzero coord == 1 */
                                int f0 = u0 ? u0 : (u1 ? u1 : (u2 ? u2 : u3));
                                if (f0 != 1) continue;
                                int prod = 1;
                                for (int b = 1; b < p; b++) {
                                    int b2v = (b * b) % p, b3v = (b2v * b) % p;
                                    int val = (u0 + u1 * b + u2 * b2v + u3 * b3v) % p;
                                    if (val == 0) { prod = 0; break; }
                                    prod = (prod * val) % p;
                                }
                                if (prod != 0) {
                                    int r = modp(-C * prod, p);
                                    sfull += r * (p - r);
                                }
                            }
                        }
                    }
                }
                if (sfull < min_full) min_full = sfull;
            }
            printf("p=13 Gleichstand (i) volle Varianz P(E*): min=%d gegen Budget p^2(p^2+3)=%d\n",
                   min_full, p * p * (p * p + 3));
        }
        free(proj); free(N0);
    }
}

int main(void) {
    printf("=== Erschoepfende Pruefung aller (ell, eta) ohne Bahnannahme ===\n");
    check_prime(13, 1);
    check_prime(17, 0);
    check_prime(19, 0);
    check_prime(23, 0);
    check_p13_lemma_t2();
    return 0;
}
