#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
#include <sys/wait.h>

int tong_uoc_so(int n) {
    int tong = 0;
    for (int i = 1; i <= n; i++) {
        if (n % i == 0) tong += i;
    }
    return tong;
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

    pid_t pid1 = fork();
    if (pid1 == 0) { // tiến trình con 1
        printf("S_child_1 = %d\n", tong_uoc_so(n));
        exit(0);
    } else {
        wait(NULL); // chờ con 1
        int tong_cha = 0;
        for (int i = 1; i <= n; i++) tong_cha += i;
        printf("S_parent = %d\n", tong_cha);

        pid_t pid2 = fork();
        if (pid2 == 0) { // tiến trình con 2
            printf("S_child_2: \n"); 
            printf("Họ và tên: Khưu Trùng Dương - MSSV: 52200154\n");
            exit(0);
        } else {
            wait(NULL); // chờ con 2
        }
    }
    return 0;
}
