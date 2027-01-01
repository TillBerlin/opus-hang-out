// Thaw on an R x C sheet: exact Grundy values, memoised per floe (connected piece).
// ./sheet R C  -> value, and a map of winning opening moves
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <algorithm>
#include <unordered_map>
using namespace std; typedef uint64_t u;
int R,C; u nb[40]; unordered_map<u,uint8_t> memo;
u norm(u m){ // slide to the corner, then smallest of the board's reflections
  u best=~0ull; int r0=R,c0=C,r1=0,c1=0;
  for(u t=m;t;t&=t-1){int i=__builtin_ctzll(t),r=i/C,c=i%C;r0=min(r0,r);r1=max(r1,r);c0=min(c0,c);c1=max(c1,c);}
  for(int f=0;f<4;f++){u k=0;for(u t=m;t;t&=t-1){int i=__builtin_ctzll(t),r=i/C,c=i%C;
    r=f&1?r1-r:r-r0;c=f&2?c1-c:c-c0;k|=1ull<<(r*C+c);}best=min(best,k);}
  return best;}
int floe(u m);
int sum(u m){int x=0;while(m){u f=m&-m,o=0;while(f!=o){o=f;for(u t=f;t;t&=t-1)f|=nb[__builtin_ctzll(t)]&m;}
  m&=~f;if(f&(f-1))x^=floe(f);}return x;}
int floe(u m){m=norm(m);auto it=memo.find(m);if(it!=memo.end())return it->second;
  u s=0;for(u t=m;t;t&=t-1)s|=1ull<<sum(m&~(t&-t));
  int g=__builtin_ctzll(~s);memo[m]=g;return g;}
int main(int a,char**v){R=atoi(v[1]);C=atoi(v[2]);
  for(int i=0;i<R*C;i++){nb[i]=0;int r=i/C,c=i%C;if(r)nb[i]|=1ull<<(i-C);if(r<R-1)nb[i]|=1ull<<(i+C);if(c)nb[i]|=1ull<<(i-1);if(c<C-1)nb[i]|=1ull<<(i+1);}
  u all=(1ull<<(R*C))-1;int g=sum(all);printf("%dx%d value %d  %s wins  (%zu floes)\n",R,C,g,g?"first":"second",memo.size());
  {static long h[2][9];for(auto&p:memo){int n=__builtin_popcountll(p.first);h[n&1][min(8,(int)p.second)]++;}
for(int q=0;q<2;q++){printf("%s floes, by value 0..8+:",q?"odd ":"even");for(int j=0;j<9;j++)printf(" %ld",h[q][j]);puts("");}}
if(a>3)for(int r=0;r<R;r++){for(int c=0;c<C;c++)putchar(sum(all&~(1ull<<(r*C+c)))?'.':'*');puts("");}}
