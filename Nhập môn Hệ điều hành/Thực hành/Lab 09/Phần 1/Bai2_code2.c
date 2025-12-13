#include <stdio.h>
#include <stdlib.h>
#include <fcntl.h>
#include <sys/mman.h>
#include <sys/stat.h>
#include <unistd.h>
#include <semaphore.h>
#include <errno.h>

#define SEM_MUTEX_NAME "/sem-mutex"
#define SEM_FULL_NAME  "/sem-full"
#define SEM_EMPTY_NAME "/sem-empty"

int main() {
    const int BUFFER_SIZE = 10;
    int out = 0, receive = 0;
    const char *name = "OS1";
    int fd;
    int *ptr;

    sem_t *mutex_sem=NULL, *full_sem=NULL, *empty_sem=NULL;

    // Đợi Producer tạo semaphores
    while ((mutex_sem = sem_open(SEM_MUTEX_NAME, O_RDWR)) == SEM_FAILED ||
           (full_sem  = sem_open(SEM_FULL_NAME,  O_RDWR)) == SEM_FAILED ||
           (empty_sem = sem_open(SEM_EMPTY_NAME, O_RDWR)) == SEM_FAILED) {
        sleep(1);
    }

    // Đợi Producer tạo shared memory
    while ((fd = shm_open(name, O_RDWR, 0666)) == -1) {
        sleep(1);
    }

    ptr = (int*) mmap(0, (BUFFER_SIZE + 2) * sizeof(int), PROT_READ|PROT_WRITE, MAP_SHARED, fd, 0);

    for (;;) {
        // Chờ có dữ liệu (hoặc tín hiệu kết thúc)
        sem_wait(full_sem);

        sem_wait(mutex_sem);
        int sending = ptr[BUFFER_SIZE + 1];
        int count   = ptr[BUFFER_SIZE];

        if (count == 0 && sending == 0) {
            // không còn dữ liệu và producer đã kết thúc
            sem_post(mutex_sem);
            break;
        }

        // đọc 1 ô
        receive += ptr[out];
        printf("\nReceive %d at index %d", receive, out);
        out = (out + 1) % BUFFER_SIZE;
        ptr[BUFFER_SIZE]--;
        sem_post(mutex_sem);

        sem_post(empty_sem);
    }

    // dọn dẹp
    shm_unlink(name);
    sem_unlink(SEM_MUTEX_NAME);
    sem_unlink(SEM_FULL_NAME);
    sem_unlink(SEM_EMPTY_NAME);
    return 0;
}
