/* LOI TIM DUONG cua ray.py viet bang C: ban CHEP DUNG TUNG PHEP TINH cua Mang.tim_dan va cac ham no goi (nguy, troi, lo, cam_canh, cam_doan, _xuat_phat...).
   ray.py la ban goc: doi luat o ray.py thi phai doi o day; kiem_api.py R18 so hai ban, khac mot lan la hong. ray.LOI_C = False thi khong dung tep nay.
   Khong doc gio, khong ngau nhien, khong giu gi giua hai san. Dich voi -ffp-contract=off de so thuc ra y het Python. */
#include <math.h>
#include <stdlib.h>
#include <string.h>
#define COT 15
#define HANG 13
#define NO 195
#define INF INFINITY
#define LOI_BOM 25.0      /* = ray.LOI */
#define TONG_MAX 2048
#define NGUONG 316.0
#define MIEN 5
#define MAXK 1024
typedef struct { double a, b; } K;
typedef struct { int n; K k[MAXK]; } L;
typedef struct { int nb, c[4], r[4]; double d0, d1; } Bo;      /* bo o tuong doi (dc, dr) */
typedef struct { int n; Bo *b; } DsBo;
typedef struct { int h, m, kh, c, r; double dai; } Canh;
typedef struct { int m, kh, c, r, gd, h2, h3; double q[6], dai; } Cat;

/* ---- bang co dinh, ray.py nap mot lan */
static int TONG, _Dn, _Nn, _Gn;
static double *VT; static int *XEP, *LOAI, *NC, *NR, *O4, *DAY, *RAJ; static double *RAQ;      /* LOAI: 0 O, 1 D0, 2 D1, 3 N, 4 G0, 5 G1 */
static int *SO_KE, *SO_CAT; static Canh *KE; static Cat *CAT;
static DsBo KH[64][2], KHN[6][2], KHT[6][4][3][5];
static int CO_D[2][6][6], CO_N[6][6]; static int *QUA_Z, *QUA_M;
static double BAC[3][4], LO_[3], TROI_[3][2], H_[32];
enum { DOI_KE, T_TROI, KEO, YEN_TRUOC, GIA_RE, GIA_O, GIA_THANG, GIA_QUAY, GIA_DAU, GIA_DOI, DOI_RE, CHO_NGAN, TRAN_THOAT, MO_LUOT };
static const int VC[4] = {1, -1, 0, 0}, VR[4] = {0, 0, 1, -1};
static int LOI = 0;                                        /* 1 = tran bo nho tam: ray.py bo ket qua, tinh lai bang Python */

static void *chep(const void *p, size_t n) { void *q = malloc(n ? n : 1); memcpy(q, p, n); return q; }
void nap_nut(int tong, int d, int n, int g, const double *vt, const int *xep, const int *loai, const int *c, const int *r, const int *o4, const int *day, const int *raj, const double *raq) {
    TONG = tong; _Dn = d; _Nn = n; _Gn = g; VT = chep(vt, 16 * tong); XEP = chep(xep, 4 * tong); LOAI = chep(loai, 4 * tong); NC = chep(c, 4 * tong); NR = chep(r, 4 * tong); O4 = chep(o4, 16 * tong); DAY = chep(day, 4 * NO * 16); RAJ = chep(raj, 16 * tong); RAQ = chep(raq, 32 * tong);
}
void nap_canh(const int *so, const int *i, const double *dai, const int *soc, const int *ic, const double *dc) {
    SO_KE = chep(so, 4 * TONG); SO_CAT = chep(soc, 4 * TONG); KE = calloc(TONG * 4, sizeof(Canh)); CAT = calloc(TONG * 4, sizeof(Cat));
    for (int n = 0; n < TONG * 4; n++) {
        KE[n] = (Canh){i[5 * n], i[5 * n + 1], i[5 * n + 2], i[5 * n + 3], i[5 * n + 4], dai[n]}; const int *q = ic + 7 * n;
        CAT[n] = (Cat){q[0], q[1], q[2], q[3], q[4], q[5], q[6]}; memcpy(CAT[n].q, dc + 7 * n, 48); CAT[n].dai = dc[7 * n + 6];
    }
}
void nap_khuon(int kieu, int a, int b, int c, int d, int n, const int *cells, const double *dd) {
    DsBo *z = kieu == 0 ? &KH[a][b] : kieu == 1 ? &KHN[a][b] : &KHT[a][b][c][d]; z->n = n; z->b = calloc(n ? n : 1, sizeof(Bo));
    for (int i = 0; i < n; i++) { z->b[i].nb = cells[9 * i]; for (int j = 0; j < 4; j++) z->b[i].c[j] = cells[9 * i + 1 + 2 * j], z->b[i].r[j] = cells[9 * i + 2 + 2 * j]; z->b[i].d0 = dd[2 * i]; z->b[i].d1 = dd[2 * i + 1]; }
}
void nap_luat(const int *cod, const int *con, const int *qz, const int *qm, const double *bac, const double *lo, const double *troi, const double *hang, int nh) {
    memcpy(CO_D, cod, sizeof CO_D); memcpy(CO_N, con, sizeof CO_N); QUA_Z = chep(qz, 4 * 2592); QUA_M = chep(qm, 4 * 2592); memcpy(BAC, bac, sizeof BAC); memcpy(LO_, lo, sizeof LO_); memcpy(TROI_, troi, sizeof TROI_); memcpy(H_, hang, 8 * nh);
}

/* ---- san */
typedef struct {
    int vat[NO], bd[NO + 1]; unsigned char mien[NO], bom[NO]; K *kh; double vo[NO], now, v, td, tdg, px[3];
    signed char *co; int *nn[3]; K **nk[3]; double *sq; int ntg; unsigned char tg[NO + 2][NO]; double tg_toi; unsigned char lm[TONG_MAX], cx[4 * TONG_MAX];
} San;
San *san_moi(const int *vat, const unsigned char *mien, const unsigned char *bom, const int *bd, const double *kh, const double *vo, double now, double v, double td, double tdg, const double *px) {
    San *s = calloc(1, sizeof(San)); memcpy(s->vat, vat, sizeof s->vat); memcpy(s->mien, mien, NO); memcpy(s->bom, bom, NO); memcpy(s->bd, bd, sizeof s->bd); s->kh = chep(kh, sizeof(K) * bd[NO]); memcpy(s->vo, vo, sizeof s->vo);
    s->now = now; s->v = v; s->td = td; s->tdg = tdg; memcpy(s->px, px, 24); s->co = malloc(TONG); memset(s->co, -1, TONG); s->sq = malloc(8 * TONG); for (int i = 0; i < TONG; i++) s->sq[i] = NAN;
    for (int b = 0; b < 3; b++) { s->nn[b] = malloc(4 * TONG); memset(s->nn[b], -1, 4 * TONG); s->nk[b] = calloc(TONG, sizeof(K *)); }
    s->tg_toi = NAN; return s;
}
void san_loi(San *s, const unsigned char *lm, const unsigned char *cx) { memcpy(s->lm, lm, TONG); memcpy(s->cx, cx, 4 * TONG); }      /* nut nam trong loi cua qua dang mien nao */
void san_bo(San *s) {
    for (int b = 0; b < 3; b++) { for (int i = 0; i < TONG; i++) free(s->nk[b][i]); free(s->nk[b]); free(s->nn[b]); }
    free(s->kh); free(s->co); free(s->sq); free(s);
}
static inline int fdiv40(double x) { return (int)floor(x / 40.0); }
static inline double lon(double a, double b) { return b > a ? b : a; }      /* nhu max / min cua Python: bang nhau thi lay cai dau */
static inline double be(double a, double b) { return b < a ? b : a; }

static int co_(San *s, int n) {
    int z = s->co[n]; if (z >= 0) return z;
    const int *o = O4 + 4 * n, *v = s->vat;
    if (n < _Dn) z = !v[o[0]] ? 1 : v[o[0]] == MIEN ? 2 : 0;
    else if (n < _Nn) { int p = (n - _Dn) & 1; z = CO_D[p][v[o[p]]][v[o[1 - p]]]; }
    else if (n < _Gn) z = CO_N[v[o[0]]][v[o[1]]];
    else z = QUA_Z[((n - _Gn) & 1) * 1296 + v[o[0]] * 216 + v[o[1]] * 36 + v[o[2]] * 6 + v[o[3]]];
    return s->co[n] = z;
}
static int qua(San *s, int n, int h, int h2) { const int *o = O4 + 4 * n, *v = s->vat; return h < 4 && h2 < 4 && (QUA_M[((n - _Gn) & 1) * 1296 + v[o[0]] * 216 + v[o[1]] * 36 + v[o[2]] * 6 + v[o[3]]] >> (h * 4 + h2) & 1); }
static int qua_het(San *s, int n, int h) { int z = co_(s, n); return z == 1 || (z > 1 && qua(s, n, h, h)); }
static int nut_g(int c, int r, int p) { return _Gn + 2 * (r * 14 + c) + p; }
static int qua_o(San *s, int o, int vao, int h) {
    if (vao > 3) return 1;
    int c = o % COT, r = o / COT; if (vao != h) return 0;
    if (h < 2) { for (int q = r - 1; q <= r; q++) if (q >= 0 && q < 12 && c > 0 && c < 14 && qua_het(s, nut_g(c - 1, q, 1), h) && qua_het(s, nut_g(c, q, 0), h)) return 0; return 1; }
    for (int i = 0; i < 2; i++) { int q = i ? c : c - 1, p = i ? 0 : 1; if (q >= 0 && q < 14 && r > 0 && r < 12 && qua_het(s, nut_g(q, r - 1, p), h) && qua_het(s, nut_g(q, r, p), h)) return 0; }
    return 1;
}
static int con_toi(San *s, int n, int h) { for (int i = 0; i < SO_KE[n]; i++) { Canh *e = &KE[4 * n + i]; if (e->h == h && e->m >= NO && co_(s, e->m)) return 1; } return 0; }
static int co_duong(San *s, int i) { for (int j = 0; j < 16 && DAY[16 * i + j] >= 0; j++) if (co_(s, DAY[16 * i + j]) == 1) return 1; return 0; }

/* ---- khoang gio */
static inline void them(L *z, double a, double b) { if (z->n >= MAXK) { LOI = 1; return; } z->k[z->n].a = a; z->k[z->n++].b = b; }
static int ss(const void *p, const void *q) { const K *a = p, *b = q; return a->a < b->a ? -1 : a->a > b->a ? 1 : a->b < b->b ? -1 : a->b > b->b; }
static void gop(L *z) {
    if (z->n < 2) return;
    if (z->n < 24) { for (int i = 1; i < z->n; i++) { K x = z->k[i]; int j = i; while (j && ss(&x, &z->k[j - 1]) < 0) { z->k[j] = z->k[j - 1]; j--; } z->k[j] = x; } } else qsort(z->k, z->n, sizeof(K), ss);
    int m = 0;
    for (int i = 1; i < z->n; i++) { if (z->k[i].a <= z->k[m].b + 0.004) z->k[m].b = lon(z->k[m].b, z->k[i].b); else z->k[++m] = z->k[i]; }
    z->n = m + 1;
}
static double som_(double t, const L *cam) { for (int i = 0; i < cam->n; i++) { if (t < cam->k[i].a) return t; if (t <= cam->k[i].b) t = cam->k[i].b + 1e-6; } return t; }
/* cac khoang bo o (chi so tuyet doi) cung chay -> them (a + noi - s1, b - s0) */
static void bo_chay(San *s, int nb, const int *o, double noi, double t0, double t1, L *z) {
    K r[256]; int n = 0;
    for (int j = 0; j < nb; j++) if (s->bd[o[j] + 1] == s->bd[o[j]]) return;
    for (int i = s->bd[o[0]]; i < s->bd[o[0] + 1]; i++) { if (n < 256) r[n++] = s->kh[i]; else LOI = 1; }
    for (int j = 1; j < nb; j++) {
        K q[256]; int m = 0;
        for (int i = 0; i < n; i++) for (int k = s->bd[o[j]]; k < s->bd[o[j] + 1]; k++) { double a = lon(r[i].a, s->kh[k].a), b = be(r[i].b, s->kh[k].b); if (a < b) { if (m < 256) q[m].a = a, q[m++].b = b; else LOI = 1; } }
        memcpy(r, q, m * sizeof(K)); n = m; if (!n) return;
    }
    for (int i = 0; i < n; i++) if (r[i].b > r[i].a + noi) them(z, r[i].a + noi - t0, r[i].b - t1);
}
static int dich_bo(const Bo *b, int c, int r, int *o) { for (int j = 0; j < b->nb; j++) { int x = b->c[j] + c, y = b->r[j] + r; if (x < 0 || x >= COT || y < 0 || y >= HANG) return 0; o[j] = y * COT + x; } return 1; }
static void nguy_(San *s, int n, int bac, K **k, int *m) {
    if (s->nn[bac][n] < 0) {
        L z; z.n = 0; DsBo *d = &KHN[LOAI[n]][bac > 1 ? 1 : bac]; int o[4];
        for (int i = 0; i < d->n; i++) if (dich_bo(&d->b[i], NC[n], NR[n], o)) bo_chay(s, d->b[i].nb, o, BAC[bac][3], BAC[bac][2], 0.0, &z);
        gop(&z); s->nk[bac][n] = chep(z.k, z.n * sizeof(K)); s->nn[bac][n] = z.n;
    }
    *k = s->nk[bac][n]; *m = s->nn[bac][n];
}
static void troi_(San *s, int n, int h, int bac, int h2, L *z) {      /* them vao z ban da gop */
    if (n < NO) return;
    L q; q.n = 0; DsBo *d = &KHT[LOAI[n]][h][bac][h2]; int o[4];
    for (int i = 0; i < d->n; i++) if (dich_bo(&d->b[i], NC[n], NR[n], o)) bo_chay(s, d->b[i].nb, o, BAC[bac][3], H_[T_TROI], 0.0, &q);
    gop(&q); for (int i = 0; i < q.n; i++) them(z, q.k[i].a, q.k[i].b);
}
/* khoi hanh: a - du - them - d1 / v, b - d0 / v */
static void cam_bo(San *s, int nb, const int *o, double d0, double d1, int bac, double th, L *z) {
    L q; q.n = 0; bo_chay(s, nb, o, BAC[bac][3], 0.0, 0.0, &q); for (int i = 0; i < q.n; i++) them(z, q.k[i].a - BAC[bac][2] - th - d1 / s->v, q.k[i].b - d0 / s->v);
}
static void cam_canh(San *s, int kh, int c, int r, int bac, double th, L *z) { DsBo *d = &KH[kh][bac > 1 ? 1 : bac]; int o[4]; z->n = 0; for (int i = 0; i < d->n; i++) if (dich_bo(&d->b[i], c, r, o)) cam_bo(s, d->b[i].nb, o, d->b[i].d0, d->b[i].d1, bac, th, z); gop(z); }

/* ---- hinh hoc: _doan_chay */
typedef struct { int nb, o[4]; double d0, d1; } Vung;
typedef struct { int n; Vung v[128]; } DsV;
static int con(const int *a, int na, const int *b, int nb) { for (int i = 0; i < na; i++) { int j = 0; while (j < nb && b[j] != a[i]) j++; if (j == nb) return 0; } return 1; }
static void doan_chay(const double *P, int np, double ex, double ey, DsV *ra) {
    double tong = 0.0; ra->n = 0;
    for (int s = 0; s + 1 < np; s++) {
        double x0 = P[2 * s], y0 = P[2 * s + 1], x1 = P[2 * s + 2], y1 = P[2 * s + 3], dai = fabs(x1 - x0) + fabs(y1 - y0); int ng = fabs(x1 - x0) > fabs(y1 - y0); double e = ng ? ey : ex;
        for (int l = 0; l < (e != 0.0 ? 2 : 1); l++) {
            double lech = e != 0.0 ? (l ? e : -e) : 0.0, a0, da, rong, lui, cq[2]; int ck[2], nc; double b;
            if (ng) { double y = y0 + lech; int k = (int)floor((y + 4) / 40); b = y + 19 - k * 40 - 40; ck[0] = k; ck[1] = k + 1; if (b <= 0) { nc = 1; cq[0] = 15.0; } else { nc = 2; cq[0] = 15.0 - b; cq[1] = b; } a0 = x0; da = x1 - x0; rong = 32.0; lui = 16.0; }
            else { double x = x0 + lech; int k = (int)floor((x - 16) / 40); b = x + 16 - k * 40 - 40; ck[0] = k; ck[1] = k + 1; if (b <= 0) { nc = 1; cq[0] = 32.0; } else { nc = 2; cq[0] = 32.0 - b; cq[1] = b; } a0 = y0; da = y1 - y0; rong = 15.0; lui = -4.0; }
            double dau = a0 - lui, cuoi = a0 + da - lui, lo = dau <= cuoi ? dau : cuoi, hi = dau <= cuoi ? cuoi : dau;
            for (int k = (int)floor(lo / 40); k <= (int)floor(hi / 40); k++) {
                double s0 = lon(lo, k * 40.0), s1 = be(hi, k * 40.0 + 40), goc = k * 40.0 + 40 - rong; int on[2][4][2], ol[2][4], om[2]; double oq[2][4];
                for (int t = 0; t < 2; t++) {
                    int u = k + t, m = 0, ci[2]; double cj[2];
                    for (int j = 0; j < nc; j++) { int w = ck[j]; if (ng ? (u >= 0 && u < COT && w >= 0 && w < HANG) : (w >= 0 && w < COT && u >= 0 && u < HANG)) { ci[m] = ng ? w * COT + u : u * COT + w; cj[m++] = cq[j]; } }
                    om[t] = 1; ol[t][0] = 0; oq[t][0] = 0.0;
                    for (int j = 0; j < m; j++) { ol[t][om[t]] = 1; on[t][om[t]][0] = ci[j]; oq[t][om[t]++] = cj[j]; }
                    if (m == 2) { ol[t][om[t]] = 2; on[t][om[t]][0] = ci[0]; on[t][om[t]][1] = ci[1]; oq[t][om[t]++] = cj[0] + cj[1]; }
                }
                int nq = 0; Vung cu[16];
                for (int i = 0; i < om[0]; i++) for (int j = 0; j < om[1]; j++) {
                    double qa = oq[0][i], qb = oq[1][j], u, w; if ((!ol[0][i] && !ol[1][j]) || lon(qa, qb) * rong < NGUONG) continue;
                    if (!ol[1][j]) { u = s0; w = goc + (qa * rong - NGUONG) / qa; }
                    else if (!ol[0][i]) { u = goc + NGUONG / qb; w = s1; }
                    else if (qa * rong >= NGUONG && qb * rong >= NGUONG) { u = goc; w = s1; }
                    else if (qa > qb) { u = goc; w = goc + (qa * rong - NGUONG) / (qa - qb); }
                    else { u = goc + (NGUONG - qa * rong) / (qb - qa); w = s1; }
                    u = lon(u, s0); w = be(w, s1); if (u > w) continue;
                    Vung t; t.nb = 0; for (int q = 0; q < ol[0][i]; q++) t.o[t.nb++] = on[0][i][q]; for (int q = 0; q < ol[1][j]; q++) t.o[t.nb++] = on[1][j][q];
                    int bo = 0; for (int q = 0; q < nq && !bo; q++) bo = con(cu[q].o, cu[q].nb, t.o, t.nb) && cu[q].d0 <= u && cu[q].d1 >= w;
                    if (bo) continue;
                    t.d0 = u; t.d1 = w; cu[nq++] = t;
                    double g = tong + fabs(u - dau), h = tong + fabs(w - dau); if (h < g) { double x = g; g = h; h = x; }
                    int q = 0; while (q < ra->n && !(ra->v[q].nb == t.nb && !memcmp(ra->v[q].o, t.o, 4 * t.nb))) q++;
                    if (q < ra->n) { ra->v[q].d0 = be(ra->v[q].d0, g); ra->v[q].d1 = lon(ra->v[q].d1, h); }
                    else if (ra->n < 128) { t.d0 = g; t.d1 = h; ra->v[ra->n++] = t; } else LOI = 1;
                }
            }
        }
        tong += dai;
    }
}
static void cam_doan(San *s, const double *P, int np, int bac, double ex, double ey, L *z) { DsV d; doan_chay(P, np, ex, ey, &d); z->n = 0; for (int i = 0; i < d.n; i++) cam_bo(s, d.v[i].nb, d.v[i].o, d.v[i].d0, d.v[i].d1, bac, 0.0, z); gop(z); }
static void cam_doan_bac(San *s, const double *P, int np, int bac, L *z) { cam_doan(s, P, np, bac, be(BAC[bac][0], 1.0), be(BAC[bac][1], 1.0), z); }

/* ---- vet that */
static void the_gioi(San *s, double toi) {
    if (s->tg_toi == toi) return;
    unsigned char g[NO]; int co_mien = 0, khac = 0, co_vo = 0; for (int i = 0; i < NO; i++) { g[i] = s->vat[i] == 1 || s->vat[i] == 2 || s->vat[i] == 3; co_mien |= s->mien[i]; co_vo |= s->vo[i] <= toi && s->vo[i] < INF; if (s->mien[i] && s->bom[i]) g[i] = 2; }
    memcpy(s->tg[0], g, NO); s->ntg = 1;
    if (co_mien) { memcpy(s->tg[1], g, NO); for (int i = 0; i < NO; i++) if (s->mien[i]) { s->tg[1][i] = s->bom[i]; khac |= s->bom[i] != g[i]; } if (khac) s->ntg = 2; }
    for (double t = -INF; co_vo;) {                                             /* moi moc no mot san */
        double m = INF; for (int i = 0; i < NO; i++) if (s->vo[i] > t && s->vo[i] <= toi && s->vo[i] < m) m = s->vo[i];
        if (m == INF) break;
        unsigned char *w = s->tg[s->ntg++]; t = m; memcpy(w, g, NO); for (int i = 0; i < NO; i++) if (s->vo[i] <= t) w[i] = 0;
    }
    s->tg_toi = toi;
}
static inline int chan(const unsigned char *w, int a, int b) { return a < 0 || a >= COT || b < 0 || b >= HANG || w[b * COT + a] == 1; }
static int vet(double x, double y, int h, double px, const unsigned char *w, double *ra) {
    int n = 1, dc = VC[h], dr = VR[h], nl = 0; double lx[NO], ly[NO]; ra[0] = x; ra[1] = y;
    if (memchr(w, 2, NO)) for (int i = 0; i < NO; i++) if (w[i] == 2) { lx[nl] = i % COT * 40 + 20.0; ly[nl++] = i / COT * 40 + 20.0; }
    while (px > 1e-6 && n < 15) {
        if (nl) {
            double gan = INF; for (int i = 0; i < nl; i++) { double a = (lx[i] - x) * dc + (ly[i] - y) * dr; if (a >= LOI_BOM - 0.01 && fabs((lx[i] - x) * dr) + fabs((ly[i] - y) * dc) < LOI_BOM) gan = be(gan, a - LOI_BOM); }
            if (gan <= 0.01) break;
            if (gan < px) px = gan;
        }
        int c = fdiv40(x), r = fdiv40(y); double e = (x - c * 40 - 20) * dc + (y - r * 40 - 20) * dr, d;
        if (e < 0) { d = be(px, -e); x += dc * d; y += dr * d; px -= d; ra[2 * n] = x; ra[2 * n++ + 1] = y; continue; }
        double le = h < 2 ? y - r * 40 - 20 : x - c * 40 - 20; int g = le > 0 ? 1 : -1, bc = h < 2 ? c : c + g, br = h < 2 ? r + g : r, ket = chan(w, bc, br) || chan(w, bc + dc, br + dr);
        if (chan(w, c + dc, r + dr)) { if (!ket && fabs(le) >= (h > 1 ? 6 : le > 0 ? 1 : 15)) { ra[2 * n] = h < 2 ? x : x + g * px; ra[2 * n++ + 1] = h < 2 ? y + g * px : y; } break; }
        if (fabs(le) > 0.5 && ket) { d = be(px, fabs(le)); px -= d; if (h < 2) y = y - g * d; else x = x - g * d; ra[2 * n] = x; ra[2 * n++ + 1] = y; continue; }
        d = be(px, 40.0 - e); x += dc * d; y += dr * d; px -= d; ra[2 * n] = x; ra[2 * n++ + 1] = y;
    }
    if (n == 1) { ra[2] = ra[0]; ra[3] = ra[1]; n = 2; }
    return n;
}
static inline double tron2(double x) { return floor(x * 100.0 + 0.5) / 100.0; }
static void bo_vet(San *s, const double *P, int np, double e, int bac, double som, L *z) {
    int c = fdiv40(P[0]), r = fdiv40(P[1]); double q[32]; DsV d; for (int i = 0; i < np; i++) { q[2 * i] = tron2(P[2 * i] - c * 40) + 160; q[2 * i + 1] = tron2(P[2 * i + 1] - r * 40) + 160; }
    doan_chay(q, np, e, e, &d);
    for (int i = 0; i < d.n; i++) { int o[4], ok = 1; for (int j = 0; j < d.v[i].nb; j++) { int a = d.v[i].o[j] % COT - 4 + c, b = d.v[i].o[j] / COT - 4 + r; if (a < 0 || a >= COT || b < 0 || b >= HANG) ok = 0; else o[j] = b * COT + a; } if (ok) bo_chay(s, d.v[i].nb, o, BAC[bac][3], som, 0.0, z); }
}
static void lo_tai(San *s, double x, double y, int h, int bac, double px, double som, L *z) {
    L q; q.n = 0; the_gioi(s, INF); double T[8][32]; int nT[8], sT = 0; for (int w = 0; w < s->ntg; w++) { double P[32]; int n = vet(x, y, h, px, s->tg[w], P), cu = 0; for (int j = 0; j < sT && !cu; j++) cu = nT[j] == n && !memcmp(T[j], P, 16 * n); if (cu) continue; if (sT < 8) { nT[sT] = n; memcpy(T[sT++], P, 16 * n); } bo_vet(s, P, n, bac ? 0.3 : 1.0, bac, som, &q); }
    gop(&q); for (int i = 0; i < q.n; i++) them(z, q.k[i].a, q.k[i].b);
}
static void lo_(San *s, int n, int h, int bac, int goc, L *z) { if ((n < NO && !goc) || h > 3) return; lo_tai(s, VT[2 * n], VT[2 * n + 1], h, bac, s->px[bac], H_[T_TROI], z); }
static int huong(const double *a, const double *b) { return fabs(b[0] - a[0]) > fabs(b[1] - a[1]) ? (b[0] > a[0] ? 0 : 1) : (b[1] > a[1] ? 2 : 3); }
static int co_lich(San *s, double x0, double y0, double x1, double y1) {
    int r0 = fdiv40(y0), r1 = fdiv40(y1), c0 = fdiv40(x0), c1 = fdiv40(x1); for (int r = r0 < 0 ? 0 : r0; r <= (r1 > HANG - 1 ? HANG - 1 : r1); r++) for (int c = c0 < 0 ? 0 : c0; c <= (c1 > COT - 1 ? COT - 1 : c1); c++) if (s->bd[r * COT + c + 1] > s->bd[r * COT + c]) return 1; return 0;
}
static double som_vung(San *s, double x0, double y0, double x1, double y1) {
    double z = INF; int r0 = fdiv40(y0), r1 = fdiv40(y1), c0 = fdiv40(x0), c1 = fdiv40(x1); for (int r = r0 < 0 ? 0 : r0; r <= (r1 > HANG - 1 ? HANG - 1 : r1); r++) for (int c = c0 < 0 ? 0 : c0; c <= (c1 > COT - 1 ? COT - 1 : c1); c++) { int i = r * COT + c; if (s->bd[i + 1] > s->bd[i]) z = be(z, s->kh[s->bd[i]].a); } return z;
}
static double som_quanh(San *s, int n) { if (isnan(s->sq[n])) s->sq[n] = som_vung(s, VT[2 * n] - 40, VT[2 * n + 1] - 36, VT[2 * n] + 40, VT[2 * n + 1] + 43); return s->sq[n]; }

/* ---- lan tim */
typedef struct { int n, g, h, cat, cha, bd, cut, xong; double t, gia, roi; } TT;      /* trang thai; bd = chi so doan xuat phat, cut = chi so khuc cat, -1 = khong */
typedef struct { double f, u; int dem, loai, k, e, cat; double gia, het; double t, them; int cha; } Dong;      /* loai 0 trang thai, 1 doan xuat phat, 2 canh de danh, 3 khuc cat de danh */
typedef struct Tim {
    San *s; int bac, quay, can_sach, tran, moi, nbd, giu, cu_h, co_dich, co_loc, tu; double re, toi_da, luc, han, x, y, cu_s, hx0, hx1, hy0, hy1; int cat0; unsigned char dich[2048], loc[NO]; int xa[NO]; double (*bd)[6]; int *bdi; double *bdt;
    TT *S; int nS, cS; int *bam, cb; Dong *D; int nD, cD; int dem, luot, lung, ung; double ung_gia; double *hag, *hat; double *moi_t; int ndich, nmoi; struct Tim *trong; int kq, kq_k, nut, cho_trong, cho_nut;
} Tim;
static double uoc(Tim *q, int n) {
    int d = q->xa[XEP[n]]; double z;
    if (d <= 0) z = 0.0; else if (d > 1) z = (d - 1) * 40.0; else { z = INF; for (int i = 0; i < 4; i++) { int j = RAJ[4 * n + i]; if (j >= 0 && q->xa[j] <= 0) z = be(z, RAQ[4 * n + i]); } }
    if (q->co_dich) { double a = VT[2 * n], b = VT[2 * n + 1], w = (a < q->hx0 ? q->hx0 - a : a > q->hx1 ? a - q->hx1 : 0.0) + (b < q->hy0 ? q->hy0 - b : b > q->hy1 ? b - q->hy1 : 0.0); z = lon(z, w); }
    return z / q->s->v;
}
static inline int truoc(const Dong *a, const Dong *b) { return a->f != b->f ? a->f < b->f : a->u != b->u ? a->u < b->u : a->dem < b->dem; }
static void day(Tim *q, Dong x) {
    if (q->nD == q->cD) q->D = realloc(q->D, sizeof(Dong) * (q->cD *= 2));
    int i = q->nD++; while (i) { int p = (i - 1) / 2; if (!truoc(&x, &q->D[p])) break; q->D[i] = q->D[p]; i = p; } q->D[i] = x;
}
static Dong lay(Tim *q) {
    Dong r = q->D[0], x = q->D[--q->nD]; int i = 0, n = q->nD;
    for (;;) { int c = 2 * i + 1; if (c >= n) break; if (c + 1 < n && truoc(&q->D[c + 1], &q->D[c])) c++; if (!truoc(&q->D[c], &x)) break; q->D[i] = q->D[c]; i = c; }
    if (n) q->D[i] = x; return r;
}
static inline double khoa(double x) { return floor(x * 1e5 + 0.5); }
static int tim_o(Tim *q, int n, int g, int h, int cat) {      /* cho cua trang thai trong bang bam; h = 7: gia re nhat cua (n, g, cat) */
    unsigned i = ((unsigned)n * 2654435761u ^ (unsigned)(g * 40503 + h * 977 + cat * 131)) & (q->cb - 1);
    while (q->bam[i] >= 0) { TT *t = &q->S[q->bam[i]]; if (t->n == n && t->g == g && t->h == h && t->cat == cat) break; i = (i + 1) & (q->cb - 1); }
    return i;
}
static int them_tt(Tim *q, int cho, TT x) {
    if (q->nS == q->cS) q->S = realloc(q->S, sizeof(TT) * (q->cS *= 2));
    q->S[q->nS] = x; q->bam[cho] = q->nS++;
    if (2 * q->nS > q->cb) { q->cb *= 2; q->bam = realloc(q->bam, 4 * q->cb); memset(q->bam, -1, 4 * q->cb); for (int i = 0; i < q->nS; i++) q->bam[tim_o(q, q->S[i].n, q->S[i].g, q->S[i].h, q->S[i].cat)] = i; }
    return q->nS - 1;
}
static int dung_duoc(San *s, int n, int h, double t, int bac) {
    if (h > 3 || n < NO) return 1;
    L z; z.n = 0; troi_(s, n, h, bac, h ^ 1, &z); lo_(s, n, h, bac, 0, &z); for (int i = 0; i < z.n; i++) if (z.k[i].b > t) return 0; return 1;
}
static int dung_that(Tim *q, int bd, double t, double dai) {
    int np = q->bdi[4 * bd + 3]; double P[4] = {q->bd[bd][2 * np - 2], q->bd[bd][2 * np - 1], q->bd[bd][2 * np - 2], q->bd[bd][2 * np - 1]}; L z; cam_doan(q->s, P, 2, q->bac > 1 ? q->bac : 1, 0.3, 0.3, &z); for (int i = 0; i < z.n; i++) if (z.k[i].b > t && z.k[i].a < t + dai) return 0; return 1;
}
static void nap(Tim *q, int n, int g, int h, double t, double gia, int cha, double roi, int bd, int cut, int cat) {
    int i = tim_o(q, n, g, h, cat), k = q->bam[i]; if (k >= 0 && gia >= q->S[k].gia - 1e-9) return;
    double u = uoc(q, n); if (t + u > q->han) return;
    if (n >= NO) {
        int j = tim_o(q, n, g, 7, cat), b = q->bam[j]; if (b >= 0 && cha >= 0 && gia > q->S[b].gia + 2 * q->re + 1e-6) return;
        if (b < 0) { them_tt(q, j, (TT){n, g, 7, cat, -1, -1, -1, 0, 0, gia, 0}); i = tim_o(q, n, g, h, cat); k = q->bam[i]; } else if (gia < q->S[b].gia) q->S[b].gia = gia;
    }
    TT x = {n, g, h, cat, cha, bd, cut, 0, t, gia, roi}; if (k >= 0) q->S[k] = x; else k = them_tt(q, i, x);
    Dong d = {khoa(gia + u), u, ++q->dem, 0, k}; day(q, d);
    if (q->tran && q->co_dich && q->dich[n] && (q->ung < 0 || gia < q->ung_gia)) { K *kk; int m; nguy_(q->s, n, q->bac, &kk, &m); if (g >= m && cha >= 0 && dung_duoc(q->s, n, h, t, q->bac)) { q->ung = k; q->ung_gia = gia; } }
}
static double gia_doi(double s) { return s + lon(0.0, s - H_[DOI_RE]) * (H_[GIA_DOI] - 1.0) + lon(0.0, s - H_[CHO_NGAN]); }
static int doi_duoc(Tim *q, int k, double t, double roi) {
    San *s = q->s; int h = q->S[k].h; L z; z.n = 0; lo_(s, q->S[k].n, h, q->bac, 0, &z); roi -= H_[T_TROI]; int i = 0; for (; i < z.n; i++) if (z.k[i].a < roi && z.k[i].b > t) break; if (i == z.n) return 1;
    double dai = 0.0;
    while (k >= 0 && q->S[k].h == h) {
        TT *x = &q->S[k];
        if (x->bd >= 0) { int np = q->bdi[4 * x->bd + 3]; double *P = q->bd[x->bd]; if (np > 1) dai += fabs(P[2 * np - 4] - P[2 * np - 2]) + fabs(P[2 * np - 3] - P[2 * np - 1]); }
        else if (x->cut >= 0) { double *P = CAT[x->cut].q; dai += fabs(P[2] - P[4]) + fabs(P[3] - P[5]); }
        else if (x->cha >= 0) { int a = x->n, b = q->S[x->cha].n; dai += fabs(VT[2 * a] - VT[2 * b]) + fabs(VT[2 * a + 1] - VT[2 * b + 1]); }
        if (dai >= 28.0) return 1;
        k = x->cha;
    }
    return 0;
}
static int quay_(int n, int h, int h2) { (void)n; return h < 4 && h2 != h ? (h2 == (h ^ 1) ? 2 : 1) : 0; }
static void di(Tim *q, int k, double t, double gia, int cha, double het, int cat, const Canh *e, double th, int j0) {
    San *s = q->s; int n = q->S[k].n, h = q->S[k].h, bac = q->bac, m = e->m; double T = e->dai / s->v; L cam; K *Km; int nm; cam_canh(s, e->kh, e->c, e->r, bac, 0.0, &cam);
    if (quay_(n, h, e->h) && n >= NO) { int c0 = cam.n; troi_(s, n, h, bac, e->h, &cam); lo_(s, n, h, bac, 0, &cam); if (cam.n > c0) gop(&cam); }
    nguy_(s, m, bac, &Km, &nm);
    for (int j = j0; j <= nm; j++) {
        double roi = som_(j ? lon(t, Km[j - 1].b - T + 1e-6) : t, &cam);
        if (roi > t + H_[DOI_KE] && !doi_duoc(q, k, t, roi)) break;
        if (roi >= het || roi > t + q->toi_da || (n < NO && roi > t + H_[DOI_KE] && cha >= 0)) break;
        if (j < nm && roi + T >= Km[j].a) continue;
        nap(q, m, j, e->h, roi + T, gia + gia_doi(roi - t) + T + th, k, roi, -1, -1, cat);
    }
}
static void di_cat(Tim *q, int k, double t, double gia, double het, int ie, double th, int j0) {
    San *s = q->s; Cat *e = &CAT[ie]; int n = q->S[k].n, h = q->S[k].h, bac = q->bac, m = e->m; double T = e->dai / s->v; L cam, tr; K *Km; int nm; cam_canh(s, e->kh, e->c, e->r, bac, H_[KEO], &cam); nguy_(s, m, bac, &Km, &nm);
    tr.n = 0; troi_(s, m, e->h3, bac, 4, &tr); if (tr.n) { for (int i = 0; i < tr.n; i++) them(&cam, tr.k[i].a - T, tr.k[i].b - T); gop(&cam); }
    if (h < 4) { int c0 = cam.n; lo_(s, n, h, bac, 0, &cam); if (cam.n > c0) gop(&cam); }
    tr.n = 0; lo_(s, e->r * COT + e->c, e->h2, bac, 1, &tr); if (tr.n) { double dq = (fabs(e->q[2] - e->q[0]) + fabs(e->q[3] - e->q[1])) / s->v; for (int i = 0; i < tr.n; i++) them(&cam, tr.k[i].a - dq, tr.k[i].b - dq); gop(&cam); }
    for (int j = j0; j <= nm; j++) {
        double roi = som_(j ? lon(t, Km[j - 1].b - T + 1e-6) : t, &cam);
        if (roi >= het || roi > t + q->toi_da || (roi > t + H_[DOI_KE] && !doi_duoc(q, k, t, roi))) break;
        if (j < nm && roi + T + H_[KEO] >= Km[j].a) continue;
        nap(q, m, j, e->h3, roi + T, gia + gia_doi(roi - t) + T + th, k, roi, -1, ie, 1);
    }
}
static void de_danh(Tim *q, int loai, int k, double t, double gia, int cha, double het, int cat, int e, double th, int m, double T, double som) {
    double cho = som - T - t; if (cho < q->toi_da) { double u = uoc(q, m); Dong d = {khoa(gia + gia_doi(lon(cho, 0.0)) + T + th + u), u, ++q->dem, loai, k, e, cat, gia, het, t, th, cha}; day(q, d); }
}
static void lo_dau(Tim *q, int h0, double dai, L *z) {
    San *s = q->s; double x = q->x, y = q->y, v = s->v, S_[2] = {s->td, q->cu_s}; int P_[2] = {q->giu, q->cu_h}, np = 0; L r; r.n = 0;
    for (int i = 0; i < 2; i++) np += P_[i] >= 0 && P_[i] != h0 && S_[i] > 0.001;
    if (!np || !co_lich(s, x - 36, y - 16, x + 36, y + 39)) return;
    the_gioi(s, s->now + 0.1);
    for (int i = 0; i < 2; i++) if (P_[i] >= 0 && P_[i] != h0 && S_[i] > 0.001) for (int w = 0; w < s->ntg; w++) {
        double P[32], Q[32], R[32], sg = S_[i]; int n = vet(x, y, P_[i], sg * v, s->tg[w], P); DsV d; doan_chay(P, n, 0.3, 0.3, &d); for (int j = 0; j < d.n; j++) { L c; c.n = 0; bo_chay(s, d.v[j].nb, d.v[j].o, 0.0, 0.0, 0.0, &c); for (int a = 0; a < c.n; a++) them(&r, c.k[a].a - sg - 0.02, c.k[a].b); }
        for (int f = 0; f < 2; f++) {
            double xe, ye; if (!f) { xe = P[2 * n - 2]; ye = P[2 * n - 1]; } else { int m = vet(x, y, P_[i], sg * v * 0.5, s->tg[w], Q); xe = Q[2 * m - 2]; ye = Q[2 * m - 1]; }
            int m = vet(xe, ye, h0, be(dai, 24.0), s->tg[w], R); L c; cam_doan(s, R, m, 1, 0.0, 0.0, &c); for (int a = 0; a < c.n; a++) them(&r, c.k[a].a - sg, c.k[a].b);
        }
    }
    gop(&r); for (int i = 0; i < r.n; i++) them(z, r.k[i].a, r.k[i].b);
}
static double dai_(const double *a, const double *b) { return fabs(a[0] - b[0]) + fabs(a[1] - b[1]); }
static void troi_dau(San *s, const double *P, int np, int n, int bac, L *z) {
    L r; r.n = 0; double d0 = 0.0, du = TROI_[bac][0], qua_ = TROI_[bac][1], v = s->v;
    for (int q = 0; q + 1 < np; q++) {
        const double *a = P + 2 * q, *b = a + 2; double dai = dai_(a, b); d0 += dai; if (dai < 0.7) continue;
        int h = huong(a, b), h2; const double *c = q + 2 < np ? P + 2 * q + 4 : b; double d2 = dai_(c, b), xa;
        if (d2 >= 0.7) { h2 = huong(b, c); xa = lon(be(d2, 24.0), 12.0); } else if ((_Nn <= n && n < _Gn && h > 1) || (n < _Nn && h < 2)) { h2 = h > 1 ? 0 : 2; xa = 0.0; } else continue;
        L t; t.n = 0; lo_tai(s, b[0], b[1], h, bac, LO_[bac] * v, H_[T_TROI], &t); for (int i = 0; i < t.n; i++) them(&r, t.k[i].a - d0 / v, t.k[i].b - d0 / v);
        double E[3] = {-du, qua_ / 2, qua_};
        for (int i = 0; i < 3; i++) { double x = b[0] + VC[h] * E[i], y = b[1] + VR[h] * E[i], Q[4] = {x, y, x + VC[h2] * xa, y + VR[h2] * xa}; cam_doan(s, Q, 2, bac, 0.0, 0.0, &t); for (int j = 0; j < t.n; j++) them(&r, t.k[j].a - H_[T_TROI] - d0 / v, t.k[j].b - d0 / v); }
    }
    gop(&r); for (int i = 0; i < r.n; i++) them(z, r.k[i].a, r.k[i].b);
}
static void dich_a(L *z, double s) { for (int i = 0; i < z->n; i++) z->k[i].a -= s; gop(z); }
static void mo_bd(Tim *q, int i) {
    San *s = q->s; int n = q->bdi[4 * i], h = q->bdi[4 * i + 1], nguoc = q->bdi[4 * i + 2], np = q->bdi[4 * i + 3], bac = q->bac, giu = q->giu; double *P = q->bd[i], dai = 0.0, T, now = q->luc, them_ = q->bdt[i]; K *Kn; int nk; L cam, dung; cam.n = dung.n = 0;
    for (int j = 0; j + 1 < np; j++) dai += dai_(P + 2 * j, P + 2 * j + 2);
    T = dai / s->v; int h0 = np > 1 ? huong(P, P + 2) : 0, h1 = h0; double l1 = np > 1 ? dai_(P, P + 2) : 0.0;
    if (dai > 0.7) { if (l1 <= 0.7 && np > 2) { h1 = huong(P + 2, P + 4); l1 = dai_(P + 2, P + 4); } if (giu < 0) T += s->tdg; else if (h1 != giu) T += s->td; } else if (giu >= 0 && h < 4 && h != giu) T += s->td;
    double x0 = INF, x1 = -INF, y0 = INF, y1 = -INF; for (int j = 0; j < np; j++) { x0 = be(x0, P[2 * j]); x1 = lon(x1, P[2 * j]); y0 = be(y0, P[2 * j + 1]); y1 = lon(y1, P[2 * j + 1]); }
    if (now + T + H_[YEN_TRUOC] < som_vung(s, x0 - 44, y0 - 40, x1 + 44, y1 + 47)) nk = 0, Kn = 0;
    else {
        double T0 = dai / s->v; cam_doan_bac(s, P, np, bac, &cam); int hs = h; for (int j = np - 2; j >= 0; j--) if (dai_(P + 2 * j, P + 2 * j + 2) > 0.7) { hs = huong(P + 2 * j, P + 2 * j + 2); break; }
        if (n >= NO && h < 4 && hs != h && dai > 0.7) { L t; t.n = 0; troi_(s, n, hs, bac, h, &t); lo_(s, n, hs, bac, 0, &t); if (t.n) { for (int j = 0; j < t.n; j++) them(&cam, t.k[j].a - T0, t.k[j].b - T0); gop(&cam); } }
        if (n >= NO && h < 4) { int c0 = cam.n; troi_dau(s, P, np, n, bac, &cam); if (cam.n > c0) gop(&cam); }
        double D[4] = {q->x, q->y, q->x, q->y}; cam_doan_bac(s, D, 2, bac, &dung); if (giu >= 0 && s->td != 0.0) lo_tai(s, q->x, q->y, giu, bac, LO_[bac] * s->v, 0.0, &dung); gop(&dung);
        if (dai > 0.7) { if (giu >= 0 && h1 != giu) dich_a(&cam, s->td); int c0 = cam.n; lo_dau(q, h1, l1, &cam); if (cam.n > c0) gop(&cam); }
        else if (giu >= 0 && h < 4 && h != giu) { int c0 = cam.n; lo_dau(q, h, 24.0, &cam); if (cam.n > c0) gop(&cam); }
        if (giu < 0 && dai > 0.7 && s->tdg != 0.0) dich_a(&cam, s->tdg);
        nguy_(s, n, bac, &Kn, &nk);
    }
    for (int g = 0; g <= nk; g++) {
        double roi = som_(g ? lon(now, Kn[g - 1].b - dai / s->v + 1e-6) : now, &cam); int hong = 0;
        if (roi > now) for (int j = 0; j < dung.n; j++) hong |= dung.k[j].a < roi && dung.k[j].b > now;
        if (hong || roi > now + q->toi_da) break;
        if (g < nk && roi + T >= Kn[g].a) continue;
        if (h < 4) them_ += nguoc ? H_[GIA_QUAY] : giu >= 0 && h0 != giu ? H_[GIA_DAU] : 0.0;
        nap(q, n, g, h, roi + T, roi + T + them_, -1, roi, i, -1, q->cat0); break;
    }
}
Tim *tim_moi(San *s, int bac, int can_sach, int tran, int giu, int cu_h, double cu_s, double re, double toi_da, double luc, double han, double x, double y, int cat0, int ndich, const int *dich, const unsigned char *loc, const int *xa, const double *hop, int nbd, const int *bdi, const double *bd, const double *bdt, int moi, const double *tu) {
    Tim *q = calloc(1, sizeof(Tim)); q->s = s; q->bac = bac; q->can_sach = can_sach; q->tran = tran; q->giu = giu; q->cu_h = cu_h; q->cu_s = cu_s; q->re = re; q->toi_da = toi_da; q->luc = luc; q->han = han; q->x = x; q->y = y; q->cat0 = cat0; q->moi = moi; q->ung = -1;
    q->co_dich = ndich >= 0; q->ndich = ndich; for (int i = 0; i < ndich; i++) q->dich[dich[i]] = 1; if (loc) { q->co_loc = 1; memcpy(q->loc, loc, NO); } memcpy(q->xa, xa, sizeof q->xa); if (hop) q->hx0 = hop[0], q->hx1 = hop[1], q->hy0 = hop[2], q->hy1 = hop[3];
    q->cS = 256; q->S = malloc(sizeof(TT) * q->cS); q->cb = 1024; q->bam = malloc(4 * q->cb); memset(q->bam, -1, 4 * q->cb); q->cD = 256; q->D = malloc(sizeof(Dong) * q->cD); q->hag = malloc(32 * TONG); q->hat = q->hag + 2 * TONG; for (int i = 0; i < 2 * TONG; i++) q->hag[i] = INF; q->moi_t = 0;
    if (moi) { q->moi_t = malloc(8 * TONG); for (int i = 0; i < TONG; i++) q->moi_t[i] = NAN; }
    if (tu) {
        K *kk; int m, g = 0, n = (int)tu[0]; nguy_(s, n, bac, &kk, &m); for (; g < m; g++) { if (tu[1] < kk[g].a) break; if (tu[1] <= kk[g].b) { q->kq = 2; return q; } }
        nap(q, n, g, (int)tu[2], tu[1], tu[1], -1, tu[1], -1, -1, (int)tu[3]);
    } else {
        q->nbd = nbd; q->bd = chep(bd, 48 * nbd); q->bdi = chep(bdi, 16 * nbd); q->bdt = chep(bdt, 8 * nbd);
        for (int i = 0; i < nbd; i++) { double u = uoc(q, bdi[4 * i]), d = 0.0; for (int j = 0; j + 1 < bdi[4 * i + 3]; j++) d += dai_(q->bd[i] + 2 * j, q->bd[i] + 2 * j + 2); Dong w = {khoa(luc + d / s->v + bdt[i] + u), u, ++q->dem, 1, i}; day(q, w); }
    }
    return q;
}
void tim_bo(Tim *q) { if (q->trong) tim_bo(q->trong); free(q->S); free(q->bam); free(q->D); free(q->hag); free(q->moi_t); free(q->bd); free(q->bdi); free(q->bdt); free(q); }
/* chay toi lan nhuong ke (moi MO_LUOT nut mot lan, nhu `yield` cua ray.py) -> 0 con dang tim | 1 co (nut dich kq_k; trong != 0: noi them chuoi cua trong) | 2 het | 3 do | 4 loi | 5 can mot lan tim trong (can_trong, dat_trong) */
static void mo_nut(Tim *q, int k);
int tim_buoc(Tim *q) {
    while (!q->kq) {
        if (LOI) { LOI = 0; return q->kq = 4; }
        if (q->cho_trong) {                                /* dang tim doan thoat sau khi toi dich con chay */
            if (!q->trong) return 5;
            int r = tim_buoc(q->trong); q->nut += q->trong->nut; q->trong->nut = 0; if (!r) return 0; if (r == 4) return q->kq = 4;
            q->cho_trong = 0; q->lung |= r == 3; if (r == 1 && q->trong->S[q->trong->kq_k].cha >= 0) return q->kq = 1;
            tim_bo(q->trong); q->trong = 0; mo_nut(q, q->kq_k); continue;
        }
        if (q->cho_nut) {
            int k = q->cho_nut - 1; q->cho_nut = 0;
            if (q->tran && q->luot >= q->tran) { q->kq_k = q->ung; return q->kq = q->ung >= 0 ? 1 : 3; }
            mo_nut(q, k); continue;
        }
        if (!q->nD) return q->kq = q->lung ? 3 : 2;
        Dong d = lay(q);
        if (d.loai == 1) { mo_bd(q, d.k); continue; }
        if (d.loai >= 2) { if (q->S[d.k].gia >= d.gia - 1e-9) { if (d.loai == 2) di(q, d.k, d.t, d.gia, d.cha, d.het, d.cat, &KE[d.e], d.them, 1); else di_cat(q, d.k, d.t, d.gia, d.het, d.e, d.them, 1); } continue; }
        if (q->S[d.k].xong) continue;
        q->luot++; q->nut++;
        if (q->luot % (int)H_[MO_LUOT] == 0) { q->cho_nut = d.k + 1; return 0; }
        mo_nut(q, d.k);
    }
    return q->kq;
}
static void mo_nut(Tim *q, int k) {
    San *s = q->s; TT x = q->S[k]; int n = x.n, h = x.h, g = x.g, cat = x.cat, bac = q->bac, cha = x.cha, m; double t = x.t, gia = x.gia; K *kk; nguy_(s, n, bac, &kk, &m); int sach = g >= m;
    if (!x.xong) {
        q->S[k].xong = 1;
        if (!q->co_dich) { if (sach && (!q->co_loc || q->loc[XEP[n]]) && ((n >= NO && n < _Gn) || (n < NO && !co_duong(s, n))) && dung_duoc(s, n, h, t, bac) && (cha >= 0 || x.bd < 0 || dung_that(q, x.bd, t, INF))) { q->kq = 1; q->kq_k = k; return; } }
        else if (q->dich[n] && q->moi) { if (isnan(q->moi_t[n]) && (cha >= 0 || x.bd < 0 || dung_that(q, x.bd, t, 0.1))) { q->moi_t[n] = t; q->nmoi++; } if (q->nmoi == q->ndich) { q->kq = 2; return; } }
        else if (q->dich[n]) {
            if ((sach || !q->can_sach) && dung_duoc(s, n, h, t, bac) && (cha >= 0 || x.bd < 0 || dung_that(q, x.bd, t, INF))) { q->kq = 1; q->kq_k = k; return; }
            q->cho_trong = 1; q->kq_k = k; return;         /* ray.py dung lan tim trong roi goi tiep (tim_trong) */
        }
    }
    double het = sach ? INF : kk[g].a; if (sach && gia < q->hag[2 * n + cat]) { q->hag[2 * n + cat] = gia; q->hat[2 * n + cat] = t; }
    int cn = co_(s, n), dau = cha < 0, ct = n >= NO && n < _Gn && h < 4 && con_toi(s, n, h); if (cat && n >= _Gn && cn == 1) cat = 0;
    double sn = som_quanh(s, n), v = s->v;
    for (int i = 0; i < SO_KE[n]; i++) {
        Canh *e = &KE[4 * n + i]; int m2 = e->m, cm = co_(s, m2), giua = 0; if (!cm || (cm == 2 && cn != 2 && !dau) || (s->lm[m2] & ~s->lm[n])) continue;
        if (e->h == (h ^ 1) && ct) continue;
        if (n >= _Gn && cn > 1 && !qua(s, n, h, e->h)) continue;
        if (n < NO) { if (!qua_o(s, n, h, e->h)) continue; }
        else if (m2 < NO) { giua = 1; for (int j = 0; j < SO_KE[m2] && giua; j++) { Canh *f = &KE[4 * m2 + j]; if (f->m != n && co_(s, f->m) && qua_o(s, m2, e->h, f->h)) giua = 0; } }
        if (giua && !(q->co_dich && q->dich[m2])) continue;
        double T = e->dai / v; if (q->hag[2 * m2 + cat] < INF && gia + T >= q->hag[2 * m2 + cat] + 2 * q->re && t + T >= q->hat[2 * m2 + cat]) continue;
        int qy = quay_(n, h, e->h); double th = (n >= NO && m2 < NO ? H_[GIA_THANG] : 0.0) + (qy == 2 ? H_[GIA_QUAY] : qy ? q->re : 0.0), som = be(sn, som_quanh(s, m2));
        if (t + T + H_[YEN_TRUOC] < som) { if (t < het) { nap(q, m2, 0, e->h, t + T, gia + T + th, k, t, -1, -1, cat); if (som < INF && (n >= NO || dau)) de_danh(q, 2, k, t, gia, cha, het, cat, 4 * n + i, th, m2, T, som); } }
        else di(q, k, t, gia, cha, het, cat, e, th, 0);
    }
    if (cat || n < NO || cn != 1) return;
    for (int i = 0; i < SO_CAT[n]; i++) {
        Cat *e = &CAT[4 * n + i]; if (e->h2 == (h ^ 1) || s->cx[4 * n + i]) continue; int zg = co_(s, e->gd); if (!(zg == 0 || (zg > 1 && !qua(s, e->gd, e->h3, e->h2))) || co_(s, e->m) != 1) continue;
        double T = e->dai / v, som = be(be(sn, som_quanh(s, e->m)), som_quanh(s, e->r * COT + e->c));
        if (t + T + H_[KEO] + H_[YEN_TRUOC] < som) { if (t < het) { nap(q, e->m, 0, e->h3, t + T, gia + T + H_[GIA_O], k, t, -1, 4 * n + i, 1); if (som < INF) de_danh(q, 3, k, t, gia, cha, het, 1, 4 * n + i, H_[GIA_O], e->m, T, som); } }
        else di_cat(q, k, t, gia, het, 4 * n + i, H_[GIA_O], 0);
    }
}
int can_trong(Tim *q, double *tu) { if (q->cho_trong && !q->trong) { TT *x = &q->S[q->kq_k]; tu[0] = x->n; tu[1] = x->t; tu[2] = x->h < 4 ? x->h : 0; tu[3] = x->cat; return 1; } return 0; }
void dat_trong(Tim *q, Tim *z) { q->trong = z; }
int nut_da_mo(Tim *q) { int z = q->nut; q->nut = 0; return z; }
Tim *lay_trong(Tim *q) { return q->trong; }
int chuoi(Tim *q, int *ra, double *rt) {                  /* chuoi trang thai tu dich ve dau: (n, h, bd, cut), (t, roi) */
    int n = 0; for (int k = q->kq_k; k >= 0 && n < 400; k = q->S[k].cha) { TT *x = &q->S[k]; ra[4 * n] = x->n; ra[4 * n + 1] = x->h; ra[4 * n + 2] = x->bd; ra[4 * n + 3] = x->cut; rt[2 * n] = x->t; rt[2 * n++ + 1] = x->roi; } return n;
}
void gio_toi(Tim *q, double *ra) { memcpy(ra, q->moi_t, 8 * TONG); }
