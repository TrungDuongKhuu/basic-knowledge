#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>

int isPrime(int n){
	int i;
	for (i=2;i<=n/2;i++){
		if (n%i==0) return 0;
		else continue;
	}
	return 1;
}
void DelArr(int c,int a[],int x)
{
	int i;
	for (i=x;i<c-1;i++){
		a[i] =a[i+1];
	}
	a[c-1]=-1;
}
void sortA(int n, int a[]){
	int i,j;
	for (i =0;i<n-1;i++){
		for (j=i+1;j<n;j++){
			if (a[i]>a[j]){
				int temp = a[j];
				a[j] =a[i];
				a[i] = temp;
			}
		}
	}
}
int main(int argc, char *argv[]){
	int c,c2;
	FILE *in, *out;
	in = fopen(argv[1],"r");
	out = fopen(argv[2],"w+");
	fscanf(in,"%d",&c);
	int a[c],k=0,i=0;
	while((fscanf(in,"%d",&c2))!=EOF) {
			a[i++] = c2;
	}
	int dem=0;
	for (i=0;i<c;i++){
		if (a[i]==-1) continue;
		else if (isPrime(a[i])==0) {
			DelArr(c,a,i);
			i--;
			dem++;
		}
	}
	fprintf(out,"%d\n",c-dem);
	int sum=0;
	for (i =0; i<c-dem;i++){
		sum+=a[i];
	}
	fprintf(out,"Sum = %d\n",sum);
	for (i=0;i<c-dem;i++){
		fprintf(out,"%d ",a[i]);
	}
	fprintf(out,"\n");
	sortA(c-dem,a);
	for (i=0;i<c-dem;i++){
		fprintf(out,"%d ",a[i]);
	}	
	fprintf(out,"\n");
	fclose(in);
	fclose(out);
	return 0;
}
