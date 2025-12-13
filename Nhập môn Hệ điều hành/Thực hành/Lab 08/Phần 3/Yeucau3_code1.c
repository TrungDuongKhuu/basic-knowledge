#include <stdio.h>
#include <stdbool.h>
#include <stdlib.h>

#define NUMBER_OF_CUSTOMERS 5
#define NUMBER_OF_RESOURCES 3

int maximum[NUMBER_OF_CUSTOMERS][NUMBER_OF_RESOURCES] = {
    {7, 5, 3},
    {3, 2, 2},
    {9, 0, 2},
    {2, 2, 2},
    {4, 3, 3}
};

int allocation[NUMBER_OF_CUSTOMERS][NUMBER_OF_RESOURCES] = {
    {0, 1, 0},
    {2, 0, 0},
    {3, 0, 2},
    {2, 1, 1},
    {0, 0, 2}
};

int need[NUMBER_OF_CUSTOMERS][NUMBER_OF_RESOURCES];
int available[NUMBER_OF_RESOURCES];


int safety_algorithm(int *available);
int request_resources(int customer_num, int request[]);
void release_resources(int customer_num, int request[]);


int main(int argc, char **argv) {
    // Input format:
    // ./P3_YC1 A B C <ProcessID> rA rB rC
    // Example: ./P3_YC1 3 3 2 1 1 0 2
    if (argc < NUMBER_OF_RESOURCES * 2 + 2) {
        printf("Usage: %s A B C <ProcessID> rA rB rC\n", argv[0]);
        return -1;
    }

    // Read Available
    for (int i = 0; i < NUMBER_OF_RESOURCES; i++)
        available[i] = atoi(argv[i + 1]);

    // Read process ID
    int customer_num = atoi(argv[NUMBER_OF_RESOURCES + 1]);

    // Read request vector
    int request[NUMBER_OF_RESOURCES];
    for (int i = 0; i < NUMBER_OF_RESOURCES; i++)
        request[i] = atoi(argv[NUMBER_OF_RESOURCES + 2 + i]);

    // Compute NEED matrix
    for (int i = 0; i < NUMBER_OF_CUSTOMERS; i++)
        for (int j = 0; j < NUMBER_OF_RESOURCES; j++)
            need[i][j] = maximum[i][j] - allocation[i][j];

    printf("Available = [%d %d %d]\n", available[0], available[1], available[2]);
    printf("Request from P%d = [%d %d %d]\n", customer_num, request[0], request[1], request[2]);

    // Request resources
    request_resources(customer_num, request);

    // Simulate releasing same resources (for testing)
    printf("\n--- Releasing resources ---\n");
    release_resources(customer_num, request);

    return 0;
}


int safety_algorithm(int *available) {
    int i, j, k;
    int ans[NUMBER_OF_CUSTOMERS], ind = 0;
    bool Finish[NUMBER_OF_CUSTOMERS] = {false};
    int work[NUMBER_OF_RESOURCES];

    // STEP 1: Initialize work = available
    for (i = 0; i < NUMBER_OF_RESOURCES; i++)
        work[i] = available[i];

    // STEP 2: Find process that can finish
    for (k = 0; k < NUMBER_OF_CUSTOMERS; k++) {
        for (i = 0; i < NUMBER_OF_CUSTOMERS; i++) {
            if (!Finish[i]) {
                int flag = 0;
                for (j = 0; j < NUMBER_OF_RESOURCES; j++) {
                    if (need[i][j] > work[j]) {
                        flag = 1;
                        break;
                    }
                }
                if (flag == 0) {
                    ans[ind++] = i;
                    for (int y = 0; y < NUMBER_OF_RESOURCES; y++)
                        work[y] += allocation[i][y];
                    Finish[i] = true;
                }
            }
        }
    }

    // STEP 3: Check if all processes finished
    for (i = 0; i < NUMBER_OF_CUSTOMERS; i++)
        if (!Finish[i]) {
            printf("The system is UNSAFE.\n");
            return -1;
        }

    printf("SAFE Sequence: ");
    for (i = 0; i < NUMBER_OF_CUSTOMERS - 1; i++)
        printf("P%d -> ", ans[i]);
    printf("P%d\n", ans[NUMBER_OF_CUSTOMERS - 1]);
    return 0;
}


int request_resources(int customer_num, int request[]) {
    int i;

    // Step 1: Check if request > need
    for (i = 0; i < NUMBER_OF_RESOURCES; i++) {
        if (request[i] > need[customer_num][i]) {
            printf("Error: P%d yêu cầu vượt quá NEED.\n", customer_num);
            return -1;
        }
    }

    // Step 2: Check if request > available
    for (i = 0; i < NUMBER_OF_RESOURCES; i++) {
        if (request[i] > available[i]) {
            printf("P%d phải chờ (không đủ tài nguyên khả dụng).\n", customer_num);
            return -1;
        }
    }

    // Step 3: Pretend allocation
    for (i = 0; i < NUMBER_OF_RESOURCES; i++) {
        available[i] -= request[i];
        allocation[customer_num][i] += request[i];
        need[customer_num][i] -= request[i];
    }

    // Step 4: Check safety
    if (safety_algorithm(available) == 0) {
        printf("Yêu cầu của P%d được chấp thuận (trạng thái an toàn).\n", customer_num);
        return 0;
    } else {
        printf("Yêu cầu của P%d bị từ chối (trạng thái không an toàn).\n", customer_num);
        // Rollback
        for (i = 0; i < NUMBER_OF_RESOURCES; i++) {
            available[i] += request[i];
            allocation[customer_num][i] -= request[i];
            need[customer_num][i] += request[i];
        }
        return -1;
    }
}


void release_resources(int customer_num, int request[]) {
    int i;

    // Step 1: Check if process holds enough to release
    for (i = 0; i < NUMBER_OF_RESOURCES; i++) {
        if (request[i] > allocation[customer_num][i]) {
            printf("Error: P%d không thể trả nhiều hơn số tài nguyên đang giữ!\n", customer_num);
            return;
        }
    }

    // Step 2: Update matrices
    for (i = 0; i < NUMBER_OF_RESOURCES; i++) {
        available[i] += request[i];
        allocation[customer_num][i] -= request[i];
        need[customer_num][i] += request[i];
    }

    printf("P%d đã trả tài nguyên: [%d %d %d]\n", customer_num, request[0], request[1], request[2]);
    printf("Cập nhật Available = [%d %d %d]\n", available[0], available[1], available[2]);
}
