#include <stdio.h>
#include <stdlib.h>

int main(int argc, char *argv[]) {
    if (argc < 2) {
        fprintf(stderr, "Usage: %s <num1> <num2> ...\n", argv[0]);
        return 1;
    }

    // Khởi tạo max bằng số đầu tiên
    int max = atoi(argv[1]);

    // Duyệt các số còn lại
    for (int i = 2; i < argc; i++) {
        int val = atoi(argv[i]);
        if (val > max) {
            max = val;
        }
    }

    printf("Maximum = %d\n", max);
    return 0;
}
