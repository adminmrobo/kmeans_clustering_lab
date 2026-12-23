/* K-평균 연구실 엔진 — 물고기 데이터·K-평균·관성·실루엣·k-means++ (외부 라이브러리 없음) */
(function(){
'use strict';
var K = window.KM = {};
K.SPKO=['도미','파르키','농어','강꼬치고기','로치','빙어','흰송어'];
K.CLC=['#2563eb','#ea580c','#15803d','#a21caf','#b45309','#0e7490','#be123c','#4b5563'];
var RAW='0,242,30,11.52,4.02;0,290,31.2,12.48,4.3056;0,340,31.1,12.3778,4.6961;0,363,33.5,12.73,4.4555;0,430,34,12.444,5.134;0,450,34.7,13.6024,4.9274;0,500,34.5,14.1795,5.2785;0,390,35,12.67,4.69;0,450,35.1,14.0049,4.8438;0,500,36.2,14.2266,4.9594;0,475,36.2,14.2628,5.1042;0,500,36.2,14.3714,4.8146;0,500,36.4,13.7592,4.368;0,340,37.3,13.9129,5.0728;0,600,37.2,14.9544,5.1708;0,600,37.2,15.438,5.58;0,700,38.3,14.8604,5.2854;0,700,38.5,14.938,5.1975;0,610,38.6,15.633,5.1338;0,650,38.7,14.4738,5.7276;0,575,39.5,15.1285,5.5695;0,685,39.2,15.9936,5.3704;0,620,39.7,15.5227,5.2801;0,680,40.6,15.4686,6.1306;0,700,40.5,16.2405,5.589;0,725,40.9,16.36,6.0532;0,720,40.6,16.3618,6.09;0,714,41.5,16.517,5.8515;0,850,41.6,16.8896,6.1984;0,1000,42.6,18.957,6.603;0,920,44.1,18.0369,6.3063;0,955,44,18.084,6.292;0,925,45.3,18.7542,6.7497;0,975,45.9,18.6354,6.7473;0,950,46.5,17.6235,6.3705;4,40,16.2,4.1472,2.268;4,69,20.3,5.2983,2.8217;4,78,21.2,5.5756,2.9044;4,87,22.2,5.6166,3.1746;4,120,22.2,6.216,3.5742;4,110,23.1,6.1677,3.3957;4,120,23.7,6.1146,3.2943;4,150,24.7,5.8045,3.7544;4,145,24.3,6.6339,3.5478;4,160,25.3,7.0334,3.8203;4,140,25,6.55,3.325;4,160,25,6.4,3.8;4,169,27.2,7.5344,3.8352;4,161,26.7,6.9153,3.6312;4,200,26.8,7.3968,4.1272;4,180,27.9,7.0866,3.906;4,290,29.2,8.8768,4.4968;4,272,30.6,8.568,4.7736;4,390,35,9.485,5.355;6,270,28.7,8.3804,4.2476;6,270,29.3,8.1454,4.2485;6,306,30.8,8.778,4.6816;6,540,34,10.744,6.562;6,800,39.6,11.7612,6.5736;6,1000,43.5,12.354,6.525;1,55,16.5,6.8475,2.3265;1,60,17.4,6.5772,2.3142;1,90,19.8,7.4052,2.673;1,120,21.3,8.3922,2.9181;1,150,22.4,8.8928,3.2928;1,140,23.2,8.5376,3.2944;1,170,23.2,9.396,3.4104;1,145,24.1,9.7364,3.1571;1,200,25.8,10.3458,3.6636;1,273,28,11.088,4.144;1,300,29,11.368,4.234;2,5.9,8.8,2.112,1.408;2,32,14.7,3.528,1.9992;2,40,16,3.824,2.432;2,51.5,17.2,4.5924,2.6316;2,70,18.5,4.588,2.9415;2,100,19.2,5.2224,3.3216;2,78,19.4,5.1992,3.1234;2,80,20.2,5.6358,3.0502;2,85,20.8,5.1376,3.0368;2,85,21,5.082,2.772;2,110,22.5,5.6925,3.555;2,115,22.5,5.9175,3.3075;2,125,22.5,5.6925,3.6675;2,130,22.8,6.384,3.534;2,120,23.5,6.11,3.4075;2,120,23.5,5.64,3.525;2,130,23.5,6.11,3.525;2,135,23.5,5.875,3.525;2,110,23.5,5.5225,3.995;2,130,24,5.856,3.624;2,150,24,6.792,3.624;2,145,24.2,5.9532,3.63;2,150,24.5,5.2185,3.626;2,170,25,6.275,3.725;2,225,25.5,7.293,3.723;2,145,25.5,6.375,3.825;2,188,26.2,6.7334,4.1658;2,180,26.5,6.4395,3.6835;2,197,27,6.561,4.239;2,218,28,7.168,4.144;2,300,28.7,8.323,5.1373;2,260,28.9,7.1672,4.335;2,265,28.9,7.0516,4.335;2,250,28.9,7.2828,4.5662;2,250,29.4,7.8204,4.2042;2,300,30.1,7.5852,4.6354;2,320,31.6,7.6156,4.7716;2,514,34,10.03,6.018;2,556,36.5,10.2565,6.3875;2,840,37.3,11.4884,7.7957;2,685,39,10.881,6.864;2,700,38.3,10.6091,6.7408;2,700,39.4,10.835,6.2646;2,690,39.3,10.5717,6.3666;2,900,41.4,11.1366,7.4934;2,650,41.4,11.1366,6.003;2,820,41.3,12.4313,7.3514;2,850,42.3,11.9286,7.1064;2,900,42.5,11.73,7.225;2,1015,42.4,12.3808,7.4624;2,820,42.5,11.135,6.63;2,1100,44.6,12.8002,6.8684;2,1000,45.2,11.9328,7.2772;2,1100,45.5,12.5125,7.4165;2,1000,46,12.604,8.142;2,1000,46.6,12.4888,7.5958;3,200,34.8,5.568,3.3756;3,300,37.8,5.7078,4.158;3,300,38.8,5.9364,4.3844;3,300,39.8,6.2884,4.0198;3,430,40.5,7.29,4.5765;3,345,41,6.396,3.977;3,456,45.5,7.28,4.3225;3,510,45.5,6.825,4.459;3,540,45.8,7.786,5.1296;3,500,48,6.96,4.896;3,567,48.7,7.792,4.87;3,770,51.2,7.68,5.376;3,950,55.1,8.9262,6.1712;3,1250,59.7,10.6863,6.9849;3,1600,64,9.6,6.144;3,1550,64,9.6,6.144;3,1650,68,10.812,7.48;5,6.7,10.8,1.7388,1.0476;5,7.5,11.6,1.972,1.16;5,7,11.6,1.7284,1.1484;5,9.7,12,2.196,1.38;5,9.8,12.4,2.0832,1.2772;5,8.7,12.6,1.9782,1.2852;5,10,13.1,2.2139,1.2838;5,9.9,13.1,2.2139,1.1659;5,9.8,13.2,2.2044,1.1484;5,12.2,13.4,2.0904,1.3936;5,13.4,13.5,2.43,1.269;5,12.2,13.8,2.277,1.2558;5,19.7,15.2,2.8728,2.0672;5,19.9,16.2,2.9322,1.8792';
/* 한 마리: sp 종류번호, w 무게(g), L 길이(cm), H 높이(cm), Wd 두께(cm), hr 키 비율(%), wr 두께 비율(%) */
K.fish = RAW.split(';').map(function(r){ var f=r.split(','); var L=+f[2],H=+f[3],Wd=+f[4];
  return {sp:+f[0], w:+f[1], L:L, H:H, Wd:Wd, hr:H/L*100, wr:Wd/L*100}; });
K.cols = function(keys){ return K.fish.map(function(f){ return keys.map(function(k){return f[k];}); }); };
K.meanStd = function(X){ var p=X[0].length,n=X.length,m=[],s=[]; for(var j=0;j<p;j++){ var a=0; for(var i=0;i<n;i++) a+=X[i][j]; a/=n; var v=0; for(i=0;i<n;i++) v+=(X[i][j]-a)*(X[i][j]-a); m.push(a); s.push(Math.sqrt(v/n)); } return {m:m,s:s}; };
K.standardize = function(X,ms){ ms=ms||K.meanStd(X); return X.map(function(r){ return r.map(function(v,j){ return (v-ms.m[j])/ms.s[j]; }); }); };
K.d2 = function(a,b){ var s=0; for(var j=0;j<a.length;j++){ var t=a[j]-b[j]; s+=t*t; } return s; };
K.assign = function(X,C){ return X.map(function(x){ var best=0,bd=Infinity; for(var c=0;c<C.length;c++){ var d=K.d2(x,C[c]); if(d<bd){bd=d;best=c;} } return best; }); };
K.update = function(X,lab,C){ var p=X[0].length; return C.map(function(old,c){ var s=new Array(p).fill(0),n=0; for(var i=0;i<X.length;i++) if(lab[i]===c){ for(var j=0;j<p;j++) s[j]+=X[i][j]; n++; } return n? s.map(function(v){return v/n;}) : old.slice(); }); };
K.inertia = function(X,lab,C){ var s=0; for(var i=0;i<X.length;i++) s+=K.d2(X[i],C[lab[i]]); return s; };
/* 출발점: 'random' = 데이터 점 K개를 무작위로, 'pp' = k-means++ (거리의 제곱에 비례한 확률) */
K.init = function(X,k,how,seed){ var r=LAB.rng(seed||1), n=X.length, C=[];
  if (how==='pp'){ C.push(X[Math.floor(r()*n)].slice());
    while(C.length<k){ var D=X.map(function(x){ var m=Infinity; C.forEach(function(c){ m=Math.min(m,K.d2(x,c)); }); return m; });
      var tot=D.reduce(function(a,b){return a+b;},0), u=r()*tot, i=0; while(i<n-1 && u>D[i]){ u-=D[i]; i++; } C.push(X[i].slice()); }
    return C; }
  var used={}; while(C.length<k){ var i2=Math.floor(r()*n); if(!used[i2]){ used[i2]=1; C.push(X[i2].slice()); } } return C; };
/* 끝까지 돌리기: 기록(history)에 매 반복의 중심점·배정·관성을 남긴다 */
K.run = function(X,C0,maxIt){ var C=C0.map(function(c){return c.slice();}), hist=[], lab=null;
  for (var it=0; it<(maxIt||100); it++){ var nl=K.assign(X,C); var I=K.inertia(X,nl,C); hist.push({C:C,lab:nl,I:I});
    var same = lab && nl.every(function(v,i){return v===lab[i];}); lab=nl; if(same) break; C=K.update(X,lab,C); }
  var last=hist[hist.length-1]; return {C:last.C, lab:last.lab, I:last.I, hist:hist, it:hist.length-1}; };
K.best = function(X,k,how,tries,seed0){ var b=null; for(var t=0;t<(tries||10);t++){ var r=K.run(X,K.init(X,k,how,(seed0||1)+t*7919)); if(!b||r.I<b.I-1e-9) b=r; } return b; };
/* 실루엣: 같은 묶음 평균 거리 a, 가장 가까운 다른 묶음 평균 거리 b, s=(b-a)/max(a,b) */
K.silhouette = function(X,lab,k){ var n=X.length, tot=0, per=[];
  for (var i=0;i<n;i++){ var sum=new Array(k).fill(0), cnt=new Array(k).fill(0);
    for (var j=0;j<n;j++){ if(i===j) continue; sum[lab[j]]+=Math.sqrt(K.d2(X[i],X[j])); cnt[lab[j]]++; }
    var own=lab[i]; if(cnt[own]===0){ per.push(0); continue; }
    var a=sum[own]/cnt[own], b=Infinity; for(var c=0;c<k;c++) if(c!==own && cnt[c]>0) b=Math.min(b,sum[c]/cnt[c]);
    var s=(b-a)/Math.max(a,b); per.push(s); tot+=s; }
  return {mean:tot/n, per:per}; };
/* 묶음마다 어떤 물고기가 들어갔는지 */
K.mix = function(lab,k){ var t=[]; for(var c=0;c<k;c++){ var m={}; lab.forEach(function(l,i){ if(l===c){ var s=K.SPKO[K.fish[i].sp]; m[s]=(m[s]||0)+1; } }); t.push(m); } return t; };
K.mixText = function(m){ return Object.keys(m).sort(function(a,b){return m[b]-m[a];}).map(function(s){return s+' '+m[s];}).join(', ') || '없음'; };
/* 별 모양 중심점 */
K.star = function(P,x,y,color,r,hollow){ var c=P.ctx,X=P.X(x),Y=P.Y(y); r=r||11; c.save(); c.beginPath();
  for(var i=0;i<10;i++){ var a=-Math.PI/2+i*Math.PI/5, rr=i%2?r*0.45:r; c.lineTo(X+rr*Math.cos(a),Y+rr*Math.sin(a)); } c.closePath();
  if(hollow){ c.fillStyle='#fff'; c.fill(); c.strokeStyle=color; c.lineWidth=2; c.stroke(); } else { c.fillStyle=color; c.fill(); c.strokeStyle='#1d2230'; c.lineWidth=1.4; c.stroke(); } c.restore(); };
/* 묶음 모양: 색을 구별하기 어려워도 알아보도록 묶음마다 모양을 다르게 */
K.SHN=['●','■','▲','◆','▼','✚','⬟','✖'];
K.mark = function(c,X,Y,k,r){ r=r||4; c.beginPath(); var t=k%8;
  if(t===0){ c.arc(X,Y,r,0,7); }
  else if(t===1){ c.rect(X-r*0.9,Y-r*0.9,r*1.8,r*1.8); }
  else if(t===2){ c.moveTo(X,Y-r*1.15); c.lineTo(X+r*1.05,Y+r*0.8); c.lineTo(X-r*1.05,Y+r*0.8); c.closePath(); }
  else if(t===3){ c.moveTo(X,Y-r*1.2); c.lineTo(X+r*1.1,Y); c.lineTo(X,Y+r*1.2); c.lineTo(X-r*1.1,Y); c.closePath(); }
  else if(t===4){ c.moveTo(X,Y+r*1.15); c.lineTo(X+r*1.05,Y-r*0.8); c.lineTo(X-r*1.05,Y-r*0.8); c.closePath(); }
  else if(t===5){ var w=r*0.45; c.rect(X-w,Y-r*1.1,w*2,r*2.2); c.rect(X-r*1.1,Y-w,r*2.2,w*2); }
  else if(t===6){ for(var i=0;i<5;i++){ var a=-Math.PI/2+i*2*Math.PI/5; c.lineTo(X+r*1.1*Math.cos(a),Y+r*1.1*Math.sin(a)); } c.closePath(); }
  else { c.save(); c.translate(X,Y); c.rotate(Math.PI/4); var w2=r*0.45; c.rect(-w2,-r*1.1,w2*2,r*2.2); c.rect(-r*1.1,-w2,r*2.2,w2*2); c.restore(); }
  c.fill(); };
K.badge = function(k){ return '<span style="color:'+K.CLC[k%K.CLC.length]+';font-weight:700">'+K.SHN[k%8]+'</span>'; };
/* 산점도: pts=[[x,y]], lab=묶음 번호(없으면 회색 점) */
K.scatter = function(P,pts,lab,r){ var c=P.ctx; c.save(); P.clip(); c.globalAlpha=0.85; for(var i=0;i<pts.length;i++){ c.fillStyle = lab ? K.CLC[lab[i]%K.CLC.length] : '#9aa3b5'; K.mark(c,P.X(pts[i][0]),P.Y(pts[i][1]),lab?lab[i]:0,r||4); } c.restore(); };
K.fmt = function(v,d){ return (+v).toFixed(d==null?1:d); };
})();
/* ---- 3부: 계층 군집(Ward), DBSCAN, 가우스 혼합 ---- */
(function(){
var K=window.KM;
/* Ward 병합: 높이는 scipy linkage(method='ward')와 같은 규칙(로스-윌리엄스 갱신) */
K.ward = function(X){ var n=X.length, D=[], size=[], alive=[], id=[], merges=[];
  for(var i=0;i<n;i++){ D.push(new Float64Array(n)); size.push(1); alive.push(true); id.push(i); }
  for(i=0;i<n;i++) for(var j=i+1;j<n;j++){ var d=Math.sqrt(K.d2(X[i],X[j])); D[i][j]=d; D[j][i]=d; }
  for(var step=0; step<n-1; step++){ var bi=-1,bj=-1,bd=Infinity;
    for(i=0;i<n;i++) if(alive[i]) for(j=i+1;j<n;j++) if(alive[j] && D[i][j]<bd){ bd=D[i][j]; bi=i; bj=j; }
    var si=size[bi], sj=size[bj];
    for(var k=0;k<n;k++) if(alive[k] && k!==bi && k!==bj){ var sk=size[k], T=si+sj+sk;
      var v=Math.sqrt(((si+sk)*D[bi][k]*D[bi][k]+(sj+sk)*D[bj][k]*D[bj][k]-sk*bd*bd)/T); D[bi][k]=v; D[k][bi]=v; }
    merges.push({a:id[bi], b:id[bj], h:bd, size:si+sj}); alive[bj]=false; size[bi]=si+sj; id[bi]=n+step; }
  return merges; };
/* 높이 h에서 자르기 → 묶음 번호(0부터, 큰 묶음 먼저가 아니라 처음 나온 순서) */
K.cut = function(n,merges,k){ var par=[]; for(var i=0;i<2*n-1;i++) par.push(i);
  function f(x){ while(par[x]!==x){ par[x]=par[par[x]]; x=par[x]; } return x; }
  for(var s=0;s<n-k;s++){ var m=merges[s]; par[f(m.a)]=n+s; par[f(m.b)]=n+s; }
  var map={}, lab=[], c=0; for(i=0;i<n;i++){ var r=f(i); if(map[r]===undefined) map[r]=c++; lab.push(map[r]); } return lab; };
/* DBSCAN: -1 = 잡음 */
K.dbscan = function(X,eps,minS){ var n=X.length, lab=new Array(n).fill(-2), e2=eps*eps, c=0, core=new Array(n).fill(false);
  var nb=X.map(function(x){ var r=[]; for(var j=0;j<n;j++) if(K.d2(x,X[j])<=e2) r.push(j); return r; });
  for(var i=0;i<n;i++) core[i]=nb[i].length>=minS;
  for(i=0;i<n;i++){ if(lab[i]!==-2 || !core[i]) continue; var q=[i]; lab[i]=c;
    while(q.length){ var p=q.shift(); if(!core[p]) continue; nb[p].forEach(function(j){ if(lab[j]===-2||lab[j]===-1){ if(lab[j]===-2 && core[j]) q.push(j); else if(lab[j]===-2) {} lab[j]=c; if(core[j] && q.indexOf(j)<0 && j!==p) q.push(j); } }); }
    c++; }
  for(i=0;i<n;i++) if(lab[i]===-2) lab[i]=-1;
  return {lab:lab, core:core, k:c, noise:lab.filter(function(v){return v<0;}).length}; };
/* 가우스 혼합(2차원, 공분산 자유), K-평균 결과에서 출발 */
K.gmm = function(X,k,seed,iters){ var n=X.length, km=K.best(X,k,'pp',5,seed||1);
  var w=[],mu=[],S=[]; for(var c=0;c<k;c++){ var idx=[]; km.lab.forEach(function(l,i){ if(l===c) idx.push(i); });
    var m=km.C[c]; var a=0,b=0,d=0; idx.forEach(function(i){ var dx=X[i][0]-m[0],dy=X[i][1]-m[1]; a+=dx*dx; b+=dx*dy; d+=dy*dy; }); var nn=Math.max(idx.length,1);
    w.push(idx.length/n); mu.push(m.slice()); S.push([a/nn+1e-3,b/nn,d/nn+1e-3]); }
  var R, ll=0;
  function pdf(x,m,s){ var det=s[0]*s[2]-s[1]*s[1], dx=x[0]-m[0], dy=x[1]-m[1]; var q=(s[2]*dx*dx-2*s[1]*dx*dy+s[0]*dy*dy)/det; return Math.exp(-0.5*q)/(2*Math.PI*Math.sqrt(det)); }
  for(var it=0; it<(iters||100); it++){ ll=0;
    R=X.map(function(x){ var p=mu.map(function(m,c){ return w[c]*pdf(x,m,S[c]); }); var t=p.reduce(function(u,v){return u+v;},0)||1e-300; ll+=Math.log(t); return p.map(function(v){return v/t;}); });
    for(c=0;c<k;c++){ var Nk=0,mx=0,my=0; R.forEach(function(r,i){ Nk+=r[c]; mx+=r[c]*X[i][0]; my+=r[c]*X[i][1]; }); mx/=Nk; my/=Nk;
      var a2=0,b2=0,d2=0; R.forEach(function(r,i){ var dx=X[i][0]-mx, dy=X[i][1]-my; a2+=r[c]*dx*dx; b2+=r[c]*dx*dy; d2+=r[c]*dy*dy; });
      w[c]=Nk/n; mu[c]=[mx,my]; S[c]=[a2/Nk+1e-6,b2/Nk,d2/Nk+1e-6]; } }
  var lab=R.map(function(r){ var b=0; for(var c=1;c<k;c++) if(r[c]>r[b]) b=c; return b; });
  return {w:w,mu:mu,S:S,R:R,lab:lab,ll:ll}; };
/* 공분산 타원(2 표준편차) 그리기 */
K.ellipse = function(P,m,s,color,sd){ var a=s[0],b=s[1],d=s[2], tr=(a+d)/2, det=a*d-b*b, l1=tr+Math.sqrt(Math.max(tr*tr-det,0)), l2=tr-Math.sqrt(Math.max(tr*tr-det,0)), ang=Math.atan2(l1-a,b||1e-12);
  if(Math.abs(b)<1e-12) ang = a>=d?0:Math.PI/2; var c=P.ctx; c.save(); c.strokeStyle=color; c.lineWidth=2; c.setLineDash([6,4]); c.beginPath();
  for(var t=0;t<=64;t++){ var th=t/64*2*Math.PI, ex=(sd||2)*Math.sqrt(l1)*Math.cos(th), ey=(sd||2)*Math.sqrt(Math.max(l2,0))*Math.sin(th); var x=m[0]+ex*Math.cos(ang)-ey*Math.sin(ang), y=m[1]+ex*Math.sin(ang)+ey*Math.cos(ang); if(t) c.lineTo(P.X(x),P.Y(y)); else c.moveTo(P.X(x),P.Y(y)); }
  c.stroke(); c.restore(); };
K.blobs = function(spec,seed){ var r=LAB.rng(seed||7), X=[], Y=[]; spec.forEach(function(s,c){ for(var i=0;i<s.n;i++){ X.push([s.x+r.gauss()*s.sx, s.y+r.gauss()*(s.sy||s.sx)]); Y.push(c); } }); return {X:X,Y:Y}; };
K.agree = function(lab,Y){ /* 묶음마다 가장 많은 정답으로 맞춘 비율 */ var t={}; lab.forEach(function(l,i){ var k=l+'|'+Y[i]; t[k]=(t[k]||0)+1; }); var best={}; Object.keys(t).forEach(function(k){ var l=k.split('|')[0]; if(!best[l]||t[k]>best[l]) best[l]=t[k]; }); var s=0; for(var l in best) if(+l>=0) s+=best[l]; return s/lab.length; };
})();
