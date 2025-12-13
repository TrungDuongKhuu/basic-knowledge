#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
#include <time.h>

int isPrimeRand(int n){
	int i;
	for (i=2;i<=n/2;i++){
		if (n%i==0) return 0;
		else continue;
	}
	return 1;
}
int smallestN(int n,int a[]){
	int i,min=a[0];
	for(i=1;i<n;i++){
		if (a[i]<min) min =a[i];
	}
	return min;
}
int largestN(int n,int a[]){
	int i,max=a[0];
	for(i=1;i<n;i++){
		if (a[i]>max) max =a[i];
	}
	return max;
}
int main(int argc, char *argv[]){
	if (argc==1) {
		printf("Vui long nhap fileIn va fileOut\n(Nhap so phan tu mang vao fileIn)\n");
		return 0;
	}
	srand((unsigned)time(0));
 	int n;
 	FILE *in, *out;
 	in = fopen(argv[1],"r");
 	out = fopen(argv[2],"w+");
 	//printf("Nhap so phan tu cua mang: ");
 	fscanf(in,"%d",&n);
 	fprintf(out,"%d\n",n);
 	//printf("rand = %d",rand()%1000+2);
 	int i,a[n];
 	for (i = 0;i<n;i++){
 		int temp = rand()%1000;
 		while (isPrimeRand(temp)==0){
 			temp =rand()%1000;
 		}
 		a[i] = temp;
 	}
 	fprintf(out,"%d\n",smallestN(n,a));
 	fprintf(out,"%d\n",largestN(n,a));
 	for (i = 0;i<n;i++){
 		fprintf(out,"%d\t",a[i]);
 	}
 	fprintf(out,"\n");
 	fclose(in);
 	fclose(out);
 	return 0;
}
