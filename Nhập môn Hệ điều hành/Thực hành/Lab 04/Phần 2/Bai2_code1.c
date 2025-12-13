#include <stdio.h>
#include <stdlib.h>
#include <time.h>

int main(int argc, char *argv[]) {
    if (argc != 4) {
        printf("Cách dùng: %s n m file.txt\n", argv[0]);
        return 1;
    }
    int n = atoi(argv[1]);
    int m = atoi(argv[2]);
    char *tenfile = argv[3];

    FILE *f = fopen(tenfile, "w");
    if (!f) {
        printf("Không mở được file!\n");
        return 1;
    }

    srand(time(NULL));
    fprintf(f, "%d %d\n", n, m);
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < m; j++) {
            double x = ((double)rand() / RAND_MAX) * 10;
            fprintf(f, "%.2f ", x);
            printf("%.2f ", x);
        }
        fprintf(f, "\n");
        printf("\n");
    }
    fprintf(f, "Họ và tên: Khưu Trùng Dương - MSSV: 52200154\n");
    fclose(f);
    return 0;
}
