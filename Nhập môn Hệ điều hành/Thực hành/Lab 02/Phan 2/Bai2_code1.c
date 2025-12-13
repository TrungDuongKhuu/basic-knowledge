#include <stdio.h>
#include <string.h>

int main(int argc, char *argv[]) {
    if (argc != 2) {
        fprintf(stderr, "Usage: %s <string>\n", argv[0]);
        return 1;
    }

    char *input = argv[1];
    size_t len = strlen(input);

    // Sao chép ra buffer mới để đảo ngược (tránh sửa trực tiếp argv)
    char reversed[len + 1];
    for (size_t i = 0; i < len; i++) {
        reversed[i] = input[len - 1 - i];
    }
    reversed[len] = '\0';

    printf("%s\n", reversed);
    return 0;
}
