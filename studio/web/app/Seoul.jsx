import {scenes} from './scenes.mjs';

// Fixed arithmetic patterns keep the server and browser illustrations identical.
function Skyline({night}) {
  return Array.from({length: 50}, (_, i) => {
    const height = 18 + (i * 31) % 47;
    const width = 14 + (i * 11) % 16;
    return <g key={i} transform={`translate(${19 * i} ${311 - height})`}>
      <rect width={width} height={height} fill={i % 3 === 0 ? '#272545' : '#383457'}/>
      <rect x="3" y="-5" width="6" height="6" fill="#383457"/>
      <rect width={width} height={height} fill="url(#lights)" opacity={night ? 1 : 0.35}/>
    </g>;
  });
}

export default function Seoul({index}) {
  const scene = scenes[index];
  return <svg className="block w-full" viewBox="0 0 940 440" role="img"
      aria-label={`Cảnh ${scene.title} trên sông Hàn, Seoul`}>
    <defs>
      <linearGradient id="sky" x2="0" y2="1">
        <stop stopColor={scene.sky[0]}/>
        <stop offset=".58" stopColor={scene.sky[1]}/>
        <stop offset="1" stopColor={scene.sky[2]}/>
      </linearGradient>
      <linearGradient id="water" x2="0" y2="1">
        <stop stopColor={scene.sky[1]}/>
        <stop offset="1" stopColor={scene.river}/>
      </linearGradient>
      <pattern id="lights" width="10" height="15" patternUnits="userSpaceOnUse">
        <path d="M1 3h2 M6 8h2 M1 12h2" stroke="#ffdf9a" strokeWidth="2"/>
      </pattern>
      <radialGradient id="glow">
        <stop stopColor="#ffd77f" stopOpacity=".7"/>
        <stop offset="1" stopColor="#ffe396" stopOpacity="0"/>
      </radialGradient>
    </defs>
    <rect width="940" height="312" fill="url(#sky)"/>
    {index > 0 && Array.from({length:84}, (_, i) =>
      <circle key={i} cx={(i*271)%940} cy={(i*i*123)%155} r={.5+i%2} fill="#fff" opacity=".55"/>)}
    <g transform={`translate(${[287, 267, 721][index]} ${[192, 246, 79][index]})`}>
      <circle r="130" fill="url(#glow)"/>
      <circle r={index === 2 ? 19 : 40} fill={scene.sun}/>
    </g>
    <g fill={scene.sky[2]} opacity=".32">
      <path d="M0 102L150 95l60 4 135-3-162 10H0 M400 148l148-7 105 1 72-5 215 11z"/>
      <path d="M28 178l115-10 75 6 182-6-103 13z M610 57l84-5 81-3 114 8z"/>
    </g>
    <path fill="#53476c" opacity=".55" d="M0 165L150 235 205 224 348 257 511 197 599 207 696 183 758 205 861 171 940 170V310H0Z"/>
    <path fill="#393055" d="M0 222Q127 244 188 254T408 240L570 179 602 174 665 189 800 230 940 201V302H0Z"/>
    <g fill="#29213c" transform="translate(595 178)">
      <path d="M-4 0L-2-76 2-76 5 0 M-9-75H9L12-85H-12Z"/>
      <path stroke="#29213c" strokeWidth="2" d="M0-82V-133"/>
      <path stroke="#ff8d75" strokeWidth="3" d="M-10-82H10M-8-77H8"/>
      <circle cy="-133" r="2.5" fill="#ffbea1"/>
    </g>
    <Skyline night={index > 0}/>
    <rect y="310" width="940" height="130" fill="url(#water)"/>
    {Array.from({length:140}, (_, i) => <rect key={i} x={(i*287)%936} y={312+(i*19)%126}
      width={4+(i*5)%35} height="1.5" opacity=".55" fill={i%3 ? scene.sky[2] : '#282346'}/>)}
    <g stroke="#15182e">
      <path fill="none" strokeWidth="5" d="M0 337Q95 282 190 337T380 337Q475 282 570 337T760 337Q855 282 950 337"/>
      <path strokeWidth="11" d="M0 337H940"/>
      {Array.from({length:10}, (_, i) => <g key={i} transform={`translate(${i * 95} 336)`}>
        <path strokeWidth="3" d="M0 0v-45h-10"/>
        <circle cx="-10" cy="-45" r="3" fill="#ffd694" stroke="none"/>
        <path strokeWidth="12" d="M0 0v26"/>
      </g>)}
    </g>
    <g fill="#101424">
      <path d="M0 400L940 381V440H0Z M0 376L940 357V364L0 383Z"/>
      <path d="M70 0H82V425H70Z M0 80H111V88H0Z M866 0H874V410H866Z"/>
      <path d="M0 50Q590 172 940 53 M0 66Q580 188 940 64 M0 27Q560 140 940 28"
        stroke="#101424" strokeWidth="2" fill="none"/>
    </g>
  </svg>;
}
