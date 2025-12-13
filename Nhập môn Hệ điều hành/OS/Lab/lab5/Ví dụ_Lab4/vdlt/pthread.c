#include <pthread.h>
#include <stdio.h>
#include <stdlib.h>

int sum;
void *runner(void *param);
int main(int agrc, char *agrv[]){
	pthread_t tid;
	pthread_attr_t attr;
	pthread_attr_init(&attr);
	pthread_create(&tid, &attr, runner, agrv[1]);
	pthread_join(tid, NULL);
	printf("Sum = %d \n",sum);
}
void *runner(void *param){
	int i, upper = atoi(param);
	//printf("%i\n",upper);
	sum = 0;
	for(i= 1;i<=upper;i++)
		sum = sum +i;
	pthread_exit(0);
}
