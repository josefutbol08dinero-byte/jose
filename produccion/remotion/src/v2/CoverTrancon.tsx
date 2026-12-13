import React from 'react';
import {AbsoluteFill, Composition, Img, staticFile} from 'remotion';
import '@fontsource/montserrat/900.css';
import AN from './tranconAnchors.json';
import {Character, LightDefs} from './rig2';

// Portada (miniatura) llamativa para "Trancón fantasma"
const A = AN as unknown as Record<string, Record<string, number[]>>;
const Ghost: React.FC = () => (
	<g>
		<path d="M -110 60 Q -120 -150 0 -160 Q 120 -150 110 60 L 110 120 L 74 92 L 38 124 L 0 92 L -38 124 L -74 92 L -110 120 Z" fill="#f4f7ff" stroke="#111" strokeWidth={12} strokeLinejoin="round" />
		<ellipse cx={-40} cy={-40} rx={18} ry={26} fill="#111" /><ellipse cx={40} cy={-40} rx={18} ry={26} fill="#111" />
		<ellipse cx={0} cy={20} rx={22} ry={28} fill="#111" />
	</g>
);
const txt = (size: number, color: string, stroke = 22): React.CSSProperties => ({fontFamily: 'Montserrat', fontWeight: 900, fontSize: size, lineHeight: 0.98, color, WebkitTextStroke: `${stroke}px #000`, paintOrder: 'stroke fill', textShadow: '0 14px 0 rgba(0,0,0,0.55)', letterSpacing: -2});
const Cover: React.FC = () => {
	const [rx, ry] = A.p4.redcar;
	return (
		<AbsoluteFill style={{background: '#000'}}>
			{/* fondo: el trancón visto desde el puente, acercado al carro rojo */}
			<AbsoluteFill style={{transformOrigin: `${rx}px ${ry}px`, transform: 'scale(1.55)', filter: 'saturate(1.35) contrast(1.12) brightness(1.08)'}}>
				<Img src={staticFile('trancon/p4.png')} style={{width: 1080, height: 1920}} />
			</AbsoluteFill>
			<AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 55%, rgba(0,0,0,0) 35%, rgba(0,0,0,0.6) 100%)'}} />
			<AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(0,0,0,0.75) 0%, rgba(0,0,0,0) 30%, rgba(0,0,0,0) 62%, rgba(0,0,0,0.8) 100%)'}} />
			<svg width={1080} height={1920} viewBox="0 0 1080 1920" style={{position: 'absolute'}}>
				<LightDefs />
				<defs><filter id="gl" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="14" /></filter></defs>
				{/* círculo rojo sobre el carro del celular */}
				<circle cx={rx} cy={ry} r={110} fill="none" stroke="#ff1f1f" strokeWidth={30} opacity={0.5} filter="url(#gl)" />
				<circle cx={rx} cy={ry} r={110} fill="none" stroke="#ff2a2a" strokeWidth={16} />
				{/* flecha */}
				<path d={`M 560 820 Q ${rx - 20} 860 ${rx - 30} ${ry - 140}`} stroke="#000" strokeWidth={42} fill="none" strokeLinecap="round" />
				<path d={`M 560 820 Q ${rx - 20} 860 ${rx - 30} ${ry - 140}`} stroke="#ffd400" strokeWidth={24} fill="none" strokeLinecap="round" />
				<path d={`M ${rx - 78} ${ry - 160} L ${rx + 14} ${ry - 160} L ${rx - 30} ${ry - 100} Z`} fill="#ffd400" stroke="#000" strokeWidth={10} strokeLinejoin="round" />
				{/* fantasma */}
				<g transform="translate(880 600) rotate(10) scale(1.1)"><Ghost /></g>
				{/* policía sorprendido */}
				<Character x={250} y={2080} s={1.6} frame={3} light="lit-stage" outfit="suit" base="#2c3e66" shirt="#e9eef2" tie="#1d2a44" shoes="#111" hair="side" hairColor="#2a1a10" cap="#22325a" vest seed={4}
					expr="shock" armL={[150, -60]} armR={[150, -60]} look={0.8} bob={0} headTilt={-6} />
			</svg>
			<div style={{position: 'absolute', top: 90, width: 1080, textAlign: 'center'}}>
				<div style={txt(132, '#fff')}>TRANCÓN</div>
				<div style={{...txt(132, '#ffd400'), marginTop: 6}}>SIN CHOQUE</div>
			</div>
			<div style={{position: 'absolute', top: 690, left: 40, transform: 'rotate(-4deg)'}}>
				<div style={{fontFamily: 'Montserrat', fontWeight: 900, fontSize: 78, color: '#fff', background: '#e8201c', padding: '14px 30px', borderRadius: 18, border: '9px solid #000', boxShadow: '0 14px 0 rgba(0,0,0,0.5)', lineHeight: 1}}>¿QUIÉN<br />LO CAUSÓ?</div>
			</div>
		</AbsoluteFill>
	);
};
export const CoverComp: React.FC = () => <Composition id="CoverTrancon" component={Cover} durationInFrames={1} fps={30} width={1080} height={1920} />;
