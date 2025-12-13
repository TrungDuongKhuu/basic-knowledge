#include <stdio.h>
#include <stdlib.h>
#include <stdbool.h>
#include <pthread.h>
#include <string.h>

#define NUMBER_OF_CUSTOMERS 5
#define NUMBER_OF_RESOURCES 3
#define MAX_LINE 256

int maximum[NUMBER_OF_CUSTOMERS][NUMBER_OF_RESOURCES];
int allocation[NUMBER_OF_CUSTOMERS][NUMBER_OF_RESOURCES];
int need[NUMBER_OF_CUSTOMERS][NUMBER_OF_RESOURCES];
int available[NUMBER_OF_RESOURCES];

struct MatrixParam {
    int (*matrix)[NUMBER_OF_RESOURCES];
    char *filename;
};


void *read_matrix(void *param);
int safety_algorithm(int *available);
int request_resources(int customer_num, int request[]);
void release_resources(int customer_num, int request[]);


int main(int argc, char **argv) {
    // Usage: ./banker.out A B C <file_maximum> <file_allocation>
    // Example: ./banker.out 10 5 7 task3_maximum.txt task3_allocation.txt
    if (argc < NUMBER_OF_RESOURCES + 3) {
        printf("Usage: %s A B C <file_max> <file_alloc>\n", argv[0]);
        return -1;
    }

    // Step 1: Read total resources (system total)
    int total[NUMBER_OF_RESOURCES];
    for (int i = 0; i < NUMBER_OF_RESOURCES; i++)
        total[i] = atoi(argv[i + 1]);

    // Step 2: Read matrix files using 2 threads
    pthread_t tid1, tid2;
    struct MatrixParam maxParam = {maximum, argv[NUMBER_OF_RESOURCES + 1]};
    struct MatrixParam allocParam = {allocation, argv[NUMBER_OF_RESOURCES + 2]};
    pthread_create(&tid1, NULL, read_matrix, &maxParam);
    pthread_create(&tid2, NULL, read_matrix, &allocParam);
    pthread_join(tid1, NULL);
    pthread_join(tid2, NULL);

    // Step 3: Compute Available = Total - Σ(Allocation)
    for (int j = 0; j < NUMBER_OF_RESOURCES; j++) {
        int sum_alloc = 0;
        for (int i = 0; i < NUMBER_OF_CUSTOMERS; i++)
            sum_alloc += allocation[i][j];
        available[j] = total[j] - sum_alloc;
    }

    // Step 4: Compute Need = Maximum - Allocation
    for (int i = 0; i < NUMBER_OF_CUSTOMERS; i++)
        for (int j = 0; j < NUMBER_OF_RESOURCES; j++)
            need[i][j] = maximum[i][j] - allocation[i][j];

    // Display matrices
    printf("Total resources:     [%d %d %d]\n", total[0], total[1], total[2]);
    printf("Available resources: [%d %d %d]\n\n", available[0], available[1], available[2]);

    printf("Maximum Matrix:\n");
    for (int i = 0; i < NUMBER_OF_CUSTOMERS; i++) {
        for (int j = 0; j < NUMBER_OF_RESOURCES; j++)
            printf("%3d ", maximum[i][j]);
        printf("\n");
    }

    printf("\nAllocation Matrix:\n");
    for (int i = 0; i < NUMBER_OF_CUSTOMERS; i++) {
        for (int j = 0; j < NUMBER_OF_RESOURCES; j++)
            printf("%3d ", allocation[i][j]);
        printf("\n");
    }

    printf("\nNeed Matrix:\n");
    for (int i = 0; i < NUMBER_OF_CUSTOMERS; i++) {
        for (int j = 0; j < NUMBER_OF_RESOURCES; j++)
            printf("%3d ", need[i][j]);
        printf("\n");
    }

    // Step 5: Input request from keyboard
    int customer_num;
    int request[NUMBER_OF_RESOURCES];
    printf("\nNhap chi so tien trinh (0-%d): ", NUMBER_OF_CUSTOMERS - 1);
    scanf("%d", &customer_num);
    printf("Nhap so luong tai nguyen muon yeu cau (A B C): ");
    for (int i = 0; i < NUMBER_OF_RESOURCES; i++)
        scanf("%d", &request[i]);

    // Step 6: Handle request
    request_resources(customer_num, request);

    // Step 7: Simulate release (for testing)
    printf("\n--- Tra lai tai nguyen ---\n");
    release_resources(customer_num, request);

    return 0;
}


void *read_matrix(void *param) {
    struct MatrixParam *p = (struct MatrixParam *)param;
    FILE *fp = fopen(p->filename, "r");
    if (fp == NULL) {
        printf("Khong the mo file %s\n", p->filename);
        pthread_exit(NULL);
    }

    char line[MAX_LINE];
    for (int i = 0; i < NUMBER_OF_CUSTOMERS; i++) {
        if (fgets(line, MAX_LINE, fp) == NULL) break;
        char *token = strtok(line, " \t\n");
        int j = 0;
        while (token != NULL && j < NUMBER_OF_RESOURCES) {
            p->matrix[i][j++] = atoi(token);
            token = strtok(NULL, " \t\n");
        }
    }
    fclose(fp);
    pthread_exit(NULL);
}


int safety_algorithm(int *available) {
    int i, j, k;
    int ans[NUMBER_OF_CUSTOMERS], ind = 0;
    bool Finish[NUMBER_OF_CUSTOMERS] = {false};
    int work[NUMBER_OF_RESOURCES];

    for (i = 0; i < NUMBER_OF_RESOURCES; i++)
        work[i] = available[i];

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

    for (i = 0; i < NUMBER_OF_CUSTOMERS; i++)
        if (!Finish[i]) {
            printf("The system is UNSAFE.\n");
            return -1;
        }

    printf("\nSAFE Sequence: ");
    for (i = 0; i < NUMBER_OF_CUSTOMERS - 1; i++)
        printf("P%d -> ", ans[i]);
    printf("P%d\n", ans[NUMBER_OF_CUSTOMERS - 1]);
    return 0;
}


int request_resources(int customer_num, int request[]) {
    int i;

    for (i = 0; i < NUMBER_OF_RESOURCES; i++) {
        if (request[i] > need[customer_num][i]) {
            printf("Error: P%d yeu cau vuot qua NEED.\n", customer_num);
            return -1;
        }
    }

    for (i = 0; i < NUMBER_OF_RESOURCES; i++) {
        if (request[i] > available[i]) {
            printf("P%d phai cho (khong du tai nguyen kha dung).\n", customer_num);
            return -1;
        }
    }

    for (i = 0; i < NUMBER_OF_RESOURCES; i++) {
        available[i] -= request[i];
        allocation[customer_num][i] += request[i];
        need[customer_num][i] -= request[i];
    }

    if (safety_algorithm(available) == 0) {
        printf("Yeu cau cua P%d duoc chap nhan (an toan).\n", customer_num);
        return 0;
    } else {
        printf("Yeu cau cua P%d bi tu choi (khong an toan).\n", customer_num);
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

    for (i = 0; i < NUMBER_OF_RESOURCES; i++) {
        if (request[i] > allocation[customer_num][i]) {
            printf("Error: P%d khong the tra nhieu hon so dang giu.\n", customer_num);
            return;
        }
    }

    for (i = 0; i < NUMBER_OF_RESOURCES; i++) {
        available[i] += request[i];
        allocation[customer_num][i] -= request[i];
        need[customer_num][i] += request[i];
    }

    printf("P%d da tra tai nguyen: [%d %d %d]\n", customer_num, request[0], request[1], request[2]);
    printf("Available moi = [%d %d %d]\n", available[0], available[1], available[2]);
}
