/* Sam Double Glazing Ltd — window & door configurator (8 steps) */
(function(){
'use strict';
var root=document.getElementById('wz');if(!root)return;
var $=function(s,c){return (c||root).querySelector(s)},$$=function(s,c){return Array.prototype.slice.call((c||root).querySelectorAll(s))};
var RULES=JSON.parse(root.getAttribute('data-rules')||'{}');
var COLOURS={},RAL={};$$('.sw[data-k=out]').forEach(function(b){COLOURS[b.dataset.v]=b.title;var m=b.title.match(/RAL \d{4}/);RAL[b.dataset.v]=m?m[0]:(b.dataset.wood?'No universal RAL code':'')});
var HANDLES={White:'#f2f2f2',Chrome:'#c9ccd1',Black:'#222',Gold:'#c9a24a'};
var PRODUCTS={
  windows:{name:'Window',full:'Casement window',svc:{uPVC:'uPVC Windows',Aluminium:'Aluminium Windows'},w:1200,h:1200,dir:'Outward'},
  french:{name:'French doors',full:'French doors',svc:{uPVC:'French Doors',Aluminium:'French Doors'},w:1500,h:2100,dir:'Outward'},
  bifold:{name:'Bi-fold doors',full:'Bi-fold doors',svc:{uPVC:'Bi-fold Doors',Aluminium:'Bi-fold Doors'},w:2400,h:2100,dir:'Outward',mat:'Aluminium'},
  sliding:{name:'Sliding doors',full:'Sliding patio doors',svc:{uPVC:'Patio Doors',Aluminium:'Aluminium Sliding Doors'},w:2400,h:2100,dir:'Outward'}
};
var st={product:'windows',material:'uPVC',style:'Casement',w:1200,h:1200,panels:2,open:[true,false],out:'#383e42',in:'#f7f7f5',glass:'Clear',bars:'No',handle:'Chrome',dir:'Outward',hand:'Right',bifoldMode:'321',masterSide:'Right',foldSide:'Left',view:'out',step:1};
var started=false;function track(n,p){if(window.sdgTrack)window.sdgTrack(n,p||{})}
function touched(){if(!started){started=true;track('configurator_start',{product:st.product})}}

/* ---------- drawing ---------- */
function shade(hex,f){var n=parseInt(hex.slice(1),16),r=n>>16,g=n>>8&255,b=n&255;var m=function(c){return Math.max(0,Math.min(255,Math.round(f<0?c*(1+f):c+(255-c)*f)))};return 'rgb('+m(r)+','+m(g)+','+m(b)+')'}
var uid=0;
function draw(s,opt){
  opt=opt||{};var id='w'+(uid++);
  var col=(opt.view||s.view)==='in'?s.in:s.out,wood=col.indexOf('wood:')===0,base=col.replace('wood:',''),edge=shade(base,base==='#f7f7f5'||base==='#efe6cf'?-.25:-.35),hi=shade(base,.15);
  var frame=wood?'url(#wd'+id+')':base,hc=HANDLES[s.handle]||'#c9ccd1';
  var MAX=opt.size||340,W=s.w,H=s.h,sc=Math.min(MAX/W,MAX/H),w=W*sc,h=H*sc,P=14,isDoor=s.product!=='windows';
  var F=Math.max(7,Math.min(16,70*sc)),S=Math.max(5,Math.min(12,55*sc));
  var o=[],X=P,Y=P;
  var defs='<defs><linearGradient id="gl'+id+'" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#e2f1fb"/><stop offset=".55" stop-color="#b9d9ee"/><stop offset="1" stop-color="#8dbcd9"/></linearGradient>'+
   '<linearGradient id="rf'+id+'" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".6"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>'+
   '<pattern id="fr'+id+'" width="6" height="6" patternUnits="userSpaceOnUse"><rect width="6" height="6" fill="#e8eef3"/><circle cx="2" cy="2" r="1.1" fill="#fff"/><circle cx="5" cy="4.5" r=".8" fill="#d0dbe4"/></pattern>'+
   '<pattern id="wd'+id+'" width="44" height="12" patternUnits="userSpaceOnUse"><rect width="44" height="12" fill="'+base+'"/><path d="M0 3Q11 1 22 3T44 3M0 8Q13 10 24 8T44 9" stroke="'+shade(base,-.3)+'" stroke-width="1.1" fill="none" opacity=".55"/></pattern></defs>';
  function R(x,y,ww,hh,f,ex){o.push('<rect x="'+x.toFixed(1)+'" y="'+y.toFixed(1)+'" width="'+Math.max(0,ww).toFixed(1)+'" height="'+Math.max(0,hh).toFixed(1)+'" fill="'+f+'" '+(ex||'')+'/>')}
  function glass(x,y,ww,hh){
    R(x,y,ww,hh,s.glass==='Obscure'?'url(#fr'+id+')':'url(#gl'+id+')','stroke="'+edge+'" stroke-width="1"');
    if(s.glass!=='Obscure')o.push('<polygon points="'+(x+ww*.12)+','+y+' '+(x+ww*.4)+','+y+' '+(x+ww*.04)+','+(y+hh*.5)+' '+x+','+(y+hh*.36)+'" fill="url(#rf'+id+')" opacity=".85"/>');
    if(s.bars==='Yes'){var b=Math.max(2,S*.35),cols=Math.max(2,Math.round(ww/(hh>ww*1.6?ww/2:70))),rows=Math.max(2,Math.round(hh/(ww/cols)));cols=Math.min(cols,4);rows=Math.min(rows,6);
      for(var i=1;i<cols;i++)R(x+ww*i/cols-b/2,y,b,hh,frame);for(var j=1;j<rows;j++)R(x,y+hh*j/rows-b/2,ww,b,frame)}
  }
  function handle(x,y,vert){var L=Math.max(14,Math.min(30,180*sc));if(vert){R(x-2.5,y-L/2,5,L,hc,'rx="2.5" stroke="rgba(0,0,0,.25)"')}else{o.push('<rect x="'+(x-3)+'" y="'+(y-7)+'" width="6" height="14" rx="3" fill="'+hc+'" stroke="rgba(0,0,0,.25)"/>');o.push('<rect x="'+(x-2)+'" y="'+y+'" width="4" height="'+L*.7+'" rx="2" fill="'+hc+'" stroke="rgba(0,0,0,.25)"/>')}}
  function vmark(x,y,ww,hh,hinge){ /* dashed opening lines point to the hinge side */
    var dash=s.dir==='Inward'?'2 0':'6 5',a=hinge==='left'?x:x+ww,b=hinge==='left'?x+ww:x;
    if(!(s.product==='windows'&&s.style==='Push Opening'))o.push('<path d="M'+b+' '+y+' L'+a+' '+(y+hh/2)+' L'+b+' '+(y+hh)+'" stroke="'+(s.glass==='Obscure'?'#7a8794':'#5b7489')+'" stroke-width="1.2" fill="none" stroke-dasharray="'+dash+'" opacity=".75"/>');
    if(s.product==='windows'&&s.style==='Tilt & Turn')o.push('<path d="M'+x+' '+y+' L'+(x+ww/2)+' '+(y+hh)+' L'+(x+ww)+' '+y+'" stroke="#5b7489" stroke-width="1.2" fill="none" stroke-dasharray="6 5" opacity=".6"/>');
    if(s.product==='windows'&&s.style==='Push Opening')o.push('<path d="M'+x+' '+(y+hh)+' L'+(x+ww/2)+' '+y+' L'+(x+ww)+' '+(y+hh)+'" stroke="#5b7489" stroke-width="1.4" fill="none" stroke-dasharray="6 5" opacity=".75"/>');
  }
  /* outer frame */
  R(X,Y,w,h,frame,'stroke="'+edge+'" stroke-width="1.5" rx="2"');
  if(isDoor)R(X-3,Y+h-Math.max(4,F*.5),w+6,Math.max(4,F*.5),'#9aa3ad','rx="1"');
  else R(X-6,Y+h-2,w+12,Math.max(6,F*.8),hi,'stroke="'+edge+'" stroke-width="1" rx="2"');
  var n=s.panels,ix=X+F,iy=Y+F,iw=w-2*F,ih=h-2*F-(isDoor?F*.2:0),pw=[],i,tot=0;
  /* panel widths (French doors: side panels narrower) */
  if(s.product==='french'&&n===4){var side=Math.max(.15,Math.min(.3,(s.w-1300)/2/s.w));pw=[side,(1-2*side)/2,(1-2*side)/2,side]}
  else for(i=0;i<n;i++)pw.push(1/n);
  var mir=(opt.view||s.view)==='in';
  var order=[];for(i=0;i<n;i++)order.push(mir?n-1-i:i);
  var cx=ix;
  if(s.product==='windows'&&s.style==='Sash Window'){
    /* Traditional vertical sliding sash: two glazed sashes meeting horizontally. */
    var sashGap=Math.max(3,F*.35),half=(ih-sashGap)/2;
    R(ix,iy,iw,half,frame,'stroke="'+edge+'" stroke-width="1.4" rx="1"');
    glass(ix+S,iy+S,iw-2*S,half-2*S);
    R(ix,iy+half+sashGap,iw,half,frame,'stroke="'+edge+'" stroke-width="1.4" rx="1"');
    glass(ix+S,iy+half+sashGap+S,iw-2*S,half-2*S);
    R(ix,iy+half-S*.15,iw,sashGap+S*.3,edge,'stroke="'+hi+'" stroke-width=".8"');
    /* Small lift catches on the lower sash and vertical sliding direction marks. */
    handle(ix+iw*.5,iy+half+sashGap*.5,false);
    var ax=ix+iw-S*.7,ay=iy+ih*.5;
    o.push('<path d="M'+ax+' '+(ay-13)+' l-5 6 m5 -6 l5 6 M'+ax+' '+(ay+13)+' l-5 -6 m5 6 l5 -6" stroke="#5b7489" stroke-width="1.5" fill="none" stroke-linecap="round"/>');
  }else if(s.product==='windows'&&s.style==='Bay Window'){
    /* Three-part bay: fixed centre, two outward-angled side casements. */
    var side=iw*.22,mid=iw-side*2,depth=Math.min(ih*.12,iw*.055),top=iy,bottom=iy+ih;
    var leftPts=(ix)+','+(top+depth)+' '+(ix+side)+','+top+' '+(ix+side)+','+bottom+' '+ix+','+(bottom-depth);
    var midX=ix+side,midPts=midX+','+top+' '+(midX+mid)+','+top+' '+(midX+mid)+','+bottom+' '+midX+','+bottom;
    var rightX=midX+mid,rightPts=rightX+','+top+' '+(rightX+side)+','+(top+depth)+' '+(rightX+side)+','+(bottom-depth)+' '+rightX+','+bottom;
    o.push('<polygon points="'+leftPts+'" fill="'+frame+'" stroke="'+edge+'" stroke-width="1.4"/>');
    o.push('<polygon points="'+midPts+'" fill="'+frame+'" stroke="'+edge+'" stroke-width="1.4"/>');
    o.push('<polygon points="'+rightPts+'" fill="'+frame+'" stroke="'+edge+'" stroke-width="1.4"/>');
    o.push('<polygon points="'+(ix+S)+','+(top+depth+S)+' '+(ix+side-S)+','+(top+S)+' '+(ix+side-S)+','+(bottom-S)+' '+(ix+S)+','+(bottom-depth-S)+'" fill="'+(s.glass==='Obscure'?'url(#fr'+id+')':'url(#gl'+id+')')+'" stroke="'+edge+'"/>');
    o.push('<rect x="'+(midX+S)+'" y="'+(top+S)+'" width="'+(mid-2*S)+'" height="'+(ih-2*S)+'" fill="'+(s.glass==='Obscure'?'url(#fr'+id+')':'url(#gl'+id+')')+'" stroke="'+edge+'"/>');
    o.push('<polygon points="'+(rightX+S)+','+(top+S)+' '+(rightX+side-S)+','+(top+depth+S)+' '+(rightX+side-S)+','+(bottom-depth-S)+' '+(rightX+S)+','+(bottom-S)+'" fill="'+(s.glass==='Obscure'?'url(#fr'+id+')':'url(#gl'+id+')')+'" stroke="'+edge+'"/>');
    /* Opening indicators point from each outer sash towards its centre hinge. */
    o.push('<path d="M'+(ix+S)+' '+(top+depth+S)+' L'+(ix+side-S)+' '+(top+ih*.5)+' L'+(ix+S)+' '+(bottom-depth-S)+'" stroke="#5b7489" stroke-width="1.5" fill="none"/>');
    o.push('<path d="M'+(rightX+side-S)+' '+(top+depth+S)+' L'+(rightX+S)+' '+(top+ih*.5)+' L'+(rightX+side-S)+' '+(bottom-depth-S)+'" stroke="#5b7489" stroke-width="1.5" fill="none"/>');
    handle(ix+S*1.15,top+ih*.5,true);handle(rightX+side-S*1.15,top+ih*.5,true);
  }else order.forEach(function(k,pos){
    var wd=iw*pw[k],x=cx,isOpen=s.open[k],last=pos===n-1;cx+=wd;
    var gap=pos<n-1?Math.max(2,F*.35):0;
    if(pos<n-1)R(x+wd-gap/2,iy,gap,ih,frame,'stroke="'+edge+'" stroke-width=".6"');
    var px=x+(pos?gap/2:0),pww=wd-(pos?gap/2:0)-(pos<n-1?gap/2:0);
    if(s.product==='sliding'){
      var ov=isOpen?2:0;R(px-ov,iy,pww+ov*2,ih,frame,'stroke="'+edge+'" stroke-width="1.2" rx="1"');glass(px-ov+S,iy+S,pww+ov*2-2*S,ih-2*S);
      if(isOpen){
        /* Sliding-door handles sit on the meeting stile, not at the outer frame corner. */
        var meetingX=pos<n/2?px+pww-S*.72:px+S*.72;
        R(meetingX-2.5,iy+ih*.42,5,Math.max(24,ih*.16),hc,'rx="2.5" stroke="rgba(0,0,0,.25)"');
      }
      return;
    }
    if(isOpen||s.product==='bifold'||(s.product==='french'&&(n===2||(k===1||k===2)))){
      R(px,iy,pww,ih,frame,'stroke="'+edge+'" stroke-width="1.2" rx="1"');
      if(s.product==='windows'&&s.style==='Casement'&&s.h>980){
        var pushH=Math.max(ih*.22,Math.min(ih*.32,ih*(320/s.h))),splitY=iy+pushH;
        R(px+S,iy+S,pww-2*S,pushH-2*S,frame,'stroke="'+edge+'" stroke-width=".8"');
        glass(px+S*1.5,iy+S*1.5,pww-3*S,pushH-3*S);
        o.push('<path d="M'+(px+S*1.5)+' '+(iy+pushH-S*1.5)+' L'+(px+pww/2)+' '+(iy+S*1.5)+' L'+(px+pww-S*1.5)+' '+(iy+pushH-S*1.5)+'" stroke="#5b7489" stroke-width="1.3" fill="none" stroke-dasharray="5 4"/>');
        R(px,splitY,pww,Math.max(3,S*.65),edge);
        glass(px+S,splitY+S,pww-2*S,ih-pushH-2*S);
      }else glass(px+S,iy+S,pww-2*S,ih-2*S);
      if(s.product==='bifold'){
        var masterIndex=s.masterSide==='Left'?0:n-1;
        var isMaster=s.bifoldMode==='321'&&k===masterIndex;
        if(isMaster){
          var masterHinge=s.masterSide==='Left'?'left':'right';
          if(mir)masterHinge=masterHinge==='left'?'right':'left';
          vmark(px+S,iy+S,pww-2*S,ih-2*S,masterHinge);
          var mhx=masterHinge==='left'?px+pww-S*.55:px+S*.55;
          handle(mhx,iy+ih*.52,true);
        }else{
          var side=s.bifoldMode==='330'?s.foldSide:(s.masterSide==='Right'?'Left':'Right');
          if(mir)side=side==='Left'?'Right':'Left';
          var hingeX=side==='Left'?px+S:px+pww-S;
          o.push('<path d="M'+(side==='Left'?px+pww-S:px+S)+' '+(iy+S)+' L'+hingeX+' '+(iy+ih*.5)+' L'+(side==='Left'?px+pww-S:px+S)+' '+(iy+ih-S)+'" stroke="#5b7489" stroke-width="1.5" fill="none" stroke-dasharray="5 4"/>');
          var midX=px+pww*.5,arrowEnd=side==='Left'?px+S*2:px+pww-S*2,arrowY=iy+ih*.5;
          o.push('<path d="M'+midX+' '+arrowY+' L'+arrowEnd+' '+arrowY+' m'+(side==='Left'?7:-7)+' -5 l'+(side==='Left'?-7:7)+' 5 l'+(side==='Left'?7: -7)+' 5" stroke="#5b7489" stroke-width="1.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>');
          if(s.bifoldMode==='330'||k!==masterIndex)handle(side==='Left'?px+pww-S*.55:px+S*.55,iy+ih*.52,true);
        }
        return;
      }
      /* hinge side */
      var hinge;
      if(s.product==='french'){hinge=(k===0||(n===4&&k===1))?'left':'right'}
      else if(s.product==='bifold'){hinge=s.hand==='Left'?'right':'left'}
      else if(n===1){hinge=s.hand==='Left'?'right':'left'}
      else hinge=k<n/2?'right':'left';
      if(mir)hinge=hinge==='left'?'right':'left';
      var showH=s.product!=='bifold'||(s.hand==='Right'?k===n-1:k===0);
      if(s.product!=='bifold'||showH)vmark(px+S,iy+S,pww-2*S,ih-2*S,hinge);
      if(showH){var hx2=hinge==='left'?px+pww-S*.55:px+S*.55;handle(hx2,iy+(isDoor?ih*.52:ih*.5),isDoor&&s.product!=='french')}
    }else glass(px,iy,pww,ih);
  });
  if(s.product==='bifold'){var zy=Y+h+Math.max(10,F)+4,seg=w/n;var zz='M'+X+' '+zy;for(i=0;i<n;i++)zz+=' L'+(X+seg*i+seg/2)+' '+(zy+(i%2?-7:7))+' L'+(X+seg*(i+1))+' '+zy;o.push('<path d="'+zz+'" stroke="#10294B" stroke-width="1.6" fill="none" opacity=".5"/>')}
  var VW=w+P*2,VH=h+P*2+(s.product==='bifold'?26:10);
  return '<svg viewBox="0 0 '+VW.toFixed(0)+' '+VH.toFixed(0)+'" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="'+summaryText().replace(/"/g,'')+'">'+defs+o.join('')+'</svg>';
}

/* ---------- layout suggestions from size rules ---------- */
function openPattern(p,n){
  if(p==='bifold')return Array(n).fill(true);
  if(p==='french')return n===2?[true,true]:[false,true,true,false];
  if(p==='sliding')return n===2?[true,false]:n===3?[true,false,true]:[false,true,true,false];
  if(n===1)return[true];if(n===2)return[true,false];if(n===3)return[true,false,true];if(n===4)return[true,false,false,true];
  var a=Array(n).fill(false);a[0]=a[n-1]=true;return a;
}
function suggestions(){
  var p=st.product,W=st.w,r=RULES[p]||{},out=[];
  if(p==='bifold'){out.push(3)}else if(p==='french'){
    if(W<=(r.door_max||1600))out.push(2);
    if(W>=(r.door_min||1000)+2*(r.side_min||300))out.push(4);
    if(!out.length)out.push(W<(r.door_min||1000)?2:4);
  }else{
    var mn=r.min_panel||500,mx=r.max_panel||1000,lim=r.max_panels||(p==='sliding'?4:6),lo=Math.max(p==='windows'?1:2,Math.ceil(W/mx)),hi=Math.min(lim,Math.floor(W/mn));
    if(hi<lo)hi=lo;for(var n=lo;n<=hi&&out.length<3;n++)out.push(Math.min(n,lim));
  }
  return out.filter(function(v,i,a){return a.indexOf(v)===i}).map(function(n){
    var op=openPattern(p,n),no=op.filter(Boolean).length,each=Math.round(W/n/10)*10;
    var label=p==='bifold'?n+' panels – folding layout':p==='french'?(n===2?'Pair of doors':'Pair of doors + 2 side panels'):n+(n===1?' panel – opening':' panels – '+no+' opening, '+(n-no)+' fixed');
    return{n:n,open:op,label:label,sub:p==='french'&&n===4?'Doors '+Math.round((W*(1-2*Math.max(.15,Math.min(.3,(W-1300)/2/W))))/10)*10+' mm':'Each panel about '+each+' mm'};
  });
}
function applyLayout(n,op){st.panels=n;st.open=op.slice()}

/* ---------- summary ---------- */
function rows(){
  var P=PRODUCTS[st.product],no=st.open.filter(Boolean).length;
  var layout=st.product==='bifold'?(st.bifoldMode==='321'?'2 folding sashes + 1 independent master sash ('+st.masterSide.toLowerCase()+' side)':'3 folding sashes, folding to the '+st.foldSide.toLowerCase()):st.product==='french'?(st.panels===2?'Pair of doors':'Pair of doors + 2 side panels'):st.panels+' panels ('+no+' opening, '+(st.panels-no)+' fixed)';
  return[['Product',st.product==='windows'?st.style+' window':P.full],['Material',st.material],['Size',st.w+' mm (W) × '+st.h+' mm (H)'],['Layout',layout],
    ['Opening',st.dir+(st.product==='sliding'?'':', handle '+st.hand.toLowerCase())],['Colour (outside)',COLOURS[st.out]+' · '+RAL[st.out]],['Colour (inside)',COLOURS[st.in]+' · '+RAL[st.in]],
    ['Glass',st.glass+(st.bars==='Yes'?', Georgian bars':'')],['Handles',st.handle]];
}
function summaryText(){return rows().map(function(r){return r[0]+': '+r[1]}).join('; ')}

/* ---------- UI ---------- */
var view=$('.wz-svg'),steps=$$('.wz-steps button'),panes=$$('.wz-pane'),back=$('.btn-back'),next=$('.btn-next');
function renderProducts(){
  var box=$('.prods');box.innerHTML='';
  Object.keys(PRODUCTS).forEach(function(k){
    var P=PRODUCTS[k],t=JSON.parse(JSON.stringify(st));t.product=k;t.w=P.w;t.h=P.h;var sg;
    var n=k==='windows'?2:k==='french'?2:k==='bifold'?3:2;t.panels=n;t.open=openPattern(k,n);t.out='#f7f7f5';t.view='out';t.glass='Clear';t.bars='No';t.style='Casement';
    var b=document.createElement('button');b.type='button';b.className='prod';b.setAttribute('aria-pressed',st.product===k);
    b.innerHTML='<span class="pv">'+draw(t,{size:150,view:'out'})+'</span><b>'+(k==='windows'?'Windows':P.full)+'</b><small>'+({windows:'Casement and tilt & turn',french:'Classic pair of doors',bifold:'Fold the whole wall open',sliding:'Big glass panels that slide'})[k]+'</small>';
    b.addEventListener('click',function(){touched();st.product=k;st.w=P.w;st.h=P.h;st.dir=P.dir;if(P.mat)st.material=P.mat;if(k==='bifold'){st.material='Aluminium';st.panels=3;st.open=[true,true,true]}var sg=suggestions()[0]||{n:2,open:openPattern(k,2)};applyLayout(sg.n,sg.open);sync()});
    box.appendChild(b);
  });
}
function renderSugs(){
  var box=$('.sugs');box.innerHTML='';
  suggestions().forEach(function(sg){
    var b=document.createElement('button');b.type='button';b.className='sug';var on=sg.n===st.panels&&sg.open.join()===st.open.join();b.setAttribute('aria-pressed',on);
    var t=JSON.parse(JSON.stringify(st));t.panels=sg.n;t.open=sg.open;t.view='out';
    b.innerHTML='<span class="pv">'+draw(t,{size:90})+'</span><span><b>'+sg.label+'</b><small>'+sg.sub+'</small></span>';
    b.addEventListener('click',function(){touched();applyLayout(sg.n,sg.open);sync()});box.appendChild(b);
  });
}
function renderLayout(){
  var p=st.product,bay=p==='windows'&&st.style==='Bay Window',sash=p==='windows'&&st.style==='Sash Window',max=bay?3:p==='french'?4:p==='sliding'?(RULES.sliding||{}).max_panels||4:p==='bifold'?3:(RULES.windows||{}).max_panels||5,min=bay?3:p==='bifold'?3:p==='windows'?1:2;
  var pc=$('.pcount');pc.innerHTML='';
  for(var n=min;n<=max;n++){if(p==='french'&&n===3)continue;(function(n){var b=document.createElement('button');b.type='button';b.textContent=n+(n===1?' panel':' panels');b.setAttribute('aria-pressed',st.panels===n);
    b.addEventListener('click',function(){touched();applyLayout(n,openPattern(p,n));sync()});pc.appendChild(b)})(n)}
  var pt=$('.ptoggles');pt.innerHTML='';var can=(p==='windows'&&!bay&&!sash)||p==='sliding';$('.op-h').hidden=!(can||bay);pt.hidden=!(can||bay);$('.standard-layout-controls').hidden=p==='bifold'||sash;var bc=$('.bifold-controls');bc.hidden=p!=='bifold';bc.innerHTML='';if(p==='bifold'){st.panels=3;st.open=[true,true,true];bc.innerHTML='<h3>Bi-fold configuration</h3><div class="opts"><button type="button" data-bifold-mode="321" aria-pressed="'+(st.bifoldMode==='321')+'">2 folding sashes + 1 independent sash<small>Two panels fold together; one master door opens independently.</small></button><button type="button" data-bifold-mode="330" aria-pressed="'+(st.bifoldMode==='330')+'">3 folding sashes + 0 independent sash<small>All three panels fold and stack to one side.</small></button></div>'+(st.bifoldMode==='321'?'<h3>Independent master door position</h3><div class="opts"><button type="button" data-master-side="Left" aria-pressed="'+(st.masterSide==='Left')+'">Left</button><button type="button" data-master-side="Right" aria-pressed="'+(st.masterSide==='Right')+'">Right</button></div><p class="note">The selected panel opens independently; the other two panels fold together.</p>':'<h3>Folding direction</h3><div class="opts"><button type="button" data-fold-side="Left" aria-pressed="'+(st.foldSide==='Left')+'">Fold left</button><button type="button" data-fold-side="Right" aria-pressed="'+(st.foldSide==='Right')+'">Fold right</button></div><p class="note">All three panels fold and stack to the selected side.</p>');}
  if(bay){var info=document.createElement('p');info.className='note';info.textContent='Bay window: fixed centre section with opening side casements.';pt.appendChild(info)}if(sash){pt.hidden=false;var sinfo=document.createElement('p');sinfo.className='note';sinfo.textContent='Sash window: two vertically sliding sashes with a central meeting rail.';pt.appendChild(sinfo)}
  if(can)st.open.forEach(function(v,k){var b=document.createElement('button');b.type='button';b.className='ptg'+(v?' on':'');b.innerHTML='<span>Panel '+(k+1)+'</span><b>'+(v?(p==='sliding'?'Sliding':'Opening'):'Fixed')+'</b>';
    b.addEventListener('click',function(){touched();st.open[k]=!st.open[k];sync()});pt.appendChild(b)});
}
function setPressed(){
  if(st.product==='bifold')st.material='Aluminium';
  $$('[data-k]').forEach(function(b){var k=b.dataset.k,v=b.dataset.v;b.setAttribute('aria-pressed',String(st[k])===v)});
  $$('.only-win').forEach(function(e){e.hidden=st.product!=='windows'});
  $$('[data-group=material] [data-v=\"uPVC\"]').forEach(function(e){e.hidden=st.product==='bifold'});
  $('.cn-out').textContent=COLOURS[st.out]+' · '+RAL[st.out];$('.cn-in').textContent=COLOURS[st.in]+' · '+RAL[st.in];
  $$('[data-view]').forEach(function(b){b.setAttribute('aria-pressed',b.dataset.view===st.view)});
  $('.vlabel').textContent=st.view==='in'?'Internal view':'External view';
}
function renderSpec(){
  $('.wz-dl').innerHTML=rows().map(function(r){return '<dt>'+r[0]+'</dt><dd>'+r[1]+'</dd>'}).join('');
  $('.spec').innerHTML=rows().map(function(r,i){var stp=[1,2,3,6,6,4,4,5,5][i];return '<tr><th>'+r[0]+'</th><td>'+r[1]+'</td><td><button type="button" class="edit" data-go="'+stp+'">Edit</button></td></tr>'}).join('');
  $$('.spec .edit').forEach(function(b){b.addEventListener('click',function(){go(+b.dataset.go)})});
}
function fillForm(){
  var f=document.querySelector('#wz form.qform');if(!f)return;
  var svc=PRODUCTS[st.product].svc[st.material];
  var md=f.querySelector('details.more');if(md)md.open=true;
  var nr=f.querySelector('input[name=need][data-need=install]');if(nr&&!nr.checked){nr.checked=true;nr.dispatchEvent(new Event('change',{bubbles:true}))}
  if(f.product){Array.prototype.forEach.call(f.product.options,function(o){if(o.value===svc)f.product.value=svc})}
  if(f.width_mm)f.width_mm.value=st.w;if(f.height_mm)f.height_mm.value=st.h;
  if(f.design_details)f.design_details.value='Configurator design — '+summaryText();
  var setSel=function(sel,txt){if(!sel||!txt)return;Array.prototype.forEach.call(sel.options,function(o){if(txt.toLowerCase().indexOf(o.text.toLowerCase())===0)sel.value=o.value})};
  setSel(f.colour,COLOURS[st.out]);setSel(f.handles,st.handle);
}
function waText(){return 'Hi Sam Double Glazing Ltd, I\'d like a free quote for this design:\n'+rows().map(function(r){return '• '+r[0]+': '+r[1]}).join('\n')+'\nPostcode: '}
function sync(){
  var wv=$('.in-w'),hv=$('.in-h');if(document.activeElement!==wv)wv.value=st.w;if(document.activeElement!==hv)hv.value=st.h;
  if(st.open.length!==st.panels)st.open=openPattern(st.product,st.panels);
  view.innerHTML=draw(st);
  renderProducts();renderSugs();renderLayout();setPressed();renderSpec();fillForm();
  $('.go-wa').href='https://wa.me/'+root.dataset.wa+'?text='+encodeURIComponent(waText());
}
function go(n){
  st.step=Math.max(1,Math.min(8,n));
  panes.forEach(function(p){p.hidden=+p.dataset.step!==st.step});
  steps.forEach(function(b,i){var li=b.parentNode;li.className=i+1<st.step?'done':i+1===st.step?'cur':'';b.setAttribute('aria-current',i+1===st.step?'step':'false')});
  $('.wz-n').textContent=st.step;$('.pct').textContent=Math.round(st.step/8*100)+'% complete';$('.bar i').style.width=(st.step/8*100)+'%';
  back.style.visibility=st.step===1?'hidden':'visible';next.hidden=st.step===8;
  next.innerHTML=(st.step===7?'Get my free quote':'Next')+' <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="m9 6 6 6-6 6"/></svg>';
  $('.wz-mid').textContent=['','Product','Style & material','Size','Colour','Glass & handles','Layout & opening','Review','Your details'][st.step];
  root.classList.toggle('on-send',st.step===8);
  if(st.step===7)track('design_review',{product:st.product});
  var top=root.getBoundingClientRect().top+window.scrollY-90;if(window.scrollY>top)window.scrollTo({top:top,behavior:'smooth'});
}
steps.forEach(function(b){b.addEventListener('click',function(){go(+b.dataset.go)})});
back.addEventListener('click',function(){go(st.step-1)});next.addEventListener('click',function(){go(st.step+1)});
root.addEventListener('click',function(e){var bm=e.target.closest('[data-bifold-mode]');if(bm){st.bifoldMode=bm.dataset.bifoldMode;st.panels=3;st.open=[true,true,true];sync()}var ms=e.target.closest('[data-master-side]');if(ms){st.masterSide=ms.dataset.masterSide;sync()}var fs=e.target.closest('[data-fold-side]');if(fs){st.foldSide=fs.dataset.foldSide;sync()}var b=e.target.closest('[data-k]');if(b&&root.contains(b)){if(st.product==='bifold'&&b.dataset.k==='material'&&b.dataset.v==='uPVC')return;touched();st[b.dataset.k]=b.dataset.v;if(b.dataset.k==='style'&&b.dataset.v==='Bay Window'){st.h=1500;st.panels=3;st.open=[true,false,true]}else if(b.dataset.k==='style'&&b.dataset.v==='Sash Window'){st.panels=2;st.open=[true,true]}else if(b.dataset.k==='style'&&b.dataset.v!=='Bay Window'&&b.dataset.v!=='Sash Window'&&st.panels===3){st.panels=2;st.open=[true,false]}sync()}
  var v=e.target.closest('[data-view]');if(v){st.view=v.dataset.view;sync()}});
function dims(){var w=parseInt($('.in-w').value,10),h=parseInt($('.in-h').value,10),m=$('.dim-msg'),ok=w>=300&&w<=8000&&h>=300&&h<=3000;
  m.hidden=ok;m.textContent='Please enter a width between 300 and 8000 mm and a height between 300 and 3000 mm.';
  if(ok){touched();st.w=w;st.h=h;var sg=suggestions()[0];if(sg)applyLayout(sg.n,sg.open);sync()}}
['change','input'].forEach(function(ev){$('.in-w').addEventListener(ev,function(){clearTimeout(window.__wd);window.__wd=setTimeout(dims,ev==='input'?500:0)});$('.in-h').addEventListener(ev,function(){clearTimeout(window.__wd);window.__wd=setTimeout(dims,ev==='input'?500:0)})});

/* turn: drag + 360 sway */
var stage=$('.stage'),turn=$('.turn'),ry=-14,drag=false,x0=0,r0=0,spin=false,raf=0,t0=0,sb=$('.spin');
function set(v){ry=Math.max(-50,Math.min(50,v));turn.style.transform='rotateY('+ry+'deg) rotateX(3deg)'}set(ry);
stage.addEventListener('pointerdown',function(e){drag=true;x0=e.clientX;r0=ry;stop();try{stage.setPointerCapture(e.pointerId)}catch(_){}});
stage.addEventListener('pointermove',function(e){if(drag)set(r0+(e.clientX-x0)*.35)});
['pointerup','pointercancel'].forEach(function(ev){stage.addEventListener(ev,function(){drag=false})});
function stop(){spin=false;sb.setAttribute('aria-pressed','false');cancelAnimationFrame(raf)}
function loop(t){if(!spin)return;if(!t0)t0=t;set(Math.sin((t-t0)/900)*42);raf=requestAnimationFrame(loop)}
sb.addEventListener('click',function(){if(spin){stop();return}spin=true;t0=0;sb.setAttribute('aria-pressed','true');raf=requestAnimationFrame(loop)});

/* download image */
$('.go-dl').addEventListener('click',function(){
  var svg=view.querySelector('svg'),vb=svg.viewBox.baseVal,W=1000,H=1400,cv=document.createElement('canvas');cv.width=W;cv.height=H;var c=cv.getContext('2d');
  c.fillStyle='#F4F6F8';c.fillRect(0,0,W,H);var im=new Image();
  im.onload=function(){var sc=Math.min(760/vb.width,700/vb.height),dw=vb.width*sc,dh=vb.height*sc;c.drawImage(im,(W-dw)/2,60+(700-dh)/2,dw,dh);
    c.fillStyle='#10294B';c.fillRect(0,820,W,580);c.fillStyle='#fff';c.font='700 40px Poppins, sans-serif';c.fillText('Sam Double Glazing Ltd — my design',60,895);
    c.font='400 26px Poppins, sans-serif';rows().forEach(function(r,i){c.fillStyle='#9fb0c4';c.fillText(r[0],60,950+i*42);c.fillStyle='#fff';c.fillText(r[1],330,950+i*42)});
    c.fillStyle='#ff8a90';c.font='600 26px Poppins, sans-serif';c.fillText('07399 331633 · samdoubleglazingltd.co.uk · Final design confirmed at your free survey',60,1360);
    var a=document.createElement('a');a.download='my-window-door-design.png';a.href=cv.toDataURL('image/png');document.body.appendChild(a);a.click();a.remove()};
  im.src='data:image/svg+xml;charset=utf-8,'+encodeURIComponent(new XMLSerializer().serializeToString(svg).replace('<svg ','<svg width="'+vb.width+'" height="'+vb.height+'" '));
});

/* start: ?product=bifold etc. */
var q=new URLSearchParams(location.search).get('product');if(q&&PRODUCTS[q]){st.product=q;st.w=PRODUCTS[q].w;st.h=PRODUCTS[q].h;if(PRODUCTS[q].mat)st.material=PRODUCTS[q].mat}
var s0=suggestions()[0];if(s0)applyLayout(s0.n,s0.open);
sync();go(1);
})();
