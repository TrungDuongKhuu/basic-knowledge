#include <stdio.h>
#include <stdlib.h>

int main(int argc, char *argv[]) {
    if (argc < 2) {
        // Nếu không có tham số nào ngoài tên chương trình
        fprintf(stderr, "Usage: %s n1 n2 ...\n", argv[0]);
        return 1;
    }

    int sum = 0;
    for (int i = 1; i < argc; i++) {
        sum += atoi(argv[i]);  // chuyển chuỗi -> số nguyên
    }

    printf("sum = %d\n", sum);
    return 0;
}
