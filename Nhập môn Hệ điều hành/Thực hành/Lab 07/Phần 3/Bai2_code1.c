#include <pthread.h>
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>

#define BUFFER_SIZE 5
#define PRODUCE_COUNT 10

int buffer[BUFFER_SIZE];
int count = 0;

volatile int ready = 0;
int data = 0;

#define MEMORY_BARRIER() __sync_synchronize()

void *producer_barrier(void *arg) {
    for (int i = 0; i < PRODUCE_COUNT; i++) {
        data = i;
        MEMORY_BARRIER();
        ready = 1;

        printf("[Producer] Produced data = %d\n", i);
        usleep(100000);

        while (ready == 1);
    }
    pthread_exit(NULL);
}

void *consumer_barrier(void *arg) {
    for (int i = 0; i < PRODUCE_COUNT; i++) {
        while (ready == 0);
        MEMORY_BARRIER();
        printf("           [Consumer] Consumed data = %d\n", data);
        ready = 0;
        usleep(150000);
    }
    pthread_exit(NULL);
}

int main() {
    pthread_t prod, cons;

    pthread_create(&prod, NULL, producer_barrier, NULL);
    pthread_create(&cons, NULL, consumer_barrier, NULL);

    pthread_join(prod, NULL);
    pthread_join(cons, NULL);

    return 0;
}
