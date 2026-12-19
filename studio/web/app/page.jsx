'use client';

import {useState} from 'react';
import Seoul from './Seoul';
import {scenes, shotRange} from './scenes.mjs';

const label = 'font-mono text-xs tracking-widest uppercase';

export default function Board() {
  const [index, setIndex] = useState(0);
  const [fps, setFps] = useState(24);
  const [durations, setDurations] = useState(scenes.map(s => s.seconds));
  const [first, last] = shotRange(durations, index, fps);
  const scene = scenes[index];
  return <main className="min-h-screen bg-paper text-ink">
    <div className="mx-auto max-w-6xl px-5 py-7 md:px-12 md:py-12">
      <header className="mb-8 flex items-center justify-between border-b border-ink/30 pb-4">
        <span className="font-semibold tracking-tight">Liz-AL / Studio</span>
        <span className={label}>Bảng phân cảnh</span>
      </header>
      <div className="flex flex-wrap items-end justify-between gap-5">
        <h1 className="font-serif text-4xl tracking-tight md:text-6xl">Seoul qua ô cửa</h1>
        <div className="flex items-center gap-5">
          <span className={label}>Tổng {durations.reduce((a,b) => a+b)} s</span>
          <select aria-label="Tốc độ khung hình" className="cursor-pointer border border-ink/40 p-2 font-mono text-sm"
              value={fps} onChange={e => setFps(Number(e.target.value))}>
            {[24, 30, 60].map(rate => <option key={rate} value={rate}>{rate} fps</option>)}
          </select>
        </div>
      </div>
      <div className="mt-7 grid gap-7 md:grid-cols-3">
        <div className="self-center md:col-span-2">
          <Seoul index={index}/>
          <div className="mt-2 flex justify-between font-mono text-xs">
            <span>SEOUL · {scene.time}</span>
            <output aria-label="Khoảng khung hình">Khung {first} – {last}</output>
          </div>
        </div>
        <article className="flex flex-col gap-4" aria-live="polite">
          <div className="flex items-center gap-3">
            {scene.sky.map(color => <span key={color} className="h-4 w-7" style={{backgroundColor:color}}/>)}
            <span className={label}>Cảnh 0{index+1}</span>
          </div>
          <h2 className="font-serif text-3xl">{scene.title}</h2>
          <p className="text-sm leading-6">{scene.caption}</p>
          <p className="text-sm leading-6"><strong>Âm thanh · </strong>{scene.sound}</p>
          <label className="mt-auto flex items-center gap-4 text-sm">
            Thời lượng
            <input className="min-w-12 flex-1 accent-ink" type="range" min="1" max="20"
              value={durations[index]}
              onChange={e => setDurations(durations.map((d,i) => i === index ? Number(e.target.value) : d))}/>
            <span className="font-mono">{durations[index]} s</span>
          </label>
        </article>
      </div>
      <nav aria-label="Chọn cảnh" className="mt-7 grid gap-2 sm:grid-cols-3">
        {scenes.map((s,i) => <button key={s.title} type="button" aria-pressed={i===index}
            onClick={() => setIndex(i)}
            className="flex cursor-pointer items-center justify-between border border-ink/30 px-4 py-4 text-left text-sm hover:border-ink aria-pressed:bg-ink aria-pressed:text-paper">
          <span>0{i+1} · {s.title}</span>
          <span className="font-mono text-xs">{durations[i]} s</span>
        </button>)}
      </nav>
    </div>
  </main>;
}
