#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
int Mcp[18][8],Mco[18][8],Mep[18][12],Meo[18][12];
int edest[18][12],cdest[18][8];
const char*MN[18]={"U","U'","U2","R","R'","R2","F","F'","F2","D","D'","D2","L","L'","L2","B","B'","B2"};
static int fact[9]={1,1,2,6,24,120,720,5040,40320};
int rankp(int*p){int r=0;for(int i=0;i<8;i++){int c=0;for(int j=i+1;j<8;j++)if(p[j]<p[i])c++;r+=c*fact[7-i];}return r;}
void unrankp(int r,int*p){int used[8]={0};for(int i=0;i<8;i++){int c=r/fact[7-i];r%=fact[7-i];for(int j=0;j<8;j++)if(!used[j]){if(c==0){p[i]=j;used[j]=1;break;}c--;}}}
int cocoord(int*co){int v=0;for(int i=0;i<7;i++)v=v*3+co[i];return v;}
void codecode(int v,int*co){int s=0;for(int i=6;i>=0;i--){co[i]=v%3;v/=3;s+=co[i];}co[7]=(3-s%3)%3;}
static uint16_t cpm[40320][18]; static uint16_t com[2187][18];
static uint8_t *CT; /* 40320*2187 */
static uint8_t AT[20736*16],BT[20736*16];
static uint8_t *ET; /* 4096*4096 */
int gcp[2][8],gco[2][8],gep[2][12];
int idxA(int*pos,int*ori,int base){int v=0,o=0;for(int k=0;k<4;k++){v=v*12+pos[base+k];o=o*2+ori[base+k];}return v*16+o;}
int idxE(int*pos,int*ori){int m=0,o=0;for(int k=8;k<12;k++){m|=1<<pos[k];if(ori[k])o|=1<<pos[k];}return m*4096+o;}
void bfs_tab(uint8_t*T,int size,int which){ /* which:0 A(labels0-3),1 B(4-7),2 E */
  memset(T,255,size);
  int *q=malloc(sizeof(int)*size*1); /* store indices; decode needs pos/ori: store full small state instead */
  /* we store states as packed: positions of 4 labels (4 bits each) + ori 4 bits */
  int qh=0,qt=0;
  for(int g=0;g<2;g++){int pos[12],ori[12]={0};for(int i=0;i<12;i++)pos[gep[g][i]]=i;
    int base=which==1?4:(which==0?0:8);int st=0;for(int k=0;k<4;k++)st|=pos[base+k]<<(4*k);
    int id=(which==2)?idxE(pos,ori):idxA(pos,ori,base);
    if(T[id]==255){T[id]=0;q[qt++]=st;}}
  while(qh<qt){int st=q[qh++];int pos[12],ori[12];int base=which==1?4:(which==0?0:8);
    for(int k=0;k<4;k++){pos[base+k]=(st>>(4*k))&15;ori[base+k]=(st>>(16+k))&1;}
    int id=(which==2)?idxE(pos,ori):idxA(pos,ori,base);int d=T[id];
    for(int m=0;m<18;m++){int np[12],no[12];for(int k=0;k<4;k++){int p=pos[base+k];int i=edest[m][p];np[base+k]=i;no[base+k]=ori[base+k]^Meo[m][i];}
      int nid=(which==2)?idxE(np,no):idxA(np,no,base);
      if(T[nid]==255){T[nid]=d+1;int ns=0;for(int k=0;k<4;k++){ns|=np[base+k]<<(4*k);ns|=no[base+k]<<(16+k);}q[qt++]=ns;}}}
  free(q);
}
/* search state */
int S_cpi,S_coi,S_pos[12],S_ori[12];
int path[32];int nsol;long long nodes;FILE*out;int curcase,curpre;int maxsol=3000;
int corner_is(int cpi,int coi,int g){int p[8];unrankp(cpi,p);int co[8];codecode(coi,co);for(int i=0;i<8;i++)if(p[i]!=gcp[g][i]||co[i])return 0;return 1;}
int goal(int cpi,int coi,int*pos,int*ori){
  for(int g=0;g<2;g++){if(!corner_is(cpi,coi,g))continue;int ok=1;for(int l=0;l<8;l++){if(ori[l]||gep[g][pos[l]]!=l){ok=0;break;}}
    if(!ok)continue;for(int l=8;l<12;l++)if(pos[l]<8||ori[l])ok=0; if(ok)return 1;}return 0;}
int hval(int cpi,int coi,int*pos,int*ori){int h=CT[cpi*2187+coi];int a=AT[idxA(pos,ori,0)];if(a>h)h=a;int b=BT[idxA(pos,ori,4)];if(b>h)h=b;int e=ET[idxE(pos,ori)];if(e>h)h=e;return h;}
void dfs(int cpi,int coi,int*pos,int*ori,int depth,int left,int pf){
  nodes++;
  if(left==0){if(goal(cpi,coi,pos,ori)){if(nsol<maxsol){fprintf(out,"%d %d %d",curcase,curpre,depth);for(int i=0;i<depth;i++)fprintf(out," %s",MN[path[i]]);fprintf(out,"\n");}nsol++;}return;}
  if(hval(cpi,coi,pos,ori)>left)return;
  for(int m=0;m<18;m++){int f=m/3;if(pf>=0&&(f==pf||(f==(pf+3)%6&&f<pf)))continue;
    int np[12],no[12];for(int l=0;l<12;l++){int i=edest[m][pos[l]];np[l]=i;no[l]=ori[l]^Meo[m][i];}
    path[depth]=m;dfs(cpm[cpi][m],com[coi][m],np,no,depth+1,left-1,f);}
}
int main(){
  FILE*f=fopen("moves.txt","r");
  for(int m=0;m<18;m++){for(int i=0;i<8;i++)fscanf(f,"%d",&Mcp[m][i]);for(int i=0;i<8;i++)fscanf(f,"%d",&Mco[m][i]);for(int i=0;i<12;i++)fscanf(f,"%d",&Mep[m][i]);for(int i=0;i<12;i++)fscanf(f,"%d",&Meo[m][i]);
    for(int i=0;i<12;i++)edest[m][Mep[m][i]]=i;for(int i=0;i<8;i++)cdest[m][Mcp[m][i]]=i;}
  fclose(f);
  /* goals: identity and U2D2 = U2*D2 */
  for(int i=0;i<8;i++){gcp[0][i]=i;} for(int i=0;i<12;i++)gep[0][i]=i;
  { int u=2,d=11; int cp[8],ep[12]; for(int i=0;i<8;i++)cp[i]=Mcp[u][Mcp[d][i]]; for(int i=0;i<12;i++)ep[i]=Mep[u][Mep[d][i]];
    memcpy(gcp[1],gcp[0],sizeof cp); memcpy(gep[1],gep[0],sizeof ep);}
  for(int r=0;r<40320;r++){int p[8];unrankp(r,p);for(int m=0;m<18;m++){int q[8];for(int i=0;i<8;i++)q[i]=p[Mcp[m][i]];cpm[r][m]=rankp(q);}}
  for(int v=0;v<2187;v++){int c[8];codecode(v,c);for(int m=0;m<18;m++){int q[8];for(int i=0;i<8;i++)q[i]=(c[Mcp[m][i]]+Mco[m][i])%3;com[v][m]=cocoord(q);}}
  CT=malloc(40320L*2187);memset(CT,255,40320L*2187);
  uint32_t *Q=malloc(sizeof(uint32_t)*40320L*2187);long qh=0,qt=0;
  for(int g=0;g<2;g++){int id=rankp(gcp[g])*2187;if(CT[id]==255){CT[id]=0;Q[qt++]=id;}}
  while(qh<qt){uint32_t id=Q[qh++];int cpi=id/2187,coi=id%2187;int d=CT[id];
    for(int m=0;m<18;m++){uint32_t n=cpm[cpi][m]*2187+com[coi][m];if(CT[n]==255){CT[n]=d+1;Q[qt++]=n;}}}
  free(Q);
  int mx=0;for(long i=0;i<40320L*2187;i++)if(CT[i]!=255&&CT[i]>mx)mx=CT[i];
  fprintf(stderr,"corner table done, reached %ld max %d\n",qt,mx);
  bfs_tab(AT,20736*16,0);bfs_tab(BT,20736*16,1);ET=malloc(4096*4096);bfs_tab(ET,4096*4096,2);
  fprintf(stderr,"edge tables done\n");
  f=fopen("cases.txt","r");int n;fscanf(f,"%d",&n);out=fopen("sols.txt","w");
  int from=0,to=n; char*e1=getenv("FROM"),*e2=getenv("TO");if(e1)from=atoi(e1);if(e2)to=atoi(e2);
  for(int c=0;c<n;c++){int cp[8],ep[12];for(int i=0;i<8;i++)fscanf(f,"%d",&cp[i]);for(int i=0;i<12;i++)fscanf(f,"%d",&ep[i]);
    if(c<from||c>=to)continue;
    /* pre variants: X, X*U2, X*D2, X*U2*D2 */
    int pres[4][2]={{-1,-1},{2,-1},{11,-1},{2,11}};
    int st_cpi[4],st_coi[4],st_pos[4][12],st_ori[4][12];
    for(int v=0;v<4;v++){int a[8],b[12];memcpy(a,cp,sizeof a);memcpy(b,ep,sizeof b);
      for(int k=0;k<2;k++){int m=pres[v][k];if(m<0)continue;int a2[8],b2[12];for(int i=0;i<8;i++)a2[i]=a[Mcp[m][i]];for(int i=0;i<12;i++)b2[i]=b[Mep[m][i]];memcpy(a,a2,sizeof a);memcpy(b,b2,sizeof b);}
      st_cpi[v]=rankp(a);st_coi[v]=0;for(int i=0;i<12;i++){st_pos[v][b[i]]=i;st_ori[v][b[i]]=0;}}
    curcase=c;int opt=-1;
    for(int d=0;d<=20&&opt<0;d++){for(int v=0;v<4;v++){nsol=0;curpre=v;dfs(st_cpi[v],st_coi[v],st_pos[v],st_ori[v],0,d,-1);if(nsol)opt=d;}}
    for(int v=0;v<4;v++){nsol=0;curpre=v;dfs(st_cpi[v],st_coi[v],st_pos[v],st_ori[v],0,opt+1,-1);}
    fprintf(stderr,"case %d opt %d nodes %lld\n",c,opt,nodes);fflush(out);
  }
  fclose(out);return 0;}
