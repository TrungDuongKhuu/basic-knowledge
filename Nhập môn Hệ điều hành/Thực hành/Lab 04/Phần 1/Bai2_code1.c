#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
#include <sys/wait.h>

void day_collatz(int n) {
    while (n != 1) {
        printf("%d, ", n);
        if (n % 2 == 0) n /= 2;
        else n = 3*n + 1;
    }
    printf("1\n");
}

int main(int argc, char *argv[]) {
    if (argc != 2) {
        printf("Cách dùng: %s n\n", argv[0]);
        return 1;
    }
    int n = atoi(argv[1]);
    if (n <= 0) {
        printf("n phải là số nguyên dương!\n");
        return 1;
    }

    pid_t pid = fork();
    if (pid == 0) { // tiến trình con
        day_collatz(n);
        printf("Kết thúc tiến trình con\n");
        exit(0);
    } else {
        wait(NULL); // cha chờ con
    }
    return 0;
}
