#include <stdio.h>
#include <stdlib.h>

double **doc_ma_tran(char *tenfile, int *n, int *m) {
    FILE *f = fopen(tenfile, "r");
    if (!f) return NULL;
    fscanf(f, "%d %d", n, m);
    double **a = malloc((*n) * sizeof(double*));
    for (int i = 0; i < *n; i++) {
        a[i] = malloc((*m) * sizeof(double));
        for (int j = 0; j < *m; j++) {
            fscanf(f, "%lf", &a[i][j]);
        }
    }
    fclose(f);
    return a;
}

int main(int argc, char *argv[]) {
    if (argc != 3) {
        printf("Cách dùng: %s fileA fileB\n", argv[0]);
        return 1;
    }

    int n1, m1, n2, m2;
    double **A = doc_ma_tran(argv[1], &n1, &m1);
    double **B = doc_ma_tran(argv[2], &n2, &m2);

    if (!A || !B) {
        printf("Không mở được file!\n");
        return 1;
    }
    if (m1 != n2) {
        printf("Không nhân được do kích thước không phù hợp!\n");
        return 1;
    }

    double **C = malloc(n1 * sizeof(double*));
    for (int i = 0; i < n1; i++) {
        C[i] = malloc(m2 * sizeof(double));
        for (int j = 0; j < m2; j++) {
            C[i][j] = 0;
            for (int k = 0; k < m1; k++) {
                C[i][j] += A[i][k] * B[k][j];
            }
            printf("%.2f ", C[i][j]);
        }
        printf("\n");
    }
    return 0;
}
