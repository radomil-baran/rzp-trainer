#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
static uint16_t MCO[2187][18],MEO[2048][18],ME[495][18];
static uint8_t dCE[2187*495],dEE[2048*495];
#define E0 494
static int face(int m){return m/3;}
static int opp(int a,int b){return a/2==b/2 && a!=b;}
static void bfs(uint8_t*d,int n1,uint16_t (*T1)[18]){
  int N=n1*495; memset(d,255,N); d[0*495+E0]=0;
  for(int dep=0;dep<20;dep++){int ch=0;
    for(int i=0;i<N;i++) if(d[i]==dep){int a=i/495,e=i%495;
      for(int m=0;m<18;m++){int j=T1[a][m]*495+ME[e][m]; if(d[j]==255){d[j]=dep+1;ch=1;}}}
    if(!ch)break;}
}
static int MAXL; static int path[16]; static FILE*out; static long nsol;
static const char*MN[18]={"U","U'","U2","D","D'","D2","R","R'","R2","L","L'","L2","F","F'","F2","B","B'","B2"};
static void dfs(int co,int eo,int e,int depth,int left){
  // DR?
  if(depth>0 && co==0 && eo==0 && e==E0){
    int last=path[depth-1];
    if(face(last)<2 || last%3!=0) return; // last must be clockwise quarter RLFB
    if(depth>=2){int p=path[depth-2]; if(opp(face(p),face(last)) && p%3!=0) return;}
    fputc(':',out); for(int i=0;i<depth;i++) fputc('a'+path[i],out); nsol++;
    return;
  }
  if(left==0) return;
  int h1=dCE[co*495+e],h2=dEE[eo*495+e]; int h=h1>h2?h1:h2; if(h>left) return;
  for(int m=0;m<18;m++){
    int f=face(m);
    if(depth==0 && f<2) continue;
    if(depth>0){int pf=face(path[depth-1]); if(f==pf) continue; if(opp(f,pf) && f<pf) continue;}
    path[depth]=m;
    dfs(MCO[co][m],MEO[eo][m],ME[e][m],depth+1,left-1);
  }
}
int main(int argc,char**argv){
  int nc=atoi(argv[1]),k=atoi(argv[2]); MAXL=atoi(argv[3]); out=fopen(argv[4],"w");
  FILE*f=fopen("tables.bin","rb"); fread(MCO,2,2187*18,f); fread(MEO,2,2048*18,f); fread(ME,2,495*18,f); fclose(f);
  bfs(dCE,2187,MCO); bfs(dEE,2048,MEO);
  // enumerate combos of 4 from 12 in lexicographic order (matches python COMB)
  int combs[495][4],ci=0;
  for(int a=0;a<12;a++)for(int b=a+1;b<12;b++)for(int c=b+1;c<12;c++)for(int d=c+1;d<12;d++){combs[ci][0]=a;combs[ci][1]=b;combs[ci][2]=c;combs[ci][3]=d;ci++;}
  long nkeys=0;
  for(int co=0;co<2187;co++){
    int v=co,cnt=0,s=0; for(int i=0;i<7;i++){int x=v%3;v/=3;if(x)cnt++;s+=x;} if((3-s%3)%3) cnt++;
    if(cnt!=nc) continue;
    for(int e=0;e<495;e++){int kk=0; for(int i=0;i<4;i++) if(combs[e][i]<8) kk++; if(kk!=k) continue;
      nkeys++; fprintf(out,"%d",co*495+e); dfs(co,0,e,0,MAXL); fputc('\n',out);}
  }
  fclose(out); fprintf(stderr,"keys %ld sols %ld\n",nkeys,nsol);
}
