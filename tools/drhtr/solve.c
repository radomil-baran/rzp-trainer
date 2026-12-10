#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
int Mcp[18][8],Mco[18][8],Mep[18][12],Meo[18][12];
const char*MN[18]={"U","U'","U2","R","R'","R2","F","F'","F2","D","D'","D2","L","L'","L2","B","B'","B2"};
static int fact[9]={1,1,2,6,24,120,720,5040,40320};
int rankp(int*p){int r=0;for(int i=0;i<8;i++){int c=0;for(int j=i+1;j<8;j++)if(p[j]<p[i])c++;r+=c*fact[7-i];}return r;}
void unrankp(int r,int*p){int used[8]={0};for(int i=0;i<8;i++){int c=r/fact[7-i];r%=fact[7-i];for(int j=0;j<8;j++)if(!used[j]){if(c==0){p[i]=j;used[j]=1;break;}c--;}}}
int cocoord(int*co){int v=0;for(int i=0;i<7;i++)v=v*3+co[i];return v;}
void codecode(int v,int*co){int s=0;for(int i=6;i>=0;i--){co[i]=v%3;v/=3;s+=co[i];}co[7]=(3-s%3)%3;}
static uint16_t cpm[40320][18]; static uint16_t com[2187][18];
static uint8_t *CT; static uint8_t *ET; static char isG[40320];
int Cn[13][13];
/* edge coord: labels per position (0 S,1 M,2 E) + eo bits */
int lab_of_piece(int p){ if(p>=8) return 2; return (p&1)?1:0; } /* UR0 UF1 UL2 UB3 DR4 DF5 DL6 DB7 : odd=M */
int ecoord(int*lab,int*eo){ /* rank E positions among 12, then M among remaining 8 */
  int r1=0,k=4; for(int i=11;i>=0&&k>0;i--){ if(lab[i]==2){ r1+=Cn[i][k]; k--; } }
  int r2=0; k=4; int j=0; int idx[8]; for(int i=0;i<12;i++) if(lab[i]!=2) idx[j++]=i;
  for(int t=7;t>=0&&k>0;t--){ if(lab[idx[t]]==1){ r2+=Cn[t][k]; k--; } }
  int o=0; for(int i=0;i<11;i++) o=o*2+eo[i];
  return ((r1*70)+r2)*2048+o;
}
long ESZ=495L*70*2048;
int DRONLY=0; int QTMAX=99; int path[32]; long long nodes; FILE*out; int curcase; int maxsol=5000; int cnt[32];
int goal(int cpi,int coi,int*lab,int*eo){ if(!isG[cpi]||coi) return 0; for(int i=0;i<12;i++){ if(eo[i]) return 0; int want=(i>=8)?2:((i&1)?1:0); if(lab[i]!=want) return 0;} return 1; }
static inline int ishalf(int m){return m%3==2;}
void dfs(int cpi,int coi,int*lab,int*eo,int depth,int left,int pf,int lastblk_half,int q){
  if(q>QTMAX) return;
  nodes++;
  if(left==0){ if(goal(cpi,coi,lab,eo) && !lastblk_half && (QTMAX==99||q==QTMAX)){ if(cnt[depth]<maxsol){fprintf(out,"%d %d",curcase,depth);for(int i=0;i<depth;i++)fprintf(out," %s",MN[path[i]]);fprintf(out,"\n");} cnt[depth]++; } return; }
  if(depth>0 && goal(cpi,coi,lab,eo)) return; /* passed through HTR */
  int h=CT[cpi*2187+coi]; int e=ET[ecoord(lab,eo)]; if(e>h)h=e; if(h>left) return;
  for(int m=0;m<18;m++){ int f=m/3; if(pf>=0&&(f==pf||(f==(pf+3)%6&&f<pf)))continue;
    if(DRONLY && (f%3)!=0 && !ishalf(m)) continue;
    if(depth==0 && ishalf(m)) continue;
    /* first axis block: if second move same axis as first, must be quarter too? (U D2 allowed? leading block contains a half turn D2 -> equivalent to D2 U which starts with half) */
    if(depth==1 && pf>=0 && f==(pf+3)%6 && ishalf(m)) continue;
    int nl[12],ne[12]; for(int i=0;i<12;i++){ int src=Mep[m][i]; nl[i]=lab[src]; ne[i]=eo[src]^Meo[m][i]; }
    int lbh = (pf>=0 && (f==pf || f==(pf+3)%6)) ? (lastblk_half||ishalf(m)) : ishalf(m);
    path[depth]=m; dfs(cpm[cpi][m],com[coi][m],nl,ne,depth+1,left-1,f,lbh,q+!ishalf(m)); }
}
int main(){
  for(int n=0;n<13;n++)for(int k=0;k<13;k++)Cn[n][k]=(k==0)?1:(n==0?0:0);
  for(int n=1;n<13;n++)for(int k=1;k<13;k++)Cn[n][k]=Cn[n-1][k-1]+Cn[n-1][k];
  for(int n=0;n<13;n++)Cn[n][0]=1;
  FILE*f=fopen("moves.txt","r");
  for(int m=0;m<18;m++){for(int i=0;i<8;i++)fscanf(f,"%d",&Mcp[m][i]);for(int i=0;i<8;i++)fscanf(f,"%d",&Mco[m][i]);for(int i=0;i<12;i++)fscanf(f,"%d",&Mep[m][i]);for(int i=0;i<12;i++)fscanf(f,"%d",&Meo[m][i]);}
  fclose(f);
  for(int r=0;r<40320;r++){int p[8];unrankp(r,p);for(int m=0;m<18;m++){int q[8];for(int i=0;i<8;i++)q[i]=p[Mcp[m][i]];cpm[r][m]=rankp(q);}}
  for(int v=0;v<2187;v++){int c[8];codecode(v,c);for(int m=0;m<18;m++){int q[8];for(int i=0;i<8;i++)q[i]=(c[Mcp[m][i]]+Mco[m][i])%3;com[v][m]=cocoord(q);}}
  f=fopen("g96.txt","r"); for(int k=0;k<96;k++){int p[8];for(int i=0;i<8;i++)fscanf(f,"%d",&p[i]);isG[rankp(p)]=1;} fclose(f);
  CT=malloc(40320L*2187);memset(CT,255,40320L*2187);
  uint32_t *Q=malloc(sizeof(uint32_t)*40320L*2187);long qh=0,qt=0;
  for(int r=0;r<40320;r++) if(isG[r]){CT[r*2187]=0;Q[qt++]=r*2187;}
  while(qh<qt){uint32_t id=Q[qh++];int cpi=id/2187,coi=id%2187;int d=CT[id];
    for(int m=0;m<18;m++){uint32_t n=cpm[cpi][m]*2187+com[coi][m];if(CT[n]==255){CT[n]=d+1;Q[qt++]=n;}}}
  free(Q); fprintf(stderr,"corner table %ld\n",qt);
  ET=malloc(ESZ); memset(ET,255,ESZ);
  /* BFS over edge coord: store states as packed labels(2 bits*12)+eo(12 bits) */
  uint64_t *EQ=malloc(sizeof(uint64_t)*ESZ); qh=0;qt=0;
  { int lab[12],eo[12]={0}; for(int i=0;i<12;i++) lab[i]=(i>=8)?2:((i&1)?1:0); uint64_t st=0; for(int i=0;i<12;i++) st|=(uint64_t)lab[i]<<(2*i); ET[ecoord(lab,eo)]=0; EQ[qt++]=st; }
  while(qh<qt){ uint64_t st=EQ[qh++]; int lab[12],eo[12]; for(int i=0;i<12;i++){lab[i]=(st>>(2*i))&3; eo[i]=(st>>(24+i))&1;}
    int d=ET[ecoord(lab,eo)];
    for(int m=0;m<18;m++){ int nl[12],ne[12]; for(int i=0;i<12;i++){int src=Mep[m][i]; nl[i]=lab[src]; ne[i]=eo[src]^Meo[m][i];}
      long id=ecoord(nl,ne); if(ET[id]==255){ ET[id]=d+1; uint64_t ns=0; for(int i=0;i<12;i++){ns|=(uint64_t)nl[i]<<(2*i); ns|=(uint64_t)ne[i]<<(24+i);} EQ[qt++]=ns; } } }
  free(EQ); fprintf(stderr,"edge table %ld\n",qt);
  f=fopen("cases.txt","r");int n;fscanf(f,"%d",&n);out=fopen("sols.txt","w");
  int from=0,to=n; char*e1=getenv("FROM"),*e2=getenv("TO");if(e1)from=atoi(e1);if(e2)to=atoi(e2);
  if(getenv("DRONLY")) DRONLY=1;
  if(getenv("QTMAX")) QTMAX=atoi(getenv("QTMAX"));
  int maxd=10; char*e3=getenv("MAXD"); if(e3) maxd=atoi(e3);
  for(int c=0;c<n;c++){int cp[8],ep[12];for(int i=0;i<8;i++)fscanf(f,"%d",&cp[i]);for(int i=0;i<12;i++)fscanf(f,"%d",&ep[i]);
    if(c<from||c>=to)continue;
    int lab[12],eo[12]={0}; for(int i=0;i<12;i++) lab[i]=lab_of_piece(ep[i]);
    int cpi=rankp(cp); curcase=c; memset(cnt,0,sizeof cnt); nodes=0;
    int extra=2; char*e4=getenv("EXTRA"); if(e4) extra=atoi(e4); int first=-1;
    for(int d=0;d<=maxd;d++){ if(first>=0 && d>first+extra) break; dfs(cpi,0,lab,eo,0,d,-1,0,0); if(first<0 && cnt[d]>0) first=d; }
    fprintf(stderr,"case %d:",c); for(int d=0;d<=maxd;d++) fprintf(stderr," %d",cnt[d]); fprintf(stderr," nodes %lld\n",nodes);
    fflush(out);
  }
  fclose(out);
}
