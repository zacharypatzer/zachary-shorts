// Path tracer: folded reading glasses + phone on a wood table. Lights go to separate layers so the light can be changed later without re-rendering.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <omp.h>
typedef float F; typedef struct{F x,y,z;}V;
static inline V v(F a,F b,F c){V r={a,b,c};return r;} static inline V add(V a,V b){return v(a.x+b.x,a.y+b.y,a.z+b.z);} static inline V sub(V a,V b){return v(a.x-b.x,a.y-b.y,a.z-b.z);} static inline V mul(V a,F s){return v(a.x*s,a.y*s,a.z*s);}
static inline F dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;} static inline F len(V a){return sqrtf(dot(a,a));} static inline V nrm(V a){return mul(a,1/len(a));} static inline V crs(V a,V b){return v(a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x);} static inline V had(V a,V b){return v(a.x*b.x,a.y*b.y,a.z*b.z);}
static inline F mx(F a,F b){return a>b?a:b;} static inline F mn(F a,F b){return a<b?a:b;} static inline F cl(F a,F l,F h){return a<l?l:a>h?h:a;}
typedef unsigned long long U; static inline F rnd(U*s){*s^=*s<<13;*s^=*s>>7;*s^=*s<<17;return (F)((*s>>40)*(1.0/16777216.0));}
enum{SUN,AMB,PHO,LMP,NL}; static F*wood;
// glasses placement
static F gc,gs,tc,ts; static const V GP={-.2f,2.42f,1.0f}; static F pc,ps; static const V PP={6.6f,.45f,-12.5f}; static const V PB={3.55f,.42f,7.3f};
static inline V toG(V p){p=sub(p,GP);V q=v(gc*p.x+gs*p.z,p.y,-gs*p.x+gc*p.z);return v(q.x,tc*q.y-ts*q.z,ts*q.y+tc*q.z);} static inline V frG(V q){V a=v(q.x,tc*q.y+ts*q.z,-ts*q.y+tc*q.z);return v(gc*a.x-gs*a.z,a.y,gs*a.x+gc*a.z);}
static inline V toP(V p){p=sub(p,PP);return v(pc*p.x+ps*p.z,p.y,-ps*p.x+pc*p.z);} static inline V frP(V q){return v(pc*q.x-ps*q.z,q.y,ps*q.x+pc*q.z);}
static inline F lens2(F x,F y){ // rounded lens outline, a little fuller at the bottom outside
  x=fabsf(x)-3.38f; F hw=2.55f+.10f*y*.3f,hh=2.02f,r=1.55f; F a=fabsf(x)-hw+r,b=fabsf(y)-hh+r; F ax=mx(a,0),by=mx(b,0); return mn(mx(a,b),0)+sqrtf(ax*ax+by*by)-r;}
static inline F cap(V p,V a,V b,F hy,F hz){V pa=sub(p,a),ba=sub(b,a);F h=cl(dot(pa,ba)/dot(ba,ba),0,1);V d=sub(pa,mul(ba,h));F ky=mx(fabsf(d.y)-hy,0),kz=mx(fabsf(d.z)-hz,0),kx=d.x;return sqrtf(kx*kx+ky*ky+kz*kz+1e-9f)-.10f;}
static F frame(V q){ F d2=lens2(q.x,q.y); F a=fabsf(d2-.16f)-.13f,b=fabsf(q.z)-.13f; F e=mn(mx(a,b),0)+sqrtf(mx(a,0)*mx(a,0)+mx(b,0)*mx(b,0))-.09f;
  F xb=fabsf(q.x); if(xb<1.6f){F yb=.62f+.42f*(1-(q.x/.95f)*(q.x/.95f)); F s=1/sqrtf(1+.6f*q.x*q.x*1.0f); F ay=fabsf(q.y-yb)*s-.13f,bz=fabsf(q.z)-.13f; F db=mn(mx(ay,bz),0)+sqrtf(mx(ay,0)*mx(ay,0)+mx(bz,0)*mx(bz,0))-.09f; db=mx(db,xb-1.05f); e=mn(e,db);}
  V s=v(xb,q.y,q.z); F ep=cap(s,v(5.95f,1.05f,-.02f),v(6.45f,1.05f,-.18f),.17f,.12f); e=mn(e,ep);
  F t1=cap(q,v(6.45f,1.05f,-.55f),v(-4.3f,1.02f,-1.0f),.17f,.05f),t1b=cap(q,v(-4.3f,1.02f,-1.0f),v(-6.9f,-.75f,-1.15f),.15f,.06f); F t2=cap(q,v(-6.45f,1.05f,-.75f),v(4.3f,1.0f,-1.75f),.17f,.05f),t2b=cap(q,v(4.3f,1.0f,-1.75f),v(6.9f,-.8f,-1.95f),.15f,.06f);
  F h1=cap(q,v(6.45f,1.05f,-.1f),v(6.45f,1.05f,-.55f),.15f,.05f),h2=cap(q,v(-6.45f,1.05f,-.1f),v(-6.45f,1.05f,-.75f),.15f,.05f); e=mn(e,mn(mn(t1,t1b),mn(mn(t2,t2b),mn(h1,h2)))); 
  V n1=v(xb-1.05f,q.y+.25f,q.z+.45f); n1=v(n1.x*.9f+n1.y*.35f,n1.y,n1.z); F np=(sqrtf(n1.x*n1.x/.018f+n1.y*n1.y/.42f+n1.z*n1.z/.07f)-1)*.13f; e=mn(e,np); return e*.86f;}
static F phone(V q){F a=fabsf(q.x)-PB.x+.75f,b=fabsf(q.z)-PB.z+.75f;F d2=mn(mx(a,b),0)+sqrtf(mx(a,0)*mx(a,0)+mx(b,0)*mx(b,0))-.75f;F c=fabsf(q.y)-PB.y+.14f;d2+=.14f;return mn(mx(d2,c),0)+sqrtf(mx(d2,0)*mx(d2,0)+mx(c,0)*mx(c,0))-.14f;}
static int box(V o,V d,V lo,V hi,F*t0,F*t1){F a=0,b=1e9;F oo[3]={o.x,o.y,o.z},dd[3]={d.x,d.y,d.z},l[3]={lo.x,lo.y,lo.z},h[3]={hi.x,hi.y,hi.z};for(int i=0;i<3;i++){F k=1/(fabsf(dd[i])<1e-9f?1e-9f:dd[i]);F u=(l[i]-oo[i])*k,w=(h[i]-oo[i])*k;if(u>w){F q=u;u=w;w=q;}a=mx(a,u);b=mn(b,w);}*t0=a;*t1=b;return a<b;}
typedef struct{F t;int m;V n;V p;}H; // 1 table 2 frame 3 phone 4 lens
static int march(V o,V d,int which,F tmax,F*tt){F a,b;if(which==2){if(!box(o,d,v(-7.4f,-2.6f,-2.5f),v(7.4f,2.6f,.6f),&a,&b))return 0;}else if(!box(o,d,v(-PB.x-.05f,-PB.y-.05f,-PB.z-.05f),v(PB.x+.05f,PB.y+.05f,PB.z+.05f),&a,&b))return 0;b=mn(b,tmax);F t=a;for(int i=0;i<140&&t<b;i++){V p=add(o,mul(d,t));F s=which==2?frame(p):phone(p);if(s<.0012f){*tt=t;return 1;}t+=mx(s,.0012f);}return 0;}
static V gradn(V p,int w){const F e=.002f;
#define S(q) (w==2?frame(q):phone(q))
 return nrm(v(S(v(p.x+e,p.y,p.z))-S(v(p.x-e,p.y,p.z)),S(v(p.x,p.y+e,p.z))-S(v(p.x,p.y-e,p.z)),S(v(p.x,p.y,p.z+e))-S(v(p.x,p.y,p.z-e))));}
static H hit(V o,V d,F tmax,int shadow,F*att){H h={tmax,0};F t;if(d.y<-1e-6f){t=-o.y/d.y;if(t>1e-3f&&t<h.t){h.t=t;h.m=1;if(shadow)return h;}}
 V go=toG(o),gd=toG(add(d,GP)); if(march(go,gd,2,h.t,&t)){h.t=t;h.m=2;if(shadow)return h;} V po=toP(o),pd=toP(add(d,PP)); if(march(po,pd,3,h.t,&t)){h.t=t;h.m=3;if(shadow)return h;}
 if(fabsf(gd.z)>1e-6f){t=-go.z/gd.z;if(t>2e-3f&&t<h.t){V q=add(go,mul(gd,t));if(lens2(q.x,q.y)<.03f){if(shadow){F c=fabsf(gd.z);F r=lens2(q.x,q.y);*att*=(.86f*(1-powf(1-c,5)))*(1+.30f*expf(-powf((r+1.5f)/.9f,2)));}else{h.t=t;h.m=4;}}}}
 if(h.m){h.p=add(o,mul(d,h.t));if(h.m==1)h.n=v(0,1,0);else if(h.m==2)h.n=frG(gradn(toG(h.p),2));else if(h.m==3)h.n=frP(gradn(toP(h.p),3));else h.n=frG(v((go.x+gd.x*h.t)*.012f,(go.y+gd.y*h.t)*.03f,1)),h.n=nrm(h.n);}return h;}
// lights: window (sun) back left, lamp right, phone screen
static const V WC={-46,34,-30},LC={34,40,16}; static V wu,wv,wn;
static V screen(F u,F w){ // incoming-call screen, 0..1
 V c=v(.05f+.03f*w,.09f+.05f*w,.20f+.10f*w); F x=(u-.5f)*PB.x*2,y=(w-.5f)*PB.z*2; F r=sqrtf(x*x+(y+3.0f)*(y+3.0f)); if(r<1.35f)c=v(.62f,.68f,.78f); if(fabsf(y+.55f)<.24f&&fabsf(x)<1.7f)c=v(.75f,.78f,.82f); if(fabsf(y-.35f)<.13f&&fabsf(x)<1.1f)c=v(.32f,.36f,.44f);
 F g=sqrtf((x-1.55f)*(x-1.55f)+(y-4.9f)*(y-4.9f)),e=sqrtf((x+1.55f)*(x+1.55f)+(y-4.9f)*(y-4.9f)); if(g<.82f)c=v(.06f,1.0f,.22f); if(e<.82f)c=v(1.0f,.10f,.07f); return c;}
static int onscreen(V q,F*u,F*w){if(q.y<PB.y-.03f)return 0;*u=(q.x+PB.x-.2f)/(2*PB.x-.4f);*w=(q.z+PB.z-.2f)/(2*PB.z-.4f);F a=fabsf(q.x)-PB.x+.2f+.6f,b=fabsf(q.z)-PB.z+.2f+.6f;F d=mn(mx(a,b),0)+sqrtf(mx(a,0)*mx(a,0)+mx(b,0)*mx(b,0))-.6f;return d<0;}
static int window(V o,V d,F*e){F k=dot(d,wn);if(k>-1e-4f)return 0;F t=dot(sub(WC,o),wn)/k;if(t<0)return 0;V q=sub(add(o,mul(d,t)),WC);F a=dot(q,wu),b=dot(q,wv);if(fabsf(a)>11||fabsf(b)>15)return 0;*e=(fabsf(a)<.7f||fabsf(b-3)<.6f)?.08f:1;return 1;}
static V env(V d){F y=mx(d.y,0);F b=expf(-powf((d.x+.75f)/.5f,2)-powf((d.z+.45f)/.6f,2));return add(mul(v(.62f,.72f,.90f),.10f+.22f*y),mul(v(.8f,.9f,1.0f),.9f*b));}
static V hemi(V n,U*s){F a=6.2831853f*rnd(s),z=2*rnd(s)-1,r=sqrtf(1-z*z);return nrm(add(n,v(r*cosf(a)*.999f,r*sinf(a)*.999f,z*.999f)));}
static void path(V o,V d,V L[NL],U*s){V T=v(1,1,1);int spec=1,dif=0;for(int b=0;b<7;b++){F att=1;H h=hit(o,d,400,0,&att);F e;
  if(spec&&window(o,d,&e)){F t=dot(sub(WC,o),wn)/dot(d,wn);if(!h.m||t<h.t){L[SUN]=add(L[SUN],mul(had(T,v(1.0f,.80f,.55f)),mn(16*e,16)));return;}}
  if(spec){V q=sub(LC,o);F k=dot(q,d);V c=sub(q,mul(d,k));if(k>0&&dot(c,c)<36&&(!h.m||k<h.t)){L[LMP]=add(L[LMP],mul(had(T,v(1,.70f,.40f)),14));return;}}
  if(!h.m){L[AMB]=add(L[AMB],had(T,env(d)));return;}
  V n=dot(h.n,d)>0?mul(h.n,-1):h.n; F c=mn(1,-dot(n,d)); F fr=.04f+.96f*powf(1-c,5);
  if(h.m==4){if(rnd(s)<fr*1.6f){d=sub(d,mul(n,2*dot(n,d)));o=add(h.p,mul(n,.004f));spec=!dif;}else{T=mul(T,.965f);o=add(h.p,mul(d,.004f));}continue;}
  V al;F ro;
  if(h.m==1){F X=(h.p.x*.985f+h.p.z*.17f)/58*2048+1000,Y=(h.p.z*.985f-h.p.x*.17f)/58*2048+1290;int i=(int)floorf(X),j=(int)floorf(Y);F fx=X-i,fy=Y-j;F c4[4]={0,0,0,0};for(int q=0;q<4;q++){int a=abs(i+(q&1))%4094,bb=abs(j+(q>>1))%4094;if(a>2047)a=4094-a;if(bb>2047)bb=4094-bb;if(a>2047)a=2047;if(bb>2047)bb=2047;F w=((q&1)?fx:1-fx)*((q>>1)?fy:1-fy);F*W=wood+4*(bb*2048+a);for(int k=0;k<4;k++)c4[k]+=w*W[k];}al=v(c4[0],c4[1],c4[2]);ro=c4[3];}
  else if(h.m==2){V q=toG(h.p);F m=sinf(q.x*2.1f+3*sinf(q.y*1.7f+q.z))*sinf(q.y*3.1f+2*sinf(q.x*1.3f));m=cl(.5f+.9f*m,0,1);al=add(mul(v(.016f,.008f,.005f),1-m),mul(v(.145f,.050f,.014f),m));ro=.05f;}
  else{V q=toP(h.p);F u,w;if(onscreen(q,&u,&w)){V sc=screen(u,w);if(spec)L[PHO]=add(L[PHO],mul(had(T,sc),1.15f));al=v(.006f,.006f,.007f);ro=.03f;}else{al=v(.03f,.03f,.033f);ro=.18f;}}
  if(h.m==2)fr=mn(1,fr*2.2f);if(rnd(s)<fr){V r=sub(d,mul(n,2*dot(n,d)));V j=hemi(n,s);d=nrm(add(r,mul(sub(j,n),ro*ro*1.6f)));if(dot(d,n)<=0)return;o=add(h.p,mul(n,.004f));spec=!dif;continue;}
  T=had(T,al);V p=add(h.p,mul(n,.004f));
  {V q=add(WC,add(mul(wu,(rnd(s)*2-1)*11),mul(wv,(rnd(s)*2-1)*15)));V l=sub(q,p);F r=len(l);l=mul(l,1/r);F cn=dot(n,l),cl_=-dot(l,wn);if(cn>0&&cl_>0){F at=1;if(!hit(p,l,r,1,&at).m)L[SUN]=add(L[SUN],mul(had(T,v(1.0f,.80f,.55f)),16*at*cn*cl_*660/(r*r*3.14159f)));}}
  {F a=6.2831853f*rnd(s),z=2*rnd(s)-1,rr=sqrtf(1-z*z);V q=add(LC,mul(v(rr*cosf(a),rr*sinf(a),z),6));V l=sub(q,p);F r=len(l);l=mul(l,1/r);F cn=dot(n,l);if(cn>0){F at=1;if(!hit(p,l,r-.1f,1,&at).m)L[LMP]=add(L[LMP],mul(had(T,v(1,.70f,.40f)),14*at*cn*113/(r*r*3.14159f)));}}
  {F u=rnd(s),w=rnd(s);V q=add(PP,frP(v((u*2-1)*(PB.x-.2f),PB.y,(w*2-1)*(PB.z-.2f))));V l=sub(q,p);F r=len(l);if(r>.2f){l=mul(l,1/r);F cn=dot(n,l),c2=-l.y;if(cn>0&&c2>0){F at=1;if(!hit(p,l,r-.03f,1,&at).m)L[PHO]=add(L[PHO],mul(had(T,screen(u,w)),2.2f*at*cn*c2*mn(100/(r*r*3.14159f),4)));}}}
  d=hemi(n,s);o=p;spec=0;dif=1;if(b>1){F q=mx(T.x,mx(T.y,T.z))*3;if(q<1){if(rnd(s)>q)return;T=mul(T,1/q);}}}}
int main(int c,char**a){int W=atoi(a[1]),Hh=atoi(a[2]),N=atoi(a[3]);F yaw=-.36f,tilt=.20f,pw=.33f;gc=cosf(yaw);gs=sinf(yaw);tc=cosf(tilt);ts=sinf(tilt);pc=cosf(pw);ps=sinf(pw);wood=malloc(2048*2048*16);FILE*f=fopen("wood.bin","rb");if(fread(wood,16,2048*2048,f)<1)return 1;fclose(f);
 wn=nrm(sub(v(0,0,-2),WC));wu=nrm(crs(v(0,1,0),wn));wv=crs(wn,wu); V cam=v(0,21,28),at=v(.5f,0,-6.6f),fw=nrm(sub(at,cam)),rt=nrm(crs(fw,v(0,1,0))),up=crs(rt,fw);F fl=1/.298f; F fd=len(sub(v(0,2,1),cam));F*out=calloc((size_t)W*Hh*3*NL,4);
 #pragma omp parallel for schedule(dynamic,4)
 for(int y=0;y<Hh;y++){U s=88172645463325252ULL^((U)(y+1)*6364136223846793005ULL);for(int i=0;i<9;i++)rnd(&s);for(int x=0;x<W;x++){V A[NL];memset(A,0,sizeof A);for(int k=0;k<N;k++){V L[NL];memset(L,0,sizeof L);F px=(2*(x+rnd(&s))-W)/W,py=(Hh-2*(y+rnd(&s)))/W;V d=nrm(add(mul(fw,fl),add(mul(rt,px),mul(up,py))));V fp=add(cam,mul(d,fd/dot(d,fw)));F q=6.2831853f*rnd(&s),r=.42f*sqrtf(rnd(&s));V o=add(cam,add(mul(rt,r*cosf(q)),mul(up,r*sinf(q))));path(o,nrm(sub(fp,o)),L,&s);for(int l=0;l<NL;l++)A[l]=add(A[l],v(mn(L[l].x,12),mn(L[l].y,12),mn(L[l].z,12)));}for(int l=0;l<NL;l++){F*O=out+3*((size_t)l*W*Hh+y*W+x);O[0]=A[l].x/N;O[1]=A[l].y/N;O[2]=A[l].z/N;}}}
 f=fopen(a[4],"wb");fwrite(out,4,(size_t)W*Hh*3*NL,f);fclose(f);return 0;}
