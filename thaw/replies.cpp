// For every opening move on an R x C sheet: how many winning answers does the second player have, and is the half-turn one among them?
#define main sheet_main
#include "sheet.cpp"
#undef main
int main(int n,char**v){R=atoi(v[1]);C=atoi(v[2]);int N=R*C;
  for(int i=0;i<N;i++){nb[i]=0;int r=i/C,c=i%C;if(r)nb[i]|=1ull<<(i-C);if(r<R-1)nb[i]|=1ull<<(i+C);if(c)nb[i]|=1ull<<(i-1);if(c<C-1)nb[i]|=1ull<<(i+1);}
  u all=(1ull<<N)-1;int lo=999,tot=0,ops=0,mir=0;
  printf("%dx%d answers to each opening (! = half turn fails):\n",R,C);
  for(int i=0;i<N;i++){int k=0;bool m=false;for(int j=0;j<N;j++)if(j!=i&&!sum(all&~(1ull<<i)&~(1ull<<j))){k++;if(j==N-1-i)m=true;}
    printf("%3d%c",k,m?' ':'!');if(i%C==C-1)puts("");lo=min(lo,k);tot+=k;ops++;mir+=m;}
  printf("fewest %d, average %.1f, half turn works for %d of %d\n\n",lo,(double)tot/ops,mir,ops);}
