#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>
static int igcd(int a,int b){while(b){int t=a%b;a=b;b=t;}return a;}
int main(int argc,char**argv){
 long N=argc>1?atol(argv[1]):100000000L;
 int P=argc>2?atoi(argv[2]):100;
 uint16_t *tau=calloc(N+2,sizeof(uint16_t));
 if(!tau){perror("calloc");return 1;}
 for(long d=1;d<=N+1;d++) for(long m=d;m<=N+1;m+=d) tau[m]++;
 // first[p][q] for reduced
 long *first=calloc((P+1)*(P+1),sizeof(long));
 int *ftau=calloc((P+1)*(P+1),sizeof(int)); // tau(n)
 long remaining=0;
 for(int p=1;p<=P;p++)for(int q=1;q<=P;q++) if(igcd(p,q)==1) remaining++;
 long found=0; long last_n=0;
 for(long n=1;n<=N;n++){
   int a=tau[n], b=tau[n+1]; int g=igcd(b,a); int p=b/g,q=a/g;
   if(p<=P && q<=P && !first[p*(P+1)+q]){first[p*(P+1)+q]=n; ftau[p*(P+1)+q]=a; found++; last_n=n; if(found==remaining) break;}
 }
 printf("# N=%ld P=%d reduced_pairs=%ld found=%ld last_first_n=%ld\n",N,P,remaining,found,last_n);
 printf("p,q,first_n,tau_n,tau_n_plus_1\n");
 long mx=0; int mp=0,mq=0;
 for(int p=1;p<=P;p++)for(int q=1;q<=P;q++)if(igcd(p,q)==1){
   long n=first[p*(P+1)+q];
   if(n>mx){mx=n;mp=p;mq=q;}
   printf("%d,%d,%ld,%d,%d\n",p,q,n,ftau[p*(P+1)+q], n?tau[n+1]:0);
 }
 printf("# max first n=%ld at %d/%d\n",mx,mp,mq);
 for(int K=5;K<=P;K+= (K<20?1:(K<50?10:50))){
   long tot=0,got=0,mxk=0; int ap=0,aq=0;
   for(int p=1;p<=K;p++)for(int q=1;q<=K;q++)if(igcd(p,q)==1){tot++; long n=first[p*(P+1)+q]; if(n){got++; if(n>mxk){mxk=n;ap=p;aq=q;}}}
   printf("# K=%d reduced=%ld found_by_N=%ld max_first_n=%ld at %d/%d\n",K,tot,got,mxk,ap,aq);
 }
 return 0;
}
