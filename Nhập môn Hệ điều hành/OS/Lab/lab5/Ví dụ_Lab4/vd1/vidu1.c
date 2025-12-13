#include <pthread.h>
#include <stdio.h>
#include <stdlib.h>//goi ham atoi()
#include <unistd.h>// goi ham sleep() /fork()/

void* thr1(void* ar){
    printf("This is thread %d\n",*((int*) ar));
    sleep(2);
}

int main(int argc, char* argv[]){
    int i;
    int num=atoi(argv[1]);
    pthread_t tid[num];
    for(i=0; i<num; i++){
        pthread_create(&tid[i], NULL, thr1, (void*) &tid[i]);
    }
    // Hàm sleep(int n) dùng để tạo 1 khoảng thời gian “ngủ” cho chương trình (n giây). 
    // Để dùng nó ta phải khai báo thư viện <unistd.h>
    sleep(3);
    return(0);
}
