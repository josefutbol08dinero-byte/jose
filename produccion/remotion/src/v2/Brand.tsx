import React from 'react';
import {AbsoluteFill, Composition, Img, staticFile} from 'remotion';
import '@fontsource/montserrat/900.css';
import '@fontsource/montserrat/800.css';
import {Character, LightDefs} from './rig2';

// Identidad del canal "¿Y Eso Por Qué?": logo (800x800) y banner (2560x1440)
const Q: React.FC<{x: number; y: number; s: number; rot?: number; fill?: string}> = ({x, y, s, rot = 0, fill = '#e8201c'}) => (
	<text x={x} y={y} transform={`rotate(${rot} ${x} ${y})`} textAnchor="middle" style={{fontFamily: 'Montserrat', fontWeight: 900, fontSize: s}} fill={fill} stroke="#111" strokeWidth={s * 0.09} paintOrder="stroke" strokeLinejoin="round">?</text>
);

const Logo: React.FC = () => (
	<AbsoluteFill style={{background: 'radial-gradient(circle at 45% 40%, #ffe55c 0%, #ffd400 45%, #f5a800 100%)'}}>
		<svg width={800} height={800} viewBox="0 0 800 800">
			<LightDefs />
			{/* rayos de fondo */}
			{Array.from({length: 16}).map((_, i) => {
				const a = (i / 16) * Math.PI * 2;
				return <path key={i} d={`M 380 430 L ${380 + Math.cos(a - 0.09) * 700} ${430 + Math.sin(a - 0.09) * 700} L ${380 + Math.cos(a + 0.09) * 700} ${430 + Math.sin(a + 0.09) * 700} Z`} fill="#fff" opacity={0.13} />;
			})}
			{/* cabeza del personaje (cuerpo recortado abajo) */}
			<Character x={375} y={1150} s={1.32} frame={2} outfit="suit" base="#2c3e66" shirt="#fff" tie="#e8201c" hair="messy" hairColor="#3a2414" expr="shock" look={0.9} headTilt={-8} bob={0} armL={[10, 6]} armR={[10, 6]} seed={7} />
			<Q x={610} y={330} s={300} rot={14} />
			<Q x={150} y={250} s={140} rot={-18} fill="#fff" />
		</svg>
	</AbsoluteFill>
);

const Banner: React.FC = () => (
	<AbsoluteFill style={{background: '#111'}}>
		<Img src={staticFile('trancon/p7a.png')} style={{position: 'absolute', width: 2560, height: 4551, top: -1900, filter: 'brightness(0.55) saturate(1.2) blur(3px)'}} />
		<AbsoluteFill style={{background: 'linear-gradient(90deg, rgba(255,212,0,0.95) 0%, rgba(255,212,0,0.9) 42%, rgba(255,212,0,0) 70%)'}} />
		<svg width={2560} height={1440} viewBox="0 0 2560 1440" style={{position: 'absolute'}}>
			<LightDefs />
			<Character x={800} y={960} s={0.6} frame={2} outfit="suit" base="#2c3e66" shirt="#fff" tie="#e8201c" hair="messy" hairColor="#3a2414" expr="shock" look={0.9} headTilt={-6} bob={0} armL={[150, -60]} armR={[150, -60]} seed={7} />
			<Q x={930} y={650} s={150} rot={14} />
			<Q x={650} y={640} s={90} rot={-16} fill="#fff" />
		</svg>
		<div style={{position: 'absolute', left: 1040, top: 520, width: 1100}}>
			<div style={{fontFamily: 'Montserrat', fontWeight: 900, fontSize: 140, lineHeight: 1, color: '#fff', WebkitTextStroke: '20px #111', paintOrder: 'stroke fill', textShadow: '0 14px 0 rgba(0,0,0,0.5)', letterSpacing: -3}}>¿Y ESO<br /><span style={{color: '#ffd400'}}>POR QUÉ?</span></div>
			<div style={{marginTop: 26, display: 'inline-block', fontFamily: 'Montserrat', fontWeight: 800, fontSize: 46, color: '#111', background: '#fff', padding: '8px 24px', borderRadius: 12, border: '6px solid #111'}}>Curiosidades que nadie te explicó</div>
		</div>
	</AbsoluteFill>
);

export const BrandRoot: React.FC = () => (
	<>
		<Composition id="Logo" component={Logo} durationInFrames={1} fps={30} width={800} height={800} />
		<Composition id="Banner" component={Banner} durationInFrames={1} fps={30} width={2560} height={1440} />
	</>
);
