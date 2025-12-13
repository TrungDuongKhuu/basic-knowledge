#include <stdio.h>
#include <stdlib.h>
#include <fcntl.h>
#include <sys/mman.h>
#include <sys/stat.h>
#include <unistd.h>
#include <semaphore.h>

#define SEM_MUTEX_NAME "/sem-mutex"
#define SEM_FULL_NAME  "/sem-full"
#define SEM_EMPTY_NAME "/sem-empty"

int main(int argc, char **argv) {
    const int BUFFER_SIZE = 10;
    int in = 0;
    const char *name = "OS1";
    int fd;
    int *ptr;

    sem_t *mutex_sem = sem_open(SEM_MUTEX_NAME, O_CREAT, 0660, 1);
    sem_t *full_sem  = sem_open(SEM_FULL_NAME,  O_CREAT, 0660, 0);
    sem_t *empty_sem = sem_open(SEM_EMPTY_NAME, O_CREAT, 0660, BUFFER_SIZE);

    fd = shm_open(name, O_CREAT | O_RDWR, 0666);
    ftruncate(fd, (BUFFER_SIZE + 2) * sizeof(int));
    ptr = (int*) mmap(0, (BUFFER_SIZE + 2) * sizeof(int), PROT_READ|PROT_WRITE, MAP_SHARED, fd, 0);

    ptr[BUFFER_SIZE]     = 0; // count
    ptr[BUFFER_SIZE + 1] = 1; // sending flag

    int n = atoi(argv[1]);
    for (int i = 0; i < n; i++) {
        sem_wait(empty_sem);
        sem_wait(mutex_sem);

        ptr[in] = 1;
        printf("\nSend item %d at index %d", i+1, in);
        in = (in + 1) % BUFFER_SIZE;
        ptr[BUFFER_SIZE]++;

        sem_post(mutex_sem);
        sem_post(full_sem);
    }

    // báo kết thúc và đánh thức consumer
    ptr[BUFFER_SIZE + 1] = 0;
    sem_post(full_sem);

    return 0;
}
