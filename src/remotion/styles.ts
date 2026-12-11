// Catálogo de estilos por nicho. Datos puros: lo usan el video, el servidor y el panel.
import type { BlockType } from './types';

export type Background = 'gradient' | 'grid' | 'particles' | 'rays' | 'stars' | 'noise' | 'paper';
export type CaptionStyle = 'pop' | 'box' | 'karaoke';
export type Transition = 'slide' | 'fade' | 'zoom' | 'wipe';

export interface NicheStyle {
  id: string;
  name: string;
  emoji: string;
  description: string;
  niches: string[];
  examples: string[];
  palette: {
    bg1: string;
    bg2: string;
    primary: string;
    accent: string;
    text: string;
    muted: string;
  };
  headingFont: string;
  bodyFont: string;
  uppercaseTitles: boolean;
  background: Background;
  captionStyle: CaptionStyle;
  transition: Transition;
  /** Bloques que más usa este estilo (Claude los prioriza). */
  preferredBlocks: BlockType[];
  /** Guía de guion para Claude. */
  scriptGuide: string;
  /** Palabras para buscar/priorizar voces en Fish Audio. */
  voiceHints: string[];
  sampleTopics: string[];
}

export const STYLES: NicheStyle[] = [
  {
    id: 'explicador',
    name: 'Explicador animado',
    emoji: '🧪',
    description: 'Ciencia, historia y curiosidades explicadas con íconos, mapas y líneas de tiempo. Claro, rápido y educativo.',
    niches: ['ciencia', 'historia', 'curiosidades'],
    examples: ['Server History', 'Camba Explora', 'Pecas Explica'],
    palette: { bg1: '#0b1d3a', bg2: '#123a6b', primary: '#ffd23f', accent: '#3bceac', text: '#ffffff', muted: '#a9c1e6' },
    headingFont: 'Montserrat',
    bodyFont: 'Inter',
    uppercaseTitles: false,
    background: 'grid',
    captionStyle: 'pop',
    transition: 'slide',
    preferredBlocks: ['hook', 'fact', 'icons', 'timeline', 'location', 'counter', 'kinetic'],
    scriptGuide:
      'Tono curioso y cercano, como un profesor divertido. Gancho con pregunta sorprendente en los primeros 2 segundos. Explica una idea por escena con datos concretos y verificables. Cierra con un dato extra que invite a comentar.',
    voiceHints: ['narrador', 'documental', 'locutor', 'joven', 'claro'],
    sampleTopics: ['¿Por qué el cielo es azul?', 'La ciudad que desapareció en una noche', 'El animal que nunca muere'],
  },
  {
    id: 'finanzas',
    name: 'Finanzas y datos',
    emoji: '💰',
    description: 'Dinero, ahorro, inversión y jubilación con gráficos, contadores y comparaciones. Los nichos que más pagan por vista.',
    niches: ['finanzas personales', 'inversión', 'jubilación', 'negocios'],
    examples: ['Rentenklar', 'Sesgos Financieros', 'Ollie Finance'],
    palette: { bg1: '#06140f', bg2: '#0d2e22', primary: '#22e584', accent: '#f5c542', text: '#f4fff9', muted: '#8fbfa6' },
    headingFont: 'Montserrat',
    bodyFont: 'Inter',
    uppercaseTitles: true,
    background: 'grid',
    captionStyle: 'box',
    transition: 'wipe',
    preferredBlocks: ['hook', 'counter', 'bars', 'versus', 'list', 'fact'],
    scriptGuide:
      'Tono seguro y directo, sin promesas de riqueza fácil. Gancho con una cifra impactante. Usa números concretos, comparaciones y un consejo accionable. Nunca des asesoría personalizada; habla de conceptos generales.',
    voiceHints: ['serio', 'profesional', 'locutor', 'grave', 'noticias'],
    sampleTopics: ['La regla del 50/30/20', 'Cuánto tendrías si ahorras 1 dólar al día', 'El error que hace pobre a la clase media'],
  },
  {
    id: 'mentalidad',
    name: 'Mentalidad oscura',
    emoji: '🗿',
    description: 'Psicología, estoicismo y superación con tipografía cinética sobre fondo oscuro y citas potentes.',
    niches: ['psicología', 'estoicismo', 'superación', 'motivación'],
    examples: ['Duerme con Estoicismo', 'Quiet Dude Explains', 'Despertar Estoico'],
    palette: { bg1: '#050505', bg2: '#1a1a1a', primary: '#e8e3d9', accent: '#c9a227', text: '#f2efe8', muted: '#8a857b' },
    headingFont: 'Cinzel',
    bodyFont: 'Montserrat',
    uppercaseTitles: true,
    background: 'noise',
    captionStyle: 'karaoke',
    transition: 'fade',
    preferredBlocks: ['hook', 'kinetic', 'quote', 'list', 'kinetic'],
    scriptGuide:
      'Tono profundo, pausado y firme, segunda persona ("tú"). Gancho con una verdad incómoda. Frases cortas y contundentes. Puede citar filósofos reales (Marco Aurelio, Séneca, Epicteto) solo con citas auténticas. Cierre reflexivo.',
    voiceHints: ['grave', 'profunda', 'calmada', 'reflexiva', 'narrador'],
    sampleTopics: ['3 hábitos que te hacen débil', 'Lo que Marco Aurelio hacía cada mañana', 'Por qué nadie te respeta'],
  },
  {
    id: 'ranking',
    name: 'Top / Ranking / Quiz',
    emoji: '🏆',
    description: 'Listas, rankings y adivinanzas con cuenta regresiva, tarjetas numeradas y mucha energía.',
    niches: ['top 5', 'rankings', 'quiz', 'comparaciones'],
    examples: ['DetectiQuiz', 'Luna y los Países'],
    palette: { bg1: '#2b0a3d', bg2: '#5c1a7a', primary: '#ff3d7f', accent: '#ffe14d', text: '#ffffff', muted: '#d6b6ea' },
    headingFont: 'Bebas Neue',
    bodyFont: 'Montserrat',
    uppercaseTitles: true,
    background: 'rays',
    captionStyle: 'pop',
    transition: 'zoom',
    preferredBlocks: ['hook', 'counter', 'fact', 'versus', 'icons', 'list'],
    scriptGuide:
      'Tono enérgico y rápido. Gancho: "Top 5 …" o una pregunta reto ("¿Adivinas cuál es el #1?"). Cuenta regresiva del 5 al 1 con un dato sorprendente por puesto. El #1 debe ser el más impactante. Pide que comenten su respuesta.',
    voiceHints: ['energético', 'joven', 'entusiasta', 'locutor', 'dinámico'],
    sampleTopics: ['Top 5 países más pequeños del mundo', 'Adivina el animal por su sonido', 'Los 5 inventos más raros'],
  },
  {
    id: 'misterio',
    name: 'Misterios y leyendas',
    emoji: '👁️',
    description: 'Paranormal, leyendas urbanas y casos sin resolver con texturas oscuras y estilo de expediente secreto.',
    niches: ['misterio', 'paranormal', 'leyendas', 'casos sin resolver'],
    examples: ['HiddenGuy Explainer', 'Arándano 13'],
    palette: { bg1: '#07090d', bg2: '#1b0d10', primary: '#e63946', accent: '#f1faee', text: '#f1faee', muted: '#9a8f8f' },
    headingFont: 'Special Elite',
    bodyFont: 'Inter',
    uppercaseTitles: true,
    background: 'paper',
    captionStyle: 'karaoke',
    transition: 'fade',
    preferredBlocks: ['hook', 'fact', 'timeline', 'location', 'kinetic', 'quote'],
    scriptGuide:
      'Tono de suspenso, susurrado y misterioso. Gancho con un hecho inquietante. Presenta lo que se sabe, lo que no se explica y deja una pregunta abierta. No inventes hechos: si es leyenda, dilo como leyenda.',
    voiceHints: ['misterio', 'suspenso', 'grave', 'oscura', 'narrador', 'terror'],
    sampleTopics: ['El pueblo donde nadie puede dormir', 'La llamada que llegó 20 años tarde', 'El misterio del vuelo perdido'],
  },
  {
    id: 'tecnologia',
    name: 'Tecnología e IA',
    emoji: '🤖',
    description: 'IA, apps y futuro con estética futurista, interfaces y brillos neón.',
    niches: ['inteligencia artificial', 'tecnología', 'apps', 'futuro'],
    examples: ['Hola Futuro', 'Mati Tech'],
    palette: { bg1: '#03030f', bg2: '#0a0f2e', primary: '#00e5ff', accent: '#b026ff', text: '#e8f7ff', muted: '#7d8fb3' },
    headingFont: 'Orbitron',
    bodyFont: 'Space Grotesk',
    uppercaseTitles: true,
    background: 'stars',
    captionStyle: 'box',
    transition: 'slide',
    preferredBlocks: ['hook', 'icons', 'versus', 'counter', 'list', 'fact'],
    scriptGuide:
      'Tono moderno y emocionante sin exagerar. Gancho con algo que la audiencia no sabía que la tecnología ya puede hacer. Explica cómo funciona y por qué importa. Datos actuales y verificables; si no estás seguro de una cifra, no la uses.',
    voiceHints: ['moderno', 'joven', 'tecnología', 'claro', 'narrador'],
    sampleTopics: ['3 apps de IA que parecen ilegales', 'Así funciona ChatGPT en 30 segundos', 'El robot que ya trabaja en fábricas'],
  },
  {
    id: 'geopolitica',
    name: 'Geopolítica explicada',
    emoji: '🌎',
    description: 'Países, conflictos y noticias explicadas con mapas, banderas y líneas de tiempo.',
    niches: ['geopolítica', 'países', 'noticias explicadas', 'economía mundial'],
    examples: ['Vive Uruguay Hoy', 'Así Se Siente México'],
    palette: { bg1: '#0d1117', bg2: '#1f2a37', primary: '#f97316', accent: '#38bdf8', text: '#f8fafc', muted: '#94a3b8' },
    headingFont: 'Oswald',
    bodyFont: 'Inter',
    uppercaseTitles: true,
    background: 'gradient',
    captionStyle: 'box',
    transition: 'wipe',
    preferredBlocks: ['hook', 'location', 'timeline', 'counter', 'versus', 'bars'],
    scriptGuide:
      'Tono de periodista explicativo, neutral y claro. Gancho con la consecuencia que afecta al espectador. Contexto en una línea de tiempo breve, cifras clave y qué puede pasar después. Evita tomar partido político.',
    voiceHints: ['noticias', 'periodista', 'serio', 'locutor', 'profesional'],
    sampleTopics: ['Por qué Groenlandia vale tanto', 'El país que no tiene ejército', 'Qué pasaría si el canal de Panamá cerrara'],
  },
];

export const getStyle = (id: string): NicheStyle => STYLES.find((s) => s.id === id) ?? STYLES[0];
