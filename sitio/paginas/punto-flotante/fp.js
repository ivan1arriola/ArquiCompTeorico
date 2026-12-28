// Punto flotante IEEE 754 con formato (e bits de exponente, f de mantisa). Todo con BigInt, exacto.
const FMT={half:{e:5,f:10,n:'Media (16 bits)'},single:{e:8,f:23,n:'Simple (32 bits)'},double:{e:11,f:52,n:'Doble (64 bits)'}};
const bias=F=>(1<<(F.e-1))-1;
const tot=F=>1+F.e+F.f;
const bl=x=>x===0n?0:x.toString(2).length;
function fields(bits,F){const f=BigInt(F.f),e=BigInt(F.e);return{s:Number(bits>>(f+e)),E:Number((bits>>f)&((1n<<e)-1n)),F:bits&((1n<<f)-1n)}}
function pack(s,E,Fr,F){return (BigInt(s)<<BigInt(F.e+F.f))|(BigInt(E)<<BigInt(F.f))|Fr}
const Emax=F=>(1<<F.e)-1;
function classify(bits,F){const d=fields(bits,F);let cls;
 if(d.E===Emax(F))cls=d.F===0n?'inf':'nan';else if(d.E===0)cls=d.F===0n?'zero':'denorm';else cls='norm';
 const b=bias(F);let sig=0n,exp=0;
 if(cls==='norm'){sig=(1n<<BigInt(F.f))|d.F;exp=d.E-b}else if(cls==='denorm'||cls==='zero'){sig=d.F;exp=1-b}
 return{...d,cls,sig,exp}}
const CLSN={norm:'normalizado',denorm:'desnormalizado',zero:'cero',inf:'infinito',nan:'NaN (no es un número)'};
function toNumber(c,F){if(c.cls==='nan')return NaN;if(c.cls==='inf')return c.s?-Infinity:Infinity;let v=Number(c.sig),a=c.exp-F.f;while(a>1000){v*=2**1000;a-=1000}while(a<-1000){v*=2**-1000;a+=1000}v*=2**a;return c.s?-v:v}
function numStr(v){if(v===0)return '0';const a=Math.abs(v);return (a<1e-4||a>=1e9)?v.toExponential():String(v)}
function binStr(x,w){return x.toString(2).padStart(w,'0')}
function hex(bits,F){return '0x'+bits.toString(16).toUpperCase().padStart(Math.ceil(tot(F)/4),'0')}
function show(bits,F){const d=fields(bits,F);return `${d.s} ${binStr(BigInt(d.E),F.e)} ${binStr(d.F,F.f)}`}
// cierra: valor = (-1)^s * r * 2^p  (r>0 BigInt). mode 'trunc' | 'round'. devuelve {bits, notes[], lost}
function finish(s,r,p,F,mode){const b=bias(F),notes=[];
 if(r===0n)return{bits:pack(s,0,0n,F),notes:['El resultado es 0.'],lost:false};
 let e=p+bl(r)-1;const norm=e>=1-b;const t=norm?e-F.f:1-b-F.f;const sh=t-p;let q,rem=0n,half=0n;
 if(sh>0){q=r>>BigInt(sh);rem=r&((1n<<BigInt(sh))-1n);half=1n<<BigInt(sh-1)}else q=r<<BigInt(-sh);
 const lost=rem!==0n;let up=false;
 if(mode==='round'&&lost&&(rem>half||(rem===half&&(q&1n))))up=true;
 if(up)q+=1n;
 if(lost)notes.push(mode==='round'?(up?'Al redondear al más cercano se sube la mantisa (se perdió información).':'Se perdieron bits que no alcanzan para subir: queda igual (se perdió información).'):'Se truncó la mantisa (se perdieron bits de la derecha).');
 let E,Fr;
 if(norm){if(q>>BigInt(F.f+1)){q>>=1n;e+=1;notes.push('Al redondear la mantisa dio 10,0…0: se renormaliza y el exponente sube 1.')}
  if(e>b){notes.push('El exponente real supera el máximo ('+b+'): desborda a infinito.');return{bits:pack(s,Emax(F),0n,F),notes,lost:true}}
  E=e+b;Fr=q-(1n<<BigInt(F.f))}
 else{if(q>>BigInt(F.f)){E=1;Fr=q-(1n<<BigInt(F.f));notes.push('Al redondear pasa a ser el menor normalizado.')}else{E=0;Fr=q;notes.push('Queda desnormalizado (exponente real menor que '+(1-b)+').')}}
 return{bits:pack(s,E,Fr,F),notes,lost}}
// decimal -> bits (con pasos)
function encode(x,F,mode){const steps=[];const b=bias(F);
 if(Number.isNaN(x))return{bits:pack(0,Emax(F),1n<<BigInt(F.f-1),F),steps:['NaN: E todo en 1 y F distinto de 0.']};
 const s=(x<0||Object.is(x,-0))?1:0;steps.push(`Signo: ${s?'negativo':'positivo'}, S = ${s}.`);
 const a=Math.abs(x);
 if(a===Infinity)return{bits:pack(s,Emax(F),0n,F),steps:[...steps,'Infinito: E todo en 1 y F = 0.']};
 if(a===0)return{bits:pack(s,0,0n,F),steps:[...steps,'Cero: E = 0 y F = 0.']};
 const ip=BigInt(Math.floor(a));let fr=a-Math.floor(a),fs='';for(let i=0;i<60&&fr>0;i++){fr*=2;if(fr>=1){fs+='1';fr-=1}else fs+='0'}
 steps.push(`|x| en binario: ${ip.toString(2)}${fs?','+fs+(fr>0?'…':''):''}`);
 // r exacto del double: a = m*2^k
 let k=0,m=a;while(!Number.isInteger(m)&&k>-1074){m*=2;k--}
 const r=BigInt(m);let r2=r,p=k;
 let e=p+bl(r2)-1;
 const mant=ip===0n&&e<0?'':'';
 steps.push(`Se corre la coma hasta dejar un solo 1 a la izquierda: |x| = 1,… × 2^${e}`+(e<1-b?` (es menor que 2^${1-b}: va desnormalizado)`:''));
 const res=finish(s,r2,p,F,mode);
 const c=classify(res.bits,F);
 if(c.cls==='norm')steps.push(`Exponente en desplazamiento: E = ${c.exp} + ${b} = ${c.E} = ${binStr(BigInt(c.E),F.e)}.`);
 else if(c.cls==='denorm')steps.push(`Desnormalizado: E = 0 y F = |x| / 2^${1-b-F.f} (se asume 0 implícito y exponente real ${1-b}).`);
 else if(c.cls==='inf')steps.push('Mayor que el máximo representable: infinito.');
 if(c.cls!=='inf')steps.push(`Mantisa F (sin el 1 implícito, ${F.f} bits): ${binStr(c.F,F.f)}.`);
 res.notes.forEach(n=>steps.push(n));
 return{bits:res.bits,steps}}
function parseOperand(str,F,mode){str=String(str).trim().replace(/_/g,'');
 if(/^0x[0-9a-f]+$/i.test(str)){const v=BigInt(str);if(v>>BigInt(tot(F)))throw new Error('El hexadecimal no entra en '+tot(F)+' bits.');return{bits:v,from:'hex'}}
 const sp=str.replace(/\s+/g,'');
 if(/^[01]+$/.test(sp)&&sp.length===tot(F))return{bits:BigInt('0b'+sp),from:'bits'};
 const t=str.replace(',','.');
 if(/^[+-]?(\d+\.?\d*|\.\d+)(e[+-]?\d+)?$/i.test(t)||/^[+-]?(inf|infinity|nan)$/i.test(t)){const x=/nan/i.test(t)?NaN:/inf/i.test(t)?(t[0]=='-'?-Infinity:Infinity):parseFloat(t);return{bits:encode(x,F,mode).bits,from:'dec'}}
 throw new Error('No entiendo "'+str+'": usá un decimal (10,5625), hexa (0x4140) o '+tot(F)+' bits.')}
// suma / resta
function addsub(xb,yb,F,mode,sub){const st=[];const X=classify(xb,F);let Y=classify(yb,F);
 let ys=Y.s;if(sub){ys^=1;st.push('Resta: se cambia el signo del segundo operando y se suma.')}
 if(X.cls==='nan'||Y.cls==='nan')return{bits:pack(0,Emax(F),1n<<BigInt(F.f-1),F),steps:['Algún operando es NaN: el resultado es NaN.']};
 if(X.cls==='inf'||Y.cls==='inf'){if(X.cls==='inf'&&Y.cls==='inf'&&X.s!==ys)return{bits:pack(0,Emax(F),1n<<BigInt(F.f-1),F),steps:['∞ − ∞: indeterminado, NaN.']};const s=X.cls==='inf'?X.s:ys;return{bits:pack(s,Emax(F),0n,F),steps:['Hay un infinito: el resultado es infinito.']}}
 const b=bias(F);const f=F.f;
 st.push(`Operando 1: S=${X.s}, E=${X.E}, mantisa ${(X.cls==='norm'?'1,':'0,')+binStr(X.F,f)}, exponente real ${X.exp}.`);
 st.push(`Operando 2: S=${ys}, E=${Y.E}, mantisa ${(Y.cls==='norm'?'1,':'0,')+binStr(Y.F,f)}, exponente real ${Y.exp}.`);
 let A={s:X.s,sig:X.sig,exp:X.exp},B={s:ys,sig:Y.sig,exp:Y.exp};
 if(A.exp<B.exp||(A.exp===B.exp&&A.sig<B.sig)){[A,B]=[B,A];st.push('Se llama A al de mayor valor absoluto (exponente mayor) y B al otro.')}
 const d=A.exp-B.exp;
 st.push(`1) Alinear exponentes: diferencia ${d}. La mantisa de B se corre ${d} lugar${d==1?'':'es'} a la derecha (queda en el exponente ${A.exp}).`);
 const bs=B.sig.toString(2).padStart(f+1,'0');const sh=d>f+8?'0,'+'0'.repeat(Math.min(d-1,40))+(d>41?'…':'')+bs:(('0'.repeat(Math.max(0,d))+bs).padStart(f+1+d,'0'));
 const same=A.s===B.s;const emin=B.exp-f;
 const ra=A.sig<<BigInt(A.exp-B.exp),rb=B.sig;
 let r=same?ra+rb:ra-rb;st.push(`2) Signos ${same?'iguales: se suman':'distintos: se resta la menor de la mayor'} las mantisas (con el 1 implícito, si lo tienen).`);
 st.push(`   Signo del resultado: el de A (${A.s?'−':'+'}).`);
 const res=r===0n?{bits:pack(0,0,0n,F),notes:['Da exactamente 0.'],lost:false}:finish(A.s,r,emin,F,mode);
 const c=classify(res.bits,F);
 st.push(`3) Normalizar y armar el código: resultado ${c.cls==='norm'?'1,':'0,'}${binStr(c.F,f)} × 2^${c.exp}.`);
 res.notes.forEach(n=>st.push('   '+n));
 return{bits:res.bits,steps:st}}
function mulf(xb,yb,F,mode){const st=[];const X=classify(xb,F),Y=classify(yb,F),f=F.f,b=bias(F);
 if(X.cls==='nan'||Y.cls==='nan')return{bits:pack(0,Emax(F),1n<<BigInt(f-1),F),steps:['Algún operando es NaN: NaN.']};
 const s=X.s^Y.s;
 if(X.cls==='inf'||Y.cls==='inf'){if(X.cls==='zero'||Y.cls==='zero')return{bits:pack(0,Emax(F),1n<<BigInt(f-1),F),steps:['∞ × 0: indeterminado, NaN.']};return{bits:pack(s,Emax(F),0n,F),steps:['Hay un infinito: el resultado es infinito con el signo '+(s?'−':'+')+'.']}}
 st.push(`Operando 1: S=${X.s}, exponente real ${X.exp}, mantisa ${(X.cls==='norm'?'1,':'0,')+binStr(X.F,f)}.`);
 st.push(`Operando 2: S=${Y.s}, exponente real ${Y.exp}, mantisa ${(Y.cls==='norm'?'1,':'0,')+binStr(Y.F,f)}.`);
 st.push(`1) Signo: ${X.s} ⊕ ${Y.s} = ${s} (${s?'negativo':'positivo'}).`);
 st.push(`2) Exponentes: ${X.exp} + ${Y.exp} = ${X.exp+Y.exp}. (En código: E1 + E2 − ${b} = ${X.E} + ${Y.E} − ${b} = ${X.E+Y.E-b}.)`);
 const r=X.sig*Y.sig;
 if(r===0n)return{bits:pack(s,0,0n,F),steps:[...st,'Un factor es 0: el resultado es 0.']};
 const pr=r.toString(2).padStart(2*f+2,'0');
 st.push(`3) Se multiplican las mantisas: producto = ${pr.slice(0,2)},${pr.slice(2)} (${2*f} bits después de la coma).`);
 const res=finish(s,r,X.exp+Y.exp-2*f,F,mode);const c=classify(res.bits,F);
 st.push(`4) Normalizar${(r>>BigInt(2*f+1))?' (el producto es ≥ 2: se corre la coma 1 lugar y el exponente sube 1)':''} y quedarse con ${f} bits de mantisa: ${c.cls==='norm'?'1,':'0,'}${binStr(c.F,f)} × 2^${c.exp}.`);
 res.notes.forEach(n=>st.push('   '+n));
 return{bits:res.bits,steps:st}}
function cmpf(xb,yb,F){const X=classify(xb,F),Y=classify(yb,F),st=[];
 if(X.cls==='nan'||Y.cls==='nan')return{r:'No se pueden comparar: hay un NaN.',steps:st};
 const zx=X.cls==='zero',zy=Y.cls==='zero';
 st.push(`Signos: ${X.s} y ${Y.s}.`);
 if(zx&&zy)return{r:'Son iguales (+0 = −0).',steps:st};
 if(X.s!==Y.s){const r=X.s?'El 2.º es mayor (el 1.º es negativo y el 2.º positivo).':'El 1.º es mayor (el 1.º es positivo y el 2.º negativo).';st.push('Signos distintos: decide el signo.');return{r,steps:st}}
 const mx=xb&((1n<<BigInt(F.e+F.f))-1n),my=yb&((1n<<BigInt(F.e+F.f))-1n);
 st.push(`Signos iguales: se compara | exponente | mantisa | como binario natural:`);st.push(`   ${binStr(mx,F.e+F.f)}  frente a  ${binStr(my,F.e+F.f)}`);
 if(mx===my)return{r:'Son iguales.',steps:st};
 const gt=mx>my;const posGreater=gt;const first=X.s?!gt:gt;
 st.push(gt?'La tira del 1.º es mayor.':'La tira del 2.º es mayor.');
 if(X.s)st.push('Ambos negativos: es mayor el de tira MENOR.');
 return{r:first?'El 1.º es mayor.':'El 2.º es mayor.',steps:st}}
if(typeof module!=='undefined')module.exports={FMT,classify,encode,addsub,mulf,cmpf,parseOperand,toNumber,show,hex,pack,fields,bias};
