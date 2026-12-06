/* Quotient hole count helper for lift_loecher.py (std C only, called via ctypes).
 *
 * count_marked: given GF(q) addition table add[q*q] (element labels 0..q-1),
 * m projected Sigma points P[m*4] and ns shift vectors S[ns*4] in GF(q)^4,
 * mark every P_i + S_j in the byte array bm[q^4] (cleared here) and return the
 * number of marked cells. Exact integer arithmetic only.
 */
#include <stdint.h>
#include <string.h>

long long count_marked(int q, const uint8_t *add, int m, const uint8_t *P,
                       int ns, const uint8_t *S, uint8_t *bm)
{
    uint64_t q4 = (uint64_t)q * q * q * q;
    memset(bm, 0, q4);
    for (int i = 0; i < m; i++) {
        const uint8_t *a0 = add + (size_t)P[4 * i + 0] * q;
        const uint8_t *a1 = add + (size_t)P[4 * i + 1] * q;
        const uint8_t *a2 = add + (size_t)P[4 * i + 2] * q;
        const uint8_t *a3 = add + (size_t)P[4 * i + 3] * q;
        for (int j = 0; j < ns; j++) {
            const uint8_t *s = S + 4 * (size_t)j;
            uint64_t idx = (((uint64_t)a0[s[0]] * q + a1[s[1]]) * q + a2[s[2]]) * q + a3[s[3]];
            bm[idx] = 1;
        }
    }
    long long c = 0;
    for (uint64_t z = 0; z < q4; z++) c += bm[z];
    return c;
}
