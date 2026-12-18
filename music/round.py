"""A three-voice round, and a checker for it.

A round is one tune sung by several voices that enter one after another.
So every section of the tune has to sound right against every other
section played at the same time. This script stacks the sections, checks
the harmony at every eighth note, and writes a small MIDI file.
"""
import itertools, struct, sys

# Pitch names -> MIDI numbers. Key of G major.
NAMES = {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}
def midi(n):
    letter, rest = n[0], n[1:]
    acc = 0
    while rest and rest[0] in '#b':
        acc += 1 if rest[0] == '#' else -1
        rest = rest[1:]
    return 12 * (int(rest) + 1) + NAMES[letter] + acc

# One chord per bar (pitch classes). The tune loops, so bar 4 leads back to bar 1.
CHORDS = [
    ('G',  {7, 11, 2}),
    ('Em', {4, 7, 11}),
    ('C',  {0, 4, 7}),
    ('D',  {2, 6, 9}),
]

# Each section is four bars of (note, length in eighths). 8 eighths per bar.
SECTIONS = {
'A': [('B4', 4), ('D5', 4),
      ('E5', 4), ('G4', 4),
      ('C5', 4), ('E5', 4),
      ('D5', 6), ('A4', 2)],
'B': [('G4', 2), ('A4', 2), ('B4', 2), ('G4', 2),
      ('E4', 2), ('F#4', 2), ('G4', 2), ('B4', 2),
      ('C5', 2), ('G4', 2), ('E4', 2), ('G4', 2),
      ('D4', 4), ('F#4', 2), ('A4', 2)],
'C': [('D5', 1), ('C5', 1), ('B4', 1), ('A4', 1), ('G4', 2), ('D5', 2),
      ('G5', 1), ('F#5', 1), ('E5', 2), ('B4', 2), ('E5', 2),
      ('E5', 1), ('D5', 1), ('C5', 2), ('G4', 2), ('G5', 2),
      ('F#5', 2), ('E5', 1), ('F#5', 1), ('A5', 2), ('D5', 2)],
}

BAR = 8
LEN = 4 * BAR

def timeline(sec):
    """For each eighth: (midi pitch, onset?, index of note)."""
    out, i = [], 0
    for k, (n, d) in enumerate(sec):
        for j in range(d):
            out.append((midi(n), j == 0, k))
    assert len(out) == LEN, (len(out), sec)
    return out

def nonchord_ok(sec_notes, k, t):
    """A note outside the chord must be on a weak eighth and move by step
    in and out (passing or neighbour note). The tune wraps round."""
    if t % 4 == 0:                    # beats 1 and 3 are strong
        return False
    p = midi(sec_notes[k][0])
    prev = midi(sec_notes[k - 1][0])
    nxt = midi(sec_notes[(k + 1) % len(sec_notes)][0])
    return 1 <= abs(p - prev) <= 2 and 1 <= abs(p - nxt) <= 2

problems = []
tl = {s: timeline(v) for s, v in SECTIONS.items()}

# 1. Each section against the chords.
for s, v in SECTIONS.items():
    for t in range(LEN):
        p, onset, k = tl[s][t]
        name, pcs = CHORDS[t // BAR]
        if onset and p % 12 not in pcs and not nonchord_ok(v, k, t):
            problems.append(f'{s}: {v[k][0]} at bar {t//BAR+1} eighth {t%BAR+1} is not in {name} and not a passing/neighbour note')

# 2. Sounding together: dissonances between two voices that are both chord tones can't
#    happen; check the ones involving non-chord tones are brief (not both non-chord).
for t in range(LEN):
    name, pcs = CHORDS[t // BAR]
    off = [s for s in tl if tl[s][t][0] % 12 not in pcs]
    if len(off) > 1:
        ps = {tl[s][t][0] % 12 for s in off}
        if len(ps) > 1:
            problems.append(f'bar {t//BAR+1} eighth {t%BAR+1}: two different non-chord tones at once ({off})')

# 3. Parallel fifths and octaves between each pair of sections, at shared moves.
for a, b in itertools.combinations(tl, 2):
    for t in range(LEN):
        u = (t + 1) % LEN
        pa, pb = tl[a][t][0], tl[b][t][0]
        qa, qb = tl[a][u][0], tl[b][u][0]
        if pa == qa or pb == qb:
            continue
        i1, i2 = abs(pa - pb) % 12, abs(qa - qb) % 12
        if i1 == i2 and i1 in (0, 7) and (qa - pa) * (qb - pb) > 0:
            kind = 'octaves/unisons' if i1 == 0 else 'fifths'
            problems.append(f'parallel {kind}: {a}&{b} into bar {u//BAR+1} eighth {u%BAR+1}')

# 4. What's in the bass on each beat.
bass_report = []
for t in range(0, LEN, 2):
    low = min(tl[s][t][0] for s in tl)
    name, pcs = CHORDS[t // BAR]
    root = midi(name[0] + '0') % 12
    if t % 4 == 0:
        bass_report.append((t // BAR + 1, t % BAR // 2 + 1, name, low % 12 == root))

for p in problems:
    print('PROBLEM', p)
print(len(problems), 'problems')
print('strong beats with the root in the bass:',
      sum(r[3] for r in bass_report), 'of', len(bass_report))
for r in bass_report:
    if not r[3]:
        print('  not root:', r)

# MIDI: voice 1 sings A,B,C,A,B,C..., voice 2 enters 4 bars later, voice 3 after 8.
def write_midi(path, times=3, tempo_bpm=84):
    order = ['A', 'B', 'C']
    tpq = 480; eighth = tpq // 2
    tracks = []
    for v in range(3):
        ev = []  # (time, on/off, pitch)
        # Voice v enters after v sections. Everyone stops together after
        # `times` rounds of voice 1, and they hold a final G major chord.
        t = v * LEN
        end = 3 * times * LEN
        k = 0
        while t < end:
            for n, d in SECTIONS[order[k % 3]]:
                ev.append((t * eighth, 1, midi(n)))
                ev.append(((t + d) * eighth - 10, 0, midi(n)))
                t += d
            k += 1
        last = ['D5', 'G4', 'B4'][v]   # what each voice steps to from where it stopped
        ev.append((t * eighth, 1, midi(last)))
        ev.append(((t + 2 * BAR) * eighth, 0, midi(last)))
        data = b''
        prog = [73, 71, 68][v]  # flute, clarinet, oboe
        data += b'\x00' + bytes([0xC0 | v, prog])
        last = 0
        for tt, on, p in sorted(ev, key=lambda e: (e[0], e[1])):
            delta = tt - last; last = tt
            vl = []
            vl.append(delta & 0x7f); delta >>= 7
            while delta:
                vl.append(0x80 | (delta & 0x7f)); delta >>= 7
            data += bytes(reversed(vl)) + bytes([(0x90 if on else 0x80) | v, p, 80 if on else 0])
        data += b'\x00\xff\x2f\x00'
        tracks.append(data)
    us = 60_000_000 // tempo_bpm
    tempo = b'\x00\xff\x51\x03' + us.to_bytes(3, 'big') + b'\x00\xff\x2f\x00'
    with open(path, 'wb') as f:
        f.write(b'MThd' + struct.pack('>IHHH', 6, 1, 4, tpq))
        for d in [tempo] + tracks:
            f.write(b'MTrk' + struct.pack('>I', len(d)) + d)

if __name__ == '__main__' and '--midi' in sys.argv:
    write_midi('round.mid')
    print('wrote round.mid')
