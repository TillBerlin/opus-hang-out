// Floes on an (odd x even) sheet that look the same after half a turn and contain the two middle squares.
// Which ones are second-player wins (value 0)? Sorted by how the middle edge is held: bridge or on a loop.
#include <map>
#define main sheet_main
#include "sheet.cpp"
#undef main
u flood(u f,u m){u o=0;while(f!=o){o=f;for(u t=f;t;t&=t-1)f|=nb[__builtin_ctzll(t)]&m;}return f;}
void show(u m){for(int r=0;r<R;r++){printf("   ");for(int c=0;c<C;c++)putchar(m>>(r*C+c)&1?'#':'.');puts("");}puts("");}
int main(int n,char**v){R=atoi(v[1]);C=atoi(v[2]);int N=R*C,lim=n>3?atoi(v[3]):0;
  for(int i=0;i<N;i++){nb[i]=0;int r=i/C,c=i%C;if(r)nb[i]|=1ull<<(i-C);if(r<R-1)nb[i]|=1ull<<(i+C);if(c)nb[i]|=1ull<<(i-1);if(c<C-1)nb[i]|=1ull<<(i+1);}
  int a=N/2-1,b=N/2;u A=1ull<<a,B=1ull<<b;map<int,map<int,long>> t;map<int,int> shown;map<int,pair<long,long>> holes;
  for(u h=0;h<(1ull<<a);h++){u m=h|A|B;for(u k=h;k;k&=k-1)m|=1ull<<(N-1-__builtin_ctzll(k));
    if(flood(A,m)!=m)continue;
    // is the edge a-b a bridge? flood from a without stepping a->b directly
    u na=nb[a],nbb=nb[b];nb[a]&=~B;nb[b]&=~A;bool loop=flood(A,m)&B;nb[a]=na;nb[b]=nbb;
    int g=floe(m);t[loop][g]++;auto&H=holes[(N-__builtin_popcountll(m))/2];H.first++;if(g)H.second++;
    if((loop?g!=0:g==0)&&shown[loop]++<lim){printf("%s, value %d\n",loop?"loop":"bridge",g);show(m);}}
  for(auto&p:t){printf("%dx%d %s:",R,C,p.first?"middle edge on a loop":"middle edge a bridge ");for(auto&q:p.second)printf("  value %d: %ld",q.first,q.second);puts("");}
  for(auto&p:holes)printf("  %d pairs gone: %ld floes, %ld of them first-player wins\n",p.first,p.second.first,p.second.second);}
