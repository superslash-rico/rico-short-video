import React from 'react';
import {AbsoluteFill,useCurrentFrame,useVideoConfig} from 'remotion';
const sat=x=>Math.min(1,Math.max(0,x)),soft=x=>{let k=sat(x);return k*k*(3-2*k)};
function hole(r){return r<.05?'':' M'+r+' 0 A'+r+' '+r+' 0 1 0 '+(-r)+' 0 A'+r+' '+r+' 0 1 0 '+r+' 0Z'}
const six='M-336 -8 C-336 -145 -259 -255 -191 -364 L30 -718 L341 -718 L83 -332 C246 -304 346 -177 346 -3 C346 198 204 338 0 338 C-195 338 -336 204 -336 -8 Z';
export default function Portal({item}){
 const {fps}=useVideoConfig(),t=useCurrentFrame()/fps-.3;
 const {blue,ice,night,pink}=item.props;
 const hold=1-soft((t+.31)/.278),out=soft((t-.068)/.37);
 const z=1+9*Math.pow(hold,.70)+8.2*Math.pow(out,2);
 const r=153; const iris=153*(1-soft((t+.101)/.095)+soft(t/.135));
 const y=960+155/z+hold*82;
 const colors=['#280557',blue,'#8417DE',pink,'#BA83FF','#F2D5FF',ice];
 const rot=(hold-out)*30;
 return <AbsoluteFill>
   <svg width={1080} height={1920} viewBox="0 0 1080 1920">
   <defs><linearGradient id="slx-v3-6" x1="0%" y1="0%" x2="88%" y2="100%"><stop offset="0" stopColor="#8417DE"/><stop offset=".35" stopColor={ice}/><stop offset=".51" stopColor="#FFFCFF"/><stop offset=".82" stopColor="#C790FF"/><stop offset="1" stopColor={blue}/></linearGradient></defs>
   <g transform={'translate(540 '+y+') rotate('+rot+') scale('+z+')'}>
    <defs><radialGradient id="portal-bg-v3"><stop offset="0%" stopColor={blue}/><stop offset="32%" stopColor="#270752"/><stop offset="59%" stopColor={night}/></radialGradient></defs>
    <path fill="url(#portal-bg-v3)" fillRule="evenodd" d={'M-1450 -1500H1450V1500H-1450Z'+hole(iris)}/>
    {colors.map((c,i)=><path key={i} fill={c} fillRule="evenodd" d={six+hole(r)} transform={'scale('+(1+.037*(6-i))+')'}/>)}
    <path d={six+hole(r)} fill="url(#slx-v3-6)" fillRule="evenodd" stroke={ice} strokeWidth={2}/>
    {Array.from({length:6},(_,i)=><circle key={i} r={Math.max(0,r*(1+i*.033))} fill="none" stroke={[night,blue,'#6603CC','#AC33EC','#DC9CFF',ice][i]} strokeWidth={r>.8?5:0}/>)}
   </g>
   </svg></AbsoluteFill>
}
