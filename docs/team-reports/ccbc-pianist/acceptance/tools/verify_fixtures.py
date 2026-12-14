#!/usr/bin/env python3
"""Independent Standard MIDI File inspector for the CCBC Pianist fixtures.

Pure Python, standard library only. It is NOT the app's MIDIFileDecoder (Swift) and
does not execute it. It parses each file's header and chunks from the raw bytes,
lists track events, and predicts what MIDIFileDecoder.parse would do, based on a
reading of CCBCPianist/Services/MIDIFileDecoder.swift at commit
203052832737af36549019756ced44b4254c9938. Predictions are source-derived, not tested.

Usage: python3 verify_fixtures.py <fixtures_dir> [--json]
"""
import hashlib
import json
import os
import sys


class Bad(Exception):
    pass


class Reader:
    def __init__(self, data):
        self.d = data
        self.o = 0

    @property
    def remaining(self):
        return len(self.d) - self.o

    def take(self, n):
        if n < 0 or n > self.remaining:
            raise Bad("Unexpected end of MIDI file.")
        b = self.d[self.o:self.o + n]
        self.o += n
        return b

    def byte(self):
        return self.take(1)[0]

    def integer(self, n):
        return int.from_bytes(self.take(n), "big")

    def vlq(self):
        r = 0
        for _ in range(4):
            b = self.byte()
            r = (r << 7) | (b & 0x7F)
            if not b & 0x80:
                return r
        raise Bad("Invalid variable-length MIDI value.")


def inspect(data):
    """Return dict with header fields, chunk info, events, features and prediction."""
    info = {"size": len(data), "sha256": hashlib.sha256(data).hexdigest()}
    r = Reader(data)
    try:
        sig = r.take(4)
        info["header_sig"] = sig.decode("latin-1")
        if sig != b"MThd":
            info["prediction"] = 'REJECT "This is not a Standard MIDI File."'
            return info
        hlen = r.integer(4)
        info["header_len"] = hlen
        if not 6 <= hlen <= 256:
            info["prediction"] = 'REJECT "Invalid MIDI header."'
            return info
        fmt = r.integer(2)
        ntrks = r.integer(2)
        div = r.integer(2)
        info.update(format=fmt, header_tracks=ntrks, division_raw=div)
        smpte = bool(div & 0x8000)
        info["division"] = (f"SMPTE 0x{div:04X}" if smpte else f"{div} PPQ")
        if fmt not in (0, 1) or not 1 <= ntrks <= 128:
            info["prediction"] = 'REJECT "Only MIDI formats 0 and 1 are supported."'
            return info
        if div == 0 or smpte:
            info["prediction"] = 'REJECT "SMPTE timing is not supported; export using ticks per quarter note."'
            return info
        r.take(hlen - 6)
    except Bad as e:
        info["prediction"] = f'REJECT "{e}"'
        return info

    chunks = []
    events = []
    feats = set()
    tempos = []
    order = 0
    playable = 0
    err = None
    try:
        for _ in range(ntrks):
            csig = r.take(4)
            if csig != b"MTrk":
                raise Bad("A MIDI track header is missing.")
            clen = r.integer(4)
            if clen > r.remaining:
                raise Bad("Truncated MIDI track.")
            tr = Reader(r.take(clen))
            chunks.append(clen)
            tick = 0
            running = 0
            while tr.remaining > 0:
                delta = tr.vlq()
                tick += delta
                first = tr.byte()
                status = first
                if first < 0x80:
                    if not (0x80 <= running < 0xF0):
                        raise Bad("Invalid MIDI running status.")
                    tr.o -= 1
                    status = running
                    feats.add("running_status")
                elif first < 0xF0:
                    running = first
                else:
                    running = 0
                if status == 0xFF:
                    meta = tr.byte()
                    size = tr.vlq()
                    body = tr.take(size)
                    if meta == 0x51 and size == 3:
                        us = int.from_bytes(body, "big")
                        tempos.append((tick, us))
                        events.append((len(chunks) - 1, tick, f"tempo {us} us/qn"))
                    if meta == 0x2F:
                        break
                elif status in (0xF0, 0xF7):
                    ln = tr.vlq()
                    tr.take(ln)
                    feats.add("sysex")
                    events.append((len(chunks) - 1, tick, "sysex (skipped by decoder)"))
                elif status < 0xF0:
                    kind = status & 0xF0
                    d1 = tr.byte()
                    d2 = 0 if kind in (0xC0, 0xD0) else tr.byte()
                    if d1 > 127 or d2 > 127:
                        raise Bad("MIDI data byte out of range.")
                    names = {0x80: "note-off", 0x90: "note-on", 0xA0: "poly-aftertouch",
                             0xB0: "cc", 0xC0: "program", 0xD0: "chan-aftertouch", 0xE0: "pitch-bend"}
                    kept = kind in (0x80, 0x90) or (kind == 0xB0 and d1 == 64)
                    label = f"{names[kind]} ch{(status & 0x0F) + 1} {d1} {d2}"
                    if kind == 0x90 and d2 == 0:
                        feats.add("note_on_velocity_zero")
                    if kind == 0xB0 and d1 == 64:
                        feats.add("cc64_sustain")
                    if (status & 0x0F) != 0:
                        feats.add("source_channel_not_1")
                    if not kept:
                        label += " (dropped by decoder)"
                    events.append((len(chunks) - 1, tick, label))
                    if kept:
                        playable += 1 if (kind == 0x90 and d2 > 0) else 0
                    order += 1
                else:
                    raise Bad("Unsupported system event in MIDI track.")
    except Bad as e:
        err = str(e)

    info["mtrk_chunks_read"] = len(chunks)
    info["events"] = events
    if len(tempos) > 1:
        feats.add("tempo_change")
    if fmt == 1 and ntrks > 1:
        feats.add("format1_multitrack")
    info["features"] = sorted(feats)
    info["tempo_events"] = tempos
    if err:
        info["prediction"] = f'REJECT "{err}"'
    elif playable == 0:
        info["prediction"] = 'REJECT "No playable piano notes were found."'
    else:
        info["prediction"] = f"ACCEPT ({playable} note-on events)"
        info["timeline"] = timeline(events, tempos, div)
    return info


def timeline(events, tempos, div):
    """Mirror decoder timing: default 500000 us/qn, tempo map applied in tick order."""
    raw = []
    order = 0
    tmap = [(0, -1, 500_000)]
    torder = 0
    for (_, tick, label) in events:
        if label.startswith("tempo "):
            us = int(label.split()[1])
            if us > 0:
                tmap.append((tick, torder, us))
                torder += 1
            continue
        if "(dropped" in label or label.startswith("sysex"):
            continue
        parts = label.split()
        kind = parts[0]
        d1, d2 = int(parts[2]), int(parts[3])
        st = {"note-off": 0x80, "note-on": 0x90, "cc": 0xB0}[kind]
        if st == 0x90 and d2 == 0:
            st = 0x80
        raw.append((tick, order, st, d1, d2))
        order += 1
    raw.sort(key=lambda e: (e[0], 0 if e[2] == 0x80 else 1, e[1]))
    tmap.sort(key=lambda t: (t[0], t[1]))
    idx = 0
    cur_tick = 0
    cur_tempo = 500_000
    secs = 0.0
    out = []
    for tick, _, st, d1, d2 in raw:
        while idx < len(tmap) and tmap[idx][0] <= tick:
            t = tmap[idx]
            secs += (t[0] - cur_tick) * cur_tempo / 1e6 / div
            cur_tick = t[0]
            cur_tempo = t[2]
            idx += 1
        secs += (tick - cur_tick) * cur_tempo / 1e6 / div
        cur_tick = tick
        out.append({"time_s": round(secs, 6), "status": f"0x{st:02X}", "data1": d1, "data2": d2})
    return out


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    as_json = "--json" in sys.argv
    d = args[0] if args else "."
    results = {}
    for name in sorted(os.listdir(d)):
        if not name.endswith(".mid"):
            continue
        with open(os.path.join(d, name), "rb") as f:
            results[name] = inspect(f.read())
    if as_json:
        print(json.dumps(results, indent=2))
        return
    for name, i in results.items():
        print(f"== {name}")
        print(f"   sha256={i['sha256']} size={i['size']}")
        hdr = f"   header_sig={i.get('header_sig')}"
        if "format" in i:
            hdr += (f" format={i['format']} header_tracks={i['header_tracks']}"
                    f" mtrk_chunks_read={i.get('mtrk_chunks_read')} division={i['division']}")
        print(hdr)
        if i.get("features"):
            print(f"   features={','.join(i['features'])}")
        for (trk, tick, label) in i.get("events", []):
            print(f"   track{trk} tick={tick:<5} {label}")
        print(f"   predicted_decoder_outcome={i['prediction']}")
        if "timeline" in i:
            tl = ", ".join(f"{e['time_s']}s {e['status']} {e['data1']} {e['data2']}" for e in i["timeline"])
            print(f"   predicted_events={tl}")


if __name__ == "__main__":
    main()
