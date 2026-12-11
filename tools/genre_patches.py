"""Animate factory banks 2-4 (Industrial, Ambient, Techno/Trance).

Bank 1 remains in factory_patches.py. Every patch is built from the shared song
plan in genre_songs.py, so matching bank/patch positions share key, tempo,
harmony and motifs with Void Seed, FMMI and MonoMI. Animate is the fullest
instrument: each patch arranges two or three parts on separate lanes (bass,
chord voicings, arpeggio, lead) through one four-wave vector sound, with
accents, gate lengths and per-bar filter locks that shape the eight bars.
A step lasts one sixteenth at most, so sustained parts use quick attacks and long
releases rather than slow swells.
"""
import genre_songs as G

LP24, LP12, HP, BP, MOOG = range(5)
SINE, TRI, SQUARE, SAW, SH = range(5)
SRC, COARSE, FINE, LEVEL, PAN, WTAMT, WTSHAPE, WTRATE, WTSYNC, WTDIV, START, LSTART, LEND, FTYPE, CUT, RES, A, D, S, R = range(20)


def A(name, waves, parts, ftype=LP24, cut=.5, res=.3, adsr=(.002, .3, .5, .3), vec=(SINE, .2, .3, TRI, .13, .2),
      fx=None, coarse=(0, 0, 0, 0), spread=.01, pan=.2, level=.95, sweep=None, wt=(.06, .15)):
    return dict(name=name, waves=waves, parts=parts, ftype=ftype, cut=cut, res=res, adsr=adsr, vec=vec,
                fx=fx or {}, coarse=coarse, spread=spread, pan=pan, level=level, sweep=sweep, wt=wt)


# parts: (role, octave[, voices]); sweep: (start cutoff, end cutoff) locked per bar on the first lane
D = [
 # ---- Industrial (E minor) ----
 A('IRON CHOIR', ['VOICE2 C3', 'GROWL 008', 'VIRUS 012', 'SAW C3'], [('lead', 4), ('arp', 3)], MOOG, .61, .45,
   (0.004, 0.35, 0.4, 0.25), (SINE, .22, .55, TRI, .09, .4), dict(dist=26, chorus=14, delay=22, reverb=24, level=127),
   sweep=(.51, .81)),
 A('RIVET BRASS', ['SAW C3', 'CLAV2', 'DIGI5', 'SQUARE C5'], [('bass', 2), ('comp', 4, 2)], MOOG, .65, .38,
   (0.001, 0.14, 0.2, 0.08), (SQUARE, .0, .0, SINE, .25, .3), dict(dist=30, delay=14, reverb=8, level=127), level=.67),
 A('CONVEYOR VOX', ['VOICE1', 'VIRUS 101', 'SYNWAVE6', 'VOX C5'], [('lead', 4), ('bass', 2)], LP24, .38, .5,
   (0.01, 0.5, 0.5, 0.4), (SINE, .11, .6, SINE, .07, .5), dict(dist=12, chorus=26, delay=30, reverb=40, level=104), level=.82),
 A('ACID GLASS', ['DIGI2', 'GROWL 005', 'BELL2', 'SYNWAVE4'], [('arp', 4), ('comp', 3, 2)], LP12, .6, .5,
   (0.001, 0.12, 0.1, 0.1), (SH, 2.3, .6, SINE, .4, .3), dict(dist=24, delay=34, reverb=18, level=127),
   sweep=(.57, .95), level=.52),
 A('EXHAUST WALL', ['GROWL 010', 'VIRUS 045', 'SAW C3', 'GROWL 008'], [('comp', 3, 3), ('bass', 2)], MOOG, .40, .4,
   (0.003, 0.25, 0.55, 0.15), (TRI, .5, .5, SINE, .17, .4), dict(dist=44, delay=0, reverb=26, level=123), level=.48),
 A('COLD ORGAN', ['ORGAN5', 'ORGAN2', 'DIGI3', 'SINE C5'], [('comp', 4, 3), ('arp', 3)], LP12, .62, .25,
   (0.002, 0.3, 0.55, 0.12), (SINE, 6.0, .12, TRI, .1, .3), dict(dist=14, chorus=40, delay=18, reverb=20, level=124), level=.47),
 A('ARC STRINGS', ['VIRUS 150', 'SAW C5', 'GUITAR2', '5THWAVE3'], [('comp', 4, 3), ('lead', 5)], LP24, .68, .3,
   (0.001, 0.16, 0.2, 0.14), (SQUARE, 4.0, .4, SINE, .3, .3), dict(dist=28, delay=28, reverb=16, level=121), level=.52),
 A('COIL MONK', ['VOICE3', 'VOICE2 C3', 'ENDLESS', 'GROWL 010'], [('lead', 4), ('comp', 3, 2)], LP24, .4, .35,
   (0.03, 1.2, 0.7, 2.5), (SINE, .08, .7, TRI, .05, .5), dict(dist=10, chorus=30, delay=18, reverb=56, level=104)),
 A('STATIC PRESS', ['SYNBASS5', 'GROWL 005', 'DIGI2', 'SAW C3'], [('bass', 2), ('comp', 4, 2)], MOOG, .63, .5,
   (0.001, 0.12, 0.3, 0.06), (SAW, 1.9, .4, SINE, .2, .3), dict(dist=36, delay=10, reverb=10, level=127),
   sweep=(.53, .93)),
 A('CLOUD RIVET', ['BELL4', 'DIGI5', 'CLAV1', 'SYNSINE6'], [('lead', 5), ('bass', 2)], LP12, .74, .2,
   (0.001, 0.4, 0.15, 0.35), (SINE, .3, .4, SH, 1.2, .3), dict(dist=8, delay=40, reverb=24, level=115), level=.64),
 A('SLAG CHOIR', ['VOICE1', 'VOICE3', 'VOX C5', 'GROWL 008'], [('comp', 3, 3), ('bass', 2)], LP24, .36, .3,
   (0.03, 1.4, 0.8, 2.5), (SINE, .06, .7, TRI, .04, .6), dict(dist=16, chorus=24, delay=10, reverb=80, level=104), level=.74),
 A('LEAK SIREN', ['DIGI3', 'VIRUS 101', 'NOISE', 'SYNWAVE6'], [('lead', 4), ('arp', 3)], BP, .74, .5,
   (0.01, 0.4, 0.6, 0.3), (SH, 4.0, .35, SINE, .1, .5), dict(dist=14, delay=36, reverb=30, level=127),
   sweep=(.59, .95)),
 A('RELAY PIANO', ['E.PIANO3', 'CLAV2', 'DIGI2', 'BELL2'], [('comp', 4, 2), ('arp', 4), ('bass', 2)], LP12, .66, .2,
   (0.001, 0.5, 0.2, 0.3), (SINE, 4.8, .1, TRI, .2, .3), dict(dist=12, chorus=20, delay=26, reverb=20, level=127), level=.41),
 A('DUST ENGINE', ['GROWL 010', 'SYNBASS2', 'VIRUS 012', 'SQUARE C5'], [('bass', 2), ('lead', 4)], MOOG, .66, .45,
   (0.002, 0.22, 0.4, 0.12), (TRI, .6, .45, SINE, .25, .35), dict(dist=30, delay=20, reverb=18, level=127),
   sweep=(.56, .88)),
 A('BURNT DIGI', ['DIGI5', 'DIGI2', 'BELL4', 'SAW C5'], [('arp', 4), ('comp', 4, 2)], LP12, .78, .35,
   (0.001, 0.18, 0.1, 0.18), (SH, 3.2, .7, SQUARE, .8, .4), dict(dist=26, delay=34, reverb=22, level=127), level=.47),
 A('SHIFT ANTHEM', ['VIRUS 012', 'SAW C5', 'VIRUS 045', '5THWAVE1'], [('comp', 4, 3), ('lead', 5), ('bass', 2)], LP24, .6, .28,
   (0.003, 0.3, 0.55, 0.25), (SINE, .2, .4, TRI, .14, .3), dict(dist=18, chorus=24, delay=26, reverb=32, level=104)),
 # ---- Ambient (D dorian) ----
 A('MIST VEIL', ['SYNSINE3', 'VOICE1', 'E.PIANO2', 'SYNWAVE2'], [('comp', 4, 3), ('lead', 5)], LP12, .55, .12,
   (0.05, 2.4, 0.8, 4), (SINE, .05, .8, TRI, .03, .6), dict(chorus=44, delay=28, reverb=96, level=104), pan=.4, level=.78),
 A('GLASS STARS', ['BELL1', 'BELL3', 'SYNSINE4', 'ENDLESS'], [('lead', 5), ('arp', 4)], LP12, .8, .08,
   (0.002, 2.2, 0.2, 3.2), (SINE, .12, .5, SH, .4, .3), dict(chorus=30, delay=46, reverb=100, level=104), pan=.45),
 A('TIDE BLOOM', ['VIRUS 150', 'SYNWAVE1', 'VOICE4', 'SYNSINE1'], [('arp', 4), ('bass', 2)], LP24, .5, .14,
   (0.03, 1.8, 0.6, 2.6), (SINE, .07, .7, SINE, .045, .6), dict(chorus=40, delay=32, reverb=90, level=104), level=.63),
 A('REED HALL', ['VOICE3', 'ORGAN1', 'SYNWAVE2', 'VOICE2 C3'], [('comp', 3, 3), ('lead', 4)], BP, .55, .2,
   (0.05, 3, 0.85, 5), (TRI, .04, .7, SINE, .06, .5), dict(chorus=50, delay=12, reverb=104, level=127), pan=.35, level=.61),
 A('ECLIPSE KEYS', ['E.PIANO2', 'E.PIANO1', 'SYNSINE3', 'VOICE1'], [('comp', 4, 3), ('bass', 2)], LP12, .5, .1,
   (0.01, 2.6, 0.3, 3), (SINE, 4.2, .12, TRI, .05, .5), dict(chorus=52, delay=24, reverb=86, level=104), level=.55),
 A('PAPER CLOUDS', ['SYNWAVE6', 'VOICE2', 'SYNSINE6', 'VIRUS 060'], [('comp', 4, 3), ('arp', 5)], LP24, .6, .1,
   (0.05, 3, 0.8, 4.5), (SINE, .03, .9, TRI, .05, .7), dict(chorus=56, delay=30, reverb=110, level=104), pan=.45, level=.61),
 A('ORBIT HARP', ['GUITAR1', 'BELL1', 'SYNSINE1', 'E.PIANO2'], [('arp', 4), ('lead', 5)], LP12, .7, .08,
   (0.001, 1.4, 0.1, 2.2), (SINE, .09, .4, SINE, .06, .3), dict(chorus=30, delay=40, reverb=92, level=104), level=.63),
 A('HORIZON PAD', ['VIRUS 177', 'SYNWAVE2', 'VIRUS 060', 'VIRUS 150'], [('comp', 3, 3), ('bass', 2)], LP24, .48, .16,
   (0.05, 3.6, 0.9, 6), (SINE, .025, .9, SINE, .04, .8), dict(chorus=48, delay=10, reverb=116, level=104), pan=.4, level=.52),
 A('CANOPY DEW', ['BELL3', 'DIGI3', 'SYNSINE3', 'BELL1'], [('arp', 5), ('comp', 4, 2)], LP12, .78, .06,
   (0.001, 1.6, 0.15, 2.4), (SH, .8, .4, SINE, .1, .4), dict(chorus=40, delay=50, reverb=96, level=104), pan=.45),
 A('CHORALE AIR', ['VOICE1', 'VOICE3', 'VOX C5', 'VOICE4'], [('comp', 4, 3), ('bass', 3)], LP12, .52, .14,
   (0.05, 3, 0.88, 5), (SINE, .05, .8, TRI, .035, .6), dict(chorus=40, delay=8, reverb=118, level=104), pan=.35, level=.75),
 A('MOON GLASS', ['ENDLESS', 'SYNSINE4', 'BELL3', 'SYNWAVE1'], [('lead', 5), ('comp', 4, 2)], LP12, .62, .1,
   (0.03, 2, 0.5, 3.6), (SINE, .06, .7, SINE, .09, .5), dict(chorus=36, delay=44, reverb=104, level=104), level=.42),
 A('SILK STRINGS', ['VIRUS 060', 'SYNWAVE4', 'VIRUS 177', 'E.PIANO3'], [('comp', 4, 3), ('bass', 2)], LP24, .5, .14,
   (0.03, 2.4, 0.8, 3.6), (TRI, .06, .6, SINE, .04, .6), dict(chorus=50, delay=18, reverb=96, level=104), pan=.4),
 A('RAIN MARIMBA', ['SYNSINE1', 'BELL4', 'E.PIANO1', 'SYNSINE6'], [('lead', 5), ('arp', 4)], LP12, .72, .06,
   (0.001, 1, 0.05, 1.8), (SINE, .1, .4, SH, .5, .3), dict(chorus=24, delay=46, reverb=94, level=121), level=.49),
 A('AURORA SILK', ['SYNWAVE2', 'VIRUS 150', 'BELL1', 'VOICE2'], [('arp', 4), ('comp', 3, 3)], LP24, .58, .12,
   (0.03, 2.4, 0.7, 3.6), (SINE, .04, .85, TRI, .07, .6), dict(chorus=56, delay=34, reverb=108, level=104), pan=.45, level=.82),
 A('DEEP GARDEN', ['VIRUS 177', 'VOICE4', 'SYNSINE3', 'ENDLESS'], [('comp', 3, 3), ('lead', 4)], LP24, .48, .18,
   (0.05, 4, 0.9, 7), (SINE, .02, .9, SINE, .03, .8), dict(chorus=40, delay=6, reverb=120, level=120), pan=.35, level=.50),
 A('LAST LIGHT', ['E.PIANO2', 'BELL1', 'SYNWAVE6', 'VOICE1'], [('comp', 4, 3), ('lead', 5)], LP12, .58, .1,
   (0.02, 2.6, 0.4, 3.8), (SINE, .05, .6, TRI, .035, .5), dict(chorus=46, delay=30, reverb=104, level=104), level=.78),
 # ---- Techno/Trance (A minor) ----
 A('NEON TRANCE', ['VIRUS 012', 'VIRUS 045', 'SAW C5', 'VIRUS 101'], [('arp', 4), ('bass', 2)], LP24, .60, .38,
   (0.001, 0.18, 0.2, 0.12), (TRI, .18, .5, SINE, .12, .3), dict(dist=6, chorus=20, delay=34, reverb=24, level=127),
   sweep=(.46, .82), level=.48),
 A('ACID PRISM', ['SYNBASS2', 'SAW C3', 'SQUARE C5', 'SYNBASS5'], [('bass', 2), ('comp', 4, 2)], MOOG, .60, .6,
   (0.001, 0.14, 0.1, 0.06), (SAW, .5, .3, SINE, .2, .2), dict(dist=32, delay=26, reverb=10, level=127), sweep=(.47, .87)),
 A('SUBWAY GATE', ['5THWAVE1', '5THWAVE3', 'SYNWAVE6', 'SAW C3'], [('comp', 4, 2), ('bass', 2)], LP24, .64, .3,
   (0.001, 0.12, 0.4, 0.06), (SQUARE, 0, 0, SINE, .3, .3), dict(dist=12, delay=30, reverb=16, level=127), level=.61),
 A('ORBITAL SEQ', ['GUITAR1', 'SYNBASS5', 'BASS1', 'SAW C3'], [('bass', 2), ('arp', 4)], LP24, .38, .52,
   (0.001, 0.2, 0.1, 0.14), (TRI, .1, .3, SINE, .07, .3), dict(delay=44, reverb=28, level=116), sweep=(.30, .74), level=.63),
 A('PLASMA SAWS', ['SAW C5', 'VIRUS 012', 'VIRUS 177', '5THWAVE1'], [('comp', 4, 3), ('lead', 5)], LP24, .75, .22,
   (0.006, 0.4, 0.7, 0.4), (SINE, .2, .4, TRI, .15, .4), dict(chorus=40, delay=30, reverb=40, level=118), pan=.35, level=.57),
 A('LIQUID PLUCK', ['GUITAR2', 'DIGI2', 'VIRUS 060', 'SYNSINE1'], [('arp', 4), ('bass', 2)], LP12, .67, .26,
   (0.001, 0.2, 0.05, 0.2), (SINE, .3, .4, SH, .9, .3), dict(chorus=24, delay=36, reverb=26, level=127), level=.50),
 A('HYPER STACK', ['VIRUS 045', 'SAW C5', 'VIRUS 101', 'VIRUS 177'], [('comp', 4, 3), ('lead', 5)], LP24, .80, .26,
   (0.001, 0.14, 0.5, 0.1), (SINE, .25, .35, TRI, .2, .3), dict(chorus=30, delay=28, reverb=30, level=127), pan=.3,
   sweep=(.64, .95), level=.57),
 A('CHROME KEYS', ['DIGI5', 'BELL2', 'VIRUS 101', 'SQUARE C5'], [('arp', 4), ('lead', 5)], LP12, .75, .2,
   (0.001, 0.14, 0.1, 0.12), (SQUARE, 0, 0, SINE, .5, .3), dict(delay=40, reverb=22, level=118), level=.57),
 A('DUB LANTERN', ['DIGI3', 'GUITAR1', 'VIRUS 060', 'SYNWAVE4'], [('comp', 4, 3), ('bass', 2)], LP24, .45, .4,
   (0.002, 0.45, 0.2, 0.5), (SINE, .12, .35, TRI, .08, .3), dict(chorus=20, delay=62, reverb=40, level=111), level=.86),
 A('ION GATE', ['VIRUS 177', '5THWAVE3', 'SYNWAVE6', 'VIRUS 012'], [('comp', 4, 3), ('bass', 2)], LP24, .64, .3,
   (0.001, 0.1, 0.6, 0.06), (SINE, .2, .4, TRI, .1, .3), dict(chorus=34, delay=30, reverb=30, level=127), sweep=(.48, .84), level=.42),
 A('MIRAGE BELLS', ['BELL4', 'BELL2', 'DIGI5', 'SYNSINE1'], [('lead', 5), ('arp', 4)], LP12, .79, .14,
   (0.001, 0.6, 0.1, 0.6), (SH, 1.5, .5, SINE, .2, .3), dict(chorus=20, delay=50, reverb=36, level=112), level=.70),
 A('SKYLINE LEAD', ['VIRUS 012', 'SAW C5', 'VIRUS 045', '5THWAVE1'], [('lead', 5), ('arp', 4), ('bass', 2)], LP24, .7, .24,
   (0.002, 0.3, 0.6, 0.2), (SINE, .3, .35, TRI, .2, .3), dict(chorus=30, delay=34, reverb=34, level=104)),
 A('LOW FREQ', ['SINE C3', 'SYNBASS2', 'DIGI3', 'SYNSINE6'], [('bass', 1), ('comp', 4, 2)], LP24, .46, .2,
   (0.004, 0.5, 0.5, 0.3), (SINE, .1, .3, SINE, .05, .3), dict(delay=24, reverb=20, level=127), level=.53),
 A('PHASE PRISM', ['VIRUS 101', 'DIGI2', 'BELL2', 'SAW C5'], [('arp', 4), ('lead', 5)], BP, .77, .4,
   (0.001, 0.18, 0.1, 0.16), (TRI, .37, .5, SINE, .27, .4), dict(chorus=24, delay=36, reverb=26, level=127), sweep=(.59, .95)),
 A('SUNRISE PADS', ['VIRUS 150', 'SAW C5', 'BELL1', 'VIRUS 177'], [('comp', 4, 3), ('lead', 5)], LP24, .6, .16,
   (0.03, 1.2, 0.8, 2.5), (SINE, .08, .6, TRI, .05, .5), dict(chorus=50, delay=28, reverb=60, level=104), pan=.35),
 A('FINAL ASCENT', ['VIRUS 012', 'VIRUS 045', 'SAW C5', 'BELL4'], [('arp', 4), ('lead', 5), ('bass', 2)], LP24, .66, .28,
   (0.002, 0.25, 0.4, 0.25), (SINE, .2, .4, TRI, .14, .3), dict(chorus=34, delay=34, reverb=40, level=115), sweep=(.54, .88), level=.64),
]


def genre_patches(Patch):
    assert len(D) == 48 and len({d['name'] for d in D}) == 48
    result = []
    for i, d in enumerate(D):
        genre, slot = divmod(i, 16)
        song = G.SONGS[genre][slot]
        p = Patch(d['name'], d['waves'], G.TEMPOS[genre][slot], 4, 128)
        a, dd, s, r = d['adsr']
        p.all(LEVEL=d['level'], FTYPE=d['ftype'], CUT=d['cut'], RES=d['res'], A=a, D=dd, S=s, R=r,
              WTAMT=d['wt'][0], WTRATE=d['wt'][1], WTSHAPE=0)
        for k in range(4):
            p.slot(k, PAN=round((k - 1.5) * d['pan'] / 1.5, 3), FINE=round((k - 1.5) * d['spread'], 4),
                   COARSE=d['coarse'][k])
        sx, rx, ax, sy, ry, ay = d['vec']
        if rx:
            p.vector(0, position=.5, shape=sx, rate=rx, amount=ax)
        else:
            p.vector(0, position=.35)
        p.vector(1, position=.5, shape=sy, rate=ry, amount=ay)
        p.fx(**d['fx'])
        lane = 0
        for part in d['parts']:
            role, octave = part[0], part[1]
            if role == 'comp':
                ks = (0, 2, 4) if part[2] == 3 else (2, 6)
                for step, root, accent, hold in G.events(genre, song, 'comp', octave):
                    for j, k in enumerate(ks):
                        gate = 100 if hold else (80 if accent else 45)
                        p.note(lane + j, step, G.degree_note(genre, root + k, octave),
                               vel=104 - 6 * j if accent else 70, gate=gate)
                for j in range(len(ks)):
                    p.level(lane + j, .8 if len(ks) == 3 else .9)
                lane += len(ks)
                continue
            for step, note, accent, hold in G.events(genre, song, role, octave):
                if role == 'bass':
                    vel, gate = (112 if step % 4 == 0 else 96, 62) if accent else (62, 34)
                    if hold:
                        gate = 100
                elif role == 'arp':
                    vel, gate = (100 if accent else 78), (100 if hold else 46)
                else:
                    vel, gate = (108 if accent else 92), (100 if hold else 86)
                p.note(lane, step, note, vel=vel, gate=gate)
            p.level(lane, {'bass': 1.0, 'arp': .85, 'lead': .9}[role])
            lane += 1
        if d['sweep']:
            lo, hi = d['sweep']
            for bar in range(8):
                first = [st for (ln, st) in p.steps if ln == 0 and bar * 16 <= st < bar * 16 + 16]
                if not first:
                    continue
                value = round(lo + (hi - lo) * (bar / 7) ** 1.3, 3)
                for k in range(4):
                    p.lock(0, min(first), k, CUT, value)
        result.append(p)
    return result
