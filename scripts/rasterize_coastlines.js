[Reading 12 lines from start (total: 12 lines, 0 remaining)]

const fs=require('fs'),tj=require('topojson-client'),{createCanvas}=require('@napi-rs/canvas');
const GW=720,GH=360,S=3;
const topo=JSON.parse(fs.readFileSync('node_modules/world-atlas/land-50m.json'));
const land=tj.feature(topo,topo.objects.land);
const cv=createCanvas(GW*S,GH*S),c=cv.getContext('2d');c.fillStyle='#000';c.fillRect(0,0,GW*S,GH*S);c.fillStyle='#fff';
const polys=[];const add=g=>{if(g.type=='Polygon')polys.push(g.coordinates);else if(g.type=='MultiPolygon')g.coordinates.forEach(p=>polys.push(p));else if(g.geometries)g.geometries.forEach(add)};
(land.features?land.features.map(f=>f.geometry):[land.geometry||land]).forEach(add);
const unw=r=>{let o=[],off=0;r.forEach(([x,y],i)=>{if(i){const px=r[i-1][0];if(x-px>180)off-=360;else if(x-px<-180)off+=360}o.push([x+off,y])});return Math.abs(o[o.length-1][0]-o[0][0])<1?o:r};
for(const p of polys){for(const dx of [-360,0,360]){c.beginPath();for(const ring of p){unw(ring).forEach(([x,y],i)=>{const X=(x+dx+180)*S*GW/360,Y=(90-y)*S*GW/360;i?c.lineTo(X,Y):c.moveTo(X,Y)});c.closePath()}c.fill('evenodd')}}
const d=c.getImageData(0,0,GW*S,GH*S).data,real=new Uint8Array(GW*GH);
for(let j=0;j<GH;j++)for(let i=0;i<GW;i++){let s=0;for(let a=0;a<S;a++)for(let b=0;b<S;b++)s+=d[(((j*S+a)*GW*S)+i*S+b)*4]>127;real[j*GW+i]=s>=S*S/2?1:0}
fs.writeFileSync('land720.bin',Buffer.from(real));console.log('cells',real.reduce((a,b)=>a+b,0));

[executed on device: omarchy (255a3a0a-5785-427e-b753-ee9d0d669d0e)]