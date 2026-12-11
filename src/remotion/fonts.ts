// Fuentes incluidas en el proyecto (funcionan sin internet).
import '@fontsource/montserrat/latin-400.css';
import '@fontsource/montserrat/latin-700.css';
import '@fontsource/montserrat/latin-900.css';
import '@fontsource/inter/latin-400.css';
import '@fontsource/inter/latin-600.css';
import '@fontsource/inter/latin-800.css';
import '@fontsource/cinzel/latin-400.css';
import '@fontsource/cinzel/latin-700.css';
import '@fontsource/bebas-neue/latin-400.css';
import '@fontsource/special-elite/latin-400.css';
import '@fontsource/orbitron/latin-500.css';
import '@fontsource/orbitron/latin-800.css';
import '@fontsource/space-grotesk/latin-400.css';
import '@fontsource/space-grotesk/latin-700.css';
import '@fontsource/oswald/latin-400.css';
import '@fontsource/oswald/latin-700.css';

import { continueRender, delayRender } from 'remotion';

const FACES = [
  '400 40px Montserrat', '700 40px Montserrat', '900 40px Montserrat',
  '400 40px Inter', '600 40px Inter', '800 40px Inter',
  '400 40px Cinzel', '700 40px Cinzel', '400 40px "Bebas Neue"', '400 40px "Special Elite"',
  '500 40px Orbitron', '800 40px Orbitron', '400 40px "Space Grotesk"', '700 40px "Space Grotesk"',
  '400 40px Oswald', '700 40px Oswald',
];

if (typeof document !== 'undefined' && document.fonts) {
  const handle = delayRender('Cargando fuentes');
  Promise.all(FACES.map((f) => document.fonts.load(f)))
    .catch(() => undefined)
    .finally(() => continueRender(handle));
}
