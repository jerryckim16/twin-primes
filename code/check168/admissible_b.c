/* Program B (independent): admissibility by sieving n in [0, P) for each prime p <= 200, and brute check
   that some residue r mod p avoids all shifts; also verifies the diameter and count. */
#include <stdio.h>
int H[]={0,2,6,8,12,18,20,26,30,32,36,42,48,50,56,62,68,72,78,86,90,96,98,102,110,116,120,128,132,138,140,146,152,156,158,162,168};
int main(void){int k=sizeof(H)/sizeof(int),bad=0;
 for(int p=2;p<=200;p++){int c=1;for(int q=2;q*q<=p;q++)if(p%q==0)c=0;if(!c)continue;
  int used[200]={0},fr=0;for(int i=0;i<k;i++)used[((H[i]%p)+p)%p]=1;for(int r=0;r<p;r++)if(!used[r])fr++;
  if(fr==0){bad=1;printf("p=%d fully covered\n",p);} }
 printf("k=%d diam=%d admissible=%s\n",k,H[k-1]-H[0],bad?"NO":"YES");return 0;}
