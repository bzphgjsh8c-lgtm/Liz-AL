"""After Rain • an original étude and Foley, synthesised entirely offline.

From the project root run bash studio/python.sh studio/rain/score.py.
Times are seconds from the first frame. Music in D flat, freely timed.
"""
from pathlib import Path

import numpy as np
from scipy import signal
import soundfile as sf

RATE = 48_000
LENGTH = 20 * RATE
TAU = 2*np.pi
OUT = Path(__file__).resolve().parents[2]/"out"/"rain"


def time(duration):
    return np.arange(round(duration*RATE))/RATE


def curve(t, *points):
    x, y = np.array(points).T
    return np.interp(t, x, y)


def band(data, low, high):
    sos = signal.butter(2, (low, high), 'bandpass', fs=RATE, output='sos')
    return signal.sosfilt(sos, data, axis=0)


def unit(data):
    return data / np.sqrt(np.mean(data**2))


def place(stem, when, sound, pan=0.):
    i = round(when*RATE)
    n = min(len(sound), len(stem)-i)
    stem[i:i+n, 0] += sound[:n]*np.sqrt(1-pan)
    stem[i:i+n, 1] += sound[:n]*np.sqrt(1+pan)


def pitch(note):
    return 440 * 2**((note-69)/12)


def piano(stem, rng, when, note, level):
    """Soft hammer, dispersive copper strings and a slowly beating sustain."""
    f = pitch(note)
    t = time(min(5., 20-when))
    b = .00016 + .00025*(f/710)**2
    pan = (note-61)*.012
    tone = np.zeros(len(t))
    for k, amp in enumerate([1., .56, .32, .18, .13, .082, .04, .028, .02, .01], 1):
        partial = f*k*np.sqrt((1+b*k*k)/(1+b))
        phase = TAU*partial*t
        velocity = (.67 + .33*level)**((k-1)*.67)
        amp *= velocity * np.exp(-partial/6500) * (1 + .74*np.exp(-t*13)*(k-1)/k)
        decay = (.53+.78*(f/500)**.74)*k**.99
        decay_env = .57*np.exp(-decay*t) + .43*np.exp(-.56*decay*t)
        # Slight initial pitch fall and a second, quieter string.
        phi = phase + .14*k*(1-np.exp(-36*t))
        tone += amp * decay_env * (.58*np.sin(phi) + .42*np.sin(phi*1.00096))
    tone *= (1-np.exp(-t*210)) * np.minimum(1.,(t[-1]-t)*6)
    strike = unit(band(rng.normal(size=len(t)), 180, 1700))
    tone += .09*strike*(1-np.exp(-600*t))*np.exp(-42*t)
    place(stem, when, tone * level, pan)


def hall(stem, rng, duration):
    """Diffuse stereo field. Early reflections anchor the instrument."""
    result = np.zeros_like(stem)
    t = time(duration)
    for ch in range(2):
        ir = band(rng.normal(size=len(t)), 140, 4500)
        ir *= np.exp(-7*t/duration)*(1-np.exp(-35*t))
        ir[:900] = 0.
        ir /= np.linalg.norm(ir)
        for delay, amp in ((.021, .22), (.045, -.19), (.067, .15), (.091, .10)):
            ir[round((delay + rng.uniform(-.003, .003))*RATE)] += amp
        source = stem[:,ch]*.82 + stem[:,1-ch]*.18
        result[:,ch] = signal.oaconvolve(source, ir)[:len(stem)]
    return result


def music():
    rng = np.random.default_rng(124)
    keys = np.zeros((LENGTH, 2))
    bed = np.zeros_like(keys)
    # Left-hand broken voicings followed by the answer to each phrase.
    events = [
        (.18,42,.50), (.32,49,.35), (.45,53,.24), (.53,58,.20),
        (.75,73,.67), (1.67,72,.40), (2.30,68,.46), (3.17,70,.54),
        (4.15,39,.44), (4.38,46,.33), (4.68,54,.27), (4.86,61,.26),
        (5.26,77,.55), (6.22,75,.46), (7.25,70,.46),
        (8.02,44,.41), (8.20,51,.26), (8.40,58,.21),
        (8.72,66,.38), (9.42,65,.35), (10.04,63,.31),
        (13.96,70,.24), (14.26,72,.22),
        (15.88,37,.63), (15.98,44,.42), (16.11,53,.30), (16.23,60,.28),
        (16.31,65,.26), (16.39,68,.23), (16.50,77,.68),
        (17.20,75,.42), (17.83,73,.62), (18.13,68,.21),
    ]
    for when, note, amp in events:
        piano(keys, rng, when, note, amp)
    # A soft string choir carries the silence between the two lines.
    for start, stop, notes in [
        (0, 4.96, (49,53,58,61)), (3.28, 8.90, (46,54,61,65)),
        (7.54, 12.24, (44,51,58,63)), (10.8, 16.92, (51,56,60,63)),
        (15.18, 20., (49,56,60,65,68)),
    ]:
        u = time(stop-start)
        env = np.sin(np.pi*u/(stop-start))**1.65
        for key in notes:
            for pan in (-.72, .72):
                phase = (TAU*pitch(key)*u*rng.uniform(.997,1.003) + rng.uniform(0,TAU)
                         + .24*np.sin(u*rng.uniform(2,5)))
                wave = np.sin(phase)+.27*np.sin(2*phase)+.09*np.sin(3*phase)
                place(bed,start,.039*env*wave,pan)
    t = time(20)
    duck = curve(t,(0,1),(9.7,1),(11.2,.60),(13.85,.42),(15.13,.53),(15.94,1))
    return (keys + .48*hall(keys,rng,2.56) + bed + .47*hall(bed,rng,3.3))*duck[:,None]


def street():
    rng = np.random.default_rng(711)
    t = time(20)
    ambient = np.zeros((LENGTH,2))
    near = np.zeros_like(ambient)
    for ch in range(2):
        noise = rng.normal(size=LENGTH)
        air = unit(band(noise,240,880))*.021 + unit(band(noise,920,5800))*.013
        wet = curve(t,(0,1),(3.94,.62),(4.28,.49),(7.1,.41),(9.9,.07),(10.6,0))
        ambient[:,ch] += air*wet*(1+.13*np.sin(2.7*t+ch))
        ambient[:,ch] += .011*unit(band(noise,85,430))
    # Distant tyres, passing left to right on the wet street.
    for when, duration, gain in [(0,4.05,.042),(7.2,3.3,.019),(15.7,4.3,.022)]:
        u = time(duration)
        noise = rng.normal(size=len(u))
        v = unit(band(noise,90,340)) + .53*unit(band(noise,500,3400))
        for pan in (-.68,.68):
            x = np.clip(u/duration-.14*pan,0,1)
            place(ambient,when,v*gain*np.sin(np.pi*x)**3,pan)
    # Last taps on the transparent canopy thin out as the camera approaches.
    for start in rng.uniform(.02,9.64,513):
        if rng.random() > (1-start/10)**.64:
            continue
        u = time(.084)
        f = rng.uniform(450,2600)
        size = rng.uniform(.004,.059)
        tap = (np.sin(TAU*f*u) + .57*unit(band(rng.normal(size=len(u)),1300,8300)))
        tap *= np.exp(-u*rng.uniform(92,173))*(1-np.exp(-1700*u))
        place(near,start,tap*size,rng.uniform(-.98,.98))
    # Two different strides, heel then toe and a short watery sole scuff.
    for offset,pan,f in ((.0,-.26,123),(.145,.29,165)):
        for i in range(13):
            start = 2.59 + offset + i*(.595 if offset else .618) + rng.normal(0,.019)
            gain = np.interp(start,[2.5,4.6,6.6,8,10],[.12,.9,1,.62,.09])
            u = time(.29)
            heel = np.sin(TAU*(f*u - .5*150*u*u))*.61
            heel += .38*unit(band(rng.normal(size=len(u)),90,650))
            heel *= (1-np.exp(-u*550))*np.exp(-u*33)
            scuff = unit(band(rng.normal(size=len(u)),750,5200))*np.exp(-((u-.068)/.039)**2)
            place(near,start,(heel + .10*scuff)*gain*rng.uniform(.14,.21),pan)
    for start, pan, hz, volume in [(10.65,.18,1850,.075),(11.15,-.14,807,.137),(11.192,.04,2220,.042)]:
        u = time(.35)
        bubble = np.sin(TAU*hz*(u + 1.26*u*u))*(1-np.exp(-u*860))*np.exp(-u*50)
        splash = unit(band(rng.normal(size=len(u)),950,8600))*np.exp(-((u-.012)/.009)**2)
        place(near,start,(bubble + .39*splash)*volume,pan)
    # A distant breeze and the slight rub of damp fabric during the pause.
    for start, pan in [(12.28, -.68),(14.39,.49)]:
        u = time(.52)
        wind = unit(band(rng.normal(size=len(u)), 310, 2020))
        place(near, start, wind*.008*np.sin(4.8*u)**4*np.exp(-6*u), pan)
    return ambient + near + .31*hall(near,rng,.96)


def render():
    t = time(20)
    master = .46*music() + street()
    master = band(master,31,17100)
    env = curve(t,(0,0),(.16,1),(18.45,1),(19.97,0))
    master *= (.5 - .5*np.cos(np.pi*env[:,None]))
    master = np.tanh(master*1.37)
    master *= .515/np.max(np.abs(master))
    OUT.mkdir(parents=True,exist_ok=True)
    sf.write(OUT/'score.wav',master,RATE,subtype='PCM_24')
    y, rate = sf.read(OUT/'score.wav')
    assert y.shape==(960000,2) and rate==RATE and np.isfinite(y).all()
    assert np.max(np.abs(y))<.8 and np.max(np.abs(y[-1000:]))==0
    rms = np.sqrt((y**2).mean())
    mono = np.sqrt((y.mean(axis=1)**2).mean())
    assert mono/rms > .7
    print(f"20 s stereo • peak {20*np.log10(abs(y).max()):.2f} dBFS • RMS {20*np.log10(rms):.2f} dBFS • mono {20*np.log10(mono/rms):.2f} dB")


if __name__ == '__main__':
    render()
