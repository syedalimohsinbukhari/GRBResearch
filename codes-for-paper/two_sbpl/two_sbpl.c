/* Double smoothly broken power law (2SBPL) for RMFIT 4.3.2, term 32 (MFIT_USER_FUNC A).
 *
 * Ravasio et al. 2018 (A&A 613, A16; arXiv:1711.03106), section 2.4, normalised to the flux at a pivot energy.
 * rmfit_2sbpl.sh loads this library with LD_PRELOAD, so it replaces the function of the same name in RMFIT's mfit.so.
 *
 * Interface, read from the call in mfit.so: real(4) function mfit_user_func_a(energy, param(10)), passed by reference.
 * Energies in keV (RMFIT's photon model convention), flux in ph s^-1 cm^-2 keV^-1.
 *
 * p[0] flux at the pivot  p[1] alpha1  p[2] E_break  p[3] alpha2  p[4] E_peak (of nu F_nu)  p[5] beta
 * p[6] n1 (<=0: 5.38)     p[7] n2 (<=0: 2.69)        p[8] pivot (<=0: 100 keV)              p[9] unused
 */
#include <math.h>
#include <stdio.h>

#define N1_DEFAULT 5.38
#define N2_DEFAULT 2.69
#define PIVOT_DEFAULT_KEV 100.0
/* E_peak exists only for beta < -2 < alpha2. Beyond these limits the function stops changing with the parameter. */
#define BETA_MAX (-2.01)
#define ALPHA2_MIN (-1.99)

/* ln(exp(a) + exp(b)) without overflow */
static double log_add(double a, double b) {
    double m = a > b ? a : b;
    return m + log(exp(a - m) + exp(b - m));
}

static double log_shape(double energy, const float *p, double n1, double n2) {
    double alpha1 = p[1], alpha2 = p[3], beta = p[5];
    if (alpha2 < ALPHA2_MIN) alpha2 = ALPHA2_MIN;
    if (beta > BETA_MAX) beta = BETA_MAX;
    double ln_e = log(energy), ln_eb = log(p[2]);
    double ln_ej = log(p[4]) + log(-(alpha2 + 2.0) / (beta + 2.0)) / ((beta - alpha2) * n2);
    double at_e = n2 / n1 * log_add(-alpha1 * n1 * (ln_e - ln_eb), -alpha2 * n1 * (ln_e - ln_eb));
    double at_ej = n2 / n1 * log_add(-alpha1 * n1 * (ln_ej - ln_eb), -alpha2 * n1 * (ln_ej - ln_eb));
    return -log_add(at_e, -beta * n2 * (ln_e - ln_ej) + at_ej) / n2;
}

float mfit_user_func_a_(const float *energy, const float *p) {
    /* Shown once per session: without this line in the terminal, RMFIT is running its own user function. */
    static int announced = 0;
    if (!announced) {
        announced = 1;
        fprintf(stderr, "2SBPL: model active (term 32)\n");
    }
    double n1 = p[6] > 0 ? p[6] : N1_DEFAULT;
    double n2 = p[7] > 0 ? p[7] : N2_DEFAULT;
    double pivot = p[8] > 0 ? p[8] : PIVOT_DEFAULT_KEV;
    if (!(*energy > 0) || !(p[2] > 0) || !(p[4] > 0)) return 0.0f;
    return (float)(p[0] * exp(log_shape(*energy, p, n1, n2) - log_shape(pivot, p, n1, n2)));
}
