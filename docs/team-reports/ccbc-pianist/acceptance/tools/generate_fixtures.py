#!/usr/bin/env python3
"""Generate synthetic/original Standard MIDI File fixtures for CCBC Pianist parser coverage.

All musical content is trivial synthetic material (single notes, C-E-G-C arpeggio,
chromatic steps). No hymn, arrangement or other copyrighted material is used.
Writes only into ../fixtures relative to this file.
"""
import os
import struct

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.normpath(os.path.join(HERE, "..", "fixtures"))


def vlq(n):
    out = [n & 0x7F]
    n >>= 7
    while n:
        out.insert(0, (n & 0x7F) | 0x80)
        n >>= 7
    return bytes(out)


def tempo(us):
    return b"\xFF\x51\x03" + us.to_bytes(3, "big")


END = b"\x00\xFF\x2F\x00"


def track(body):
    return b"MTrk" + struct.pack(">I", len(body)) + body


def header(fmt, ntrks, division):
    return b"MThd" + struct.pack(">IHHH", 6, fmt, ntrks, division)


def ev(delta, *b):
    return vlq(delta) + bytes(b)


fixtures = {}

# 1. Format 0, single track, running status, 120 BPM (same shape as the repo smoke test, synthetic)
t = (ev(0) + tempo(500_000)
     + ev(0, 0x90, 60, 64)
     + ev(0, 64, 64)            # E4 on, running status
     + ev(480, 0x80, 60, 0)
     + ev(0, 64, 0)             # E4 off, running status
     + END)
fixtures["01_format0_running_status.mid"] = header(0, 1, 480) + track(t)

# 2. Format 1, three tracks: tempo track + two note tracks on different source channels
t0 = ev(0) + tempo(500_000) + END
t1 = ev(0, 0x90, 60, 64) + ev(480, 0x80, 60, 0) + END
t2 = ev(240, 0x91, 67, 64) + ev(480, 0x81, 67, 0) + END   # channel 2 -> collapsed to channel 1
fixtures["02_format1_multitrack.mid"] = header(1, 3, 480) + track(t0) + track(t1) + track(t2)

# 3. Tempo change: 120 BPM for first quarter, 60 BPM after
t = (ev(0) + tempo(500_000)
     + ev(0, 0x90, 60, 64) + ev(480, 0x80, 60, 0)
     + ev(0) + tempo(1_000_000)
     + ev(0, 0x90, 62, 64) + ev(480, 0x80, 62, 0)
     + END)
fixtures["03_tempo_change.mid"] = header(0, 1, 480) + track(t)

# 4. Sustain pedal CC64 on/off around a note; plus a non-CC64 controller that must be dropped
t = (ev(0) + tempo(500_000)
     + ev(0, 0xB0, 64, 127)
     + ev(0, 0x90, 60, 64) + ev(240, 0x80, 60, 0)
     + ev(240, 0xB0, 7, 100)      # volume CC, decoder drops it
     + ev(0, 0xB0, 64, 0)
     + END)
fixtures["04_cc64_sustain.mid"] = header(0, 1, 480) + track(t)

# 5. Note-on with velocity 0 used as note-off
t = (ev(0) + tempo(500_000)
     + ev(0, 0x90, 60, 64) + ev(480, 0x90, 60, 0)
     + END)
fixtures["05_note_on_velocity_zero.mid"] = header(0, 1, 480) + track(t)

# 6. Running status across note-on/note-off, PPQ 96
t = (ev(0, 0x90, 60, 64)
     + ev(96, 62, 64)
     + ev(96, 64, 64)
     + ev(96, 60, 0)
     + ev(0, 62, 0)
     + ev(0, 64, 0)
     + END)
fixtures["06_running_status_ppq96.mid"] = header(0, 1, 96) + track(t)

# 7. Truncated: valid format 0 file with the final bytes removed
base = fixtures["01_format0_running_status.mid"]
fixtures["07_truncated.mid"] = base[:-5]

# 8. Format 2 (unsupported)
t = ev(0, 0x90, 60, 64) + ev(480, 0x80, 60, 0) + END
fixtures["08_format2.mid"] = header(2, 1, 480) + track(t)

# 9. SMPTE division: 0xE728 = -25 fps, 40 ticks/frame (high bit set)
fixtures["09_smpte_division.mid"] = header(0, 1, 0xE728) + track(t)

# 10. Bad header signature "XThd"
fixtures["10_bad_header.mid"] = b"XThd" + base[4:]

# 11. SysEx present (must be skipped) with a note after it
sysex = ev(0, 0xF0, 0x03, 0x7E, 0x00, 0xF7)
t = ev(0) + tempo(500_000) + sysex + ev(0, 0x90, 60, 64) + ev(480, 0x80, 60, 0) + END
fixtures["11_sysex_skipped.mid"] = header(0, 1, 480) + track(t)

# 12. No playable notes (only CC7)
t = ev(0) + tempo(500_000) + ev(0, 0xB0, 7, 100) + END
fixtures["12_no_playable_notes.mid"] = header(0, 1, 480) + track(t)


def main():
    os.makedirs(OUT, exist_ok=True)
    for name, data in fixtures.items():
        with open(os.path.join(OUT, name), "wb") as f:
            f.write(data)
        print(f"wrote {name} ({len(data)} bytes)")


if __name__ == "__main__":
    main()
