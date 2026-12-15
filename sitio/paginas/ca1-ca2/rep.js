// Representaciones de enteros en n bits (BigInt). rep: nat, vas, c1, c2, des
const REPN={nat:'Binario natural',vas:'Valor absoluto y signo',c1:'Complemento a 1',c2:'Complemento a 2',des:'Desplazamiento'};
const mask=n=>(1n<<BigInt(n))-1n;
function range(rep,n,d){const h=1n<<BigInt(n-1),t=1n<<BigInt(n);
 if(rep==='nat')return[0n,t-1n];if(rep==='vas'||rep==='c1')return[-(h-1n),h-1n];if(rep==='c2')return[-h,h-1n];return[-d,t-1n-d]}
function enc(rep,N,n,d){const[lo,hi]=range(rep,n,d);if(N<lo||N>hi)return null;const m=mask(n),h=1n<<BigInt(n-1);
 if(rep==='nat')return N;if(rep==='vas')return N<0n?(-N)|h:N;if(rep==='c1')return N<0n?(~(-N))&m:N;if(rep==='c2')return N&m;return N+d}
function dec(rep,b,n,d){const m=mask(n),h=1n<<BigInt(n-1);b&=m;
 if(rep==='nat')return b;if(rep==='vas')return b&h?-(b&(h-1n)):b;if(rep==='c1')return b&h?-((~b)&m):b;if(rep==='c2')return b&h?b-(1n<<BigInt(n)):b;return b-d}
const bs=(b,n)=>b.toString(2).padStart(n,'0');
// suma de n bits: devuelve bits, carry final, carry hacia el msb, flags
function addn(a,b,n,cin=0n){const m=mask(n),h=1n<<BigInt(n-1);const s=a+b+cin;const r=s&m;const c=Number((s>>BigInt(n))&1n);
 const lo=(a&(h-1n))+(b&(h-1n))+cin;const cin_msb=Number((lo>>BigInt(n-1))&1n);
 return{r,C:c,Cin:cin_msb,V:c^cin_msb,N:Number((r&h)>>BigInt(n-1)),Z:r===0n?1:0}}
function carries(a,b,n){let c=0n,s='';for(let i=0;i<n;i++){const x=(a>>BigInt(i))&1n,y=(b>>BigInt(i))&1n;c=(x&y)|(x&c)|(y&c);s=c.toString()+s}return s}
if(typeof module!=='undefined')module.exports={REPN,range,enc,dec,bs,addn,carries,mask};
