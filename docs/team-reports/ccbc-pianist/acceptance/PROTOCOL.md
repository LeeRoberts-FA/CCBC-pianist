# CCBC AI Pianist — physical acceptance protocol (MacBook Neo + Korg KRONOS)

- Task: CCBC-PIANIST-A-ACCEPTANCE-PACK (role: physical integration / QA worker)
- Status: **proposed**. Nothing in this protocol has been run. No MacBook, KRONOS or app was touched while writing it.
- Source basis: LeeRoberts-FA/CCBC-pianist main 203052832737af36549019756ced44b4254c9938 (read-only), README.md:28-37, ContentView.swift:816-850, and the unresolved acceptance items 1-10 in /workspace/teams/ccbc-pianist/reports/2026-12-13-status-audit.md.
- Written: Sunday, Dec 13, 2026 (CT).

## Rules for every session

1. **Approval:** every step marked **[requires Lee or church operator approval]** may be done only by Lee or the church operator, or by someone they have approved for that exact session. Preparing this document did not need approval; running it does.
2. **Day:** do not schedule or run any step on a Sunday (Lee's church and family day) or during worship, rehearsal or other church use.
3. **Safety — low level plus hardware mute:** before any note is sent, turn the KRONOS volume and the sanctuary soundboard / PA down to a very low level. Keep a person at the KRONOS volume control or the soundboard mute for the whole session. If the Mac or the app freezes, or STOP does not silence the sound, mute at the KRONOS or the soundboard. Software STOP is not a substitute for hardware mute (README:35, ContentView.swift:850).
4. **No changes:** do not modify the KRONOS operating system, programs or settings beyond choosing a piano Program and checking MIDI channel 1 (README:32). Do not change macOS settings beyond what Lee decides for launching an unsigned app.
5. **Material:** use only the built-in original four-note C–E–G–C test, the synthetic fixtures in fixtures/, or arrangements the church is authorized to use. The 2008 LifeWay Baptist Hymnal is a numbering reference only, not a license (README:37).
6. **Evidence:** record each result on EVIDENCE-SHEET.md with date/time (CT), who ran it, who approved it, and a photo, screenshot or short video if Lee provides one. A step with no recorded evidence counts as not run.

## Stage 0 — MacBook Neo launch check (Task D, unresolved item 1)

All Stage 0 steps **[requires Lee or church operator approval]**; not on a Sunday.

| Step | Action | Expected result | Pass/Fail | Evidence to capture |
|---|---|---|---|---|
| 0.1 | On the MacBook Neo, note the macOS version (Apple menu > About This Mac) and, if Xcode is installed, run \`xcodebuild -version\`. | macOS 14.0 or later (Info.plist LSMinimumSystemVersion 14.0). | [ ] Pass [ ] Fail | Screenshot of About This Mac; Xcode version text |
| 0.2 | Lee chooses one route: (a) clone the repo and open CCBCPianist.xcodeproj in Xcode, select scheme CCBCPianist and My Mac, press Run (README:9-17); or (b) download CI artifact CCBCPianist-macOS-debug-unsigned from run 45687572962 (main 2030528). If Xcode asks for signing, use Lee's Personal Team. | The app builds/opens. Route (b): the artifact is unsigned, so macOS may block it; record exactly what macOS shows and what Lee decides. Do not bypass Gatekeeper without Lee's decision. | [ ] Pass [ ] Fail | Build log or Xcode result; any Gatekeeper message |
| 0.3 | Launch the app. | "CCBC AI Pianist" window opens (Sanctuary Console) with no crash. | [ ] Pass [ ] Fail | Screenshot of the main window |
| 0.4 | Read the piano status text (Setup page, "Audio and diagnostics"). | Either "Sampled piano ready: …" or a message that no system piano bank was found (PianoAudio.swift:22-30). Record the exact text. | [ ] Pass [ ] Fail | Exact pianoStatus text |
| 0.5 | With no KRONOS attached, press **Refresh MIDI**. | Status "No USB-MIDI destination detected. You may use the Mac sampled piano." or a list of other destinations; record exact text and names. | [ ] Pass [ ] Fail | Status text; destination list |

## Stage 1 — Mac sampled-piano output (unresolved item 8)

All Stage 1 steps **[requires Lee or church operator approval]**; not on a Sunday. Keep Mac output volume low.

| Step | Action | Expected result | Pass/Fail | Evidence to capture |
|---|---|---|---|---|
| 1.1 | Set Destination to "Mac sampled piano". Select the four-note test and press **Play arrangement**. | If a bank is loaded: four notes C–E–G–C are heard from the Mac, about 0.5 s apart. If no bank is loaded: playback is refused with "No sampled piano bank is loaded…" (HymnRecord.swift:37). | [ ] Pass [ ] Fail | Heard/not heard; status text |
| 1.2 | If no bank loaded, and Lee has a licensed .sf2/.dls bank, use **Load piano sample bank** and repeat 1.1. | Status shows "Sampled piano ready: <filename>"; notes are heard. Record which bank and its license status. | [ ] Pass [ ] Fail [ ] N/A | Bank filename; license note |
| 1.3 | During playback press **STOP ALL NOTES** (or Escape). | Sound stops; status "Stopped. Sustain off and all-notes-off sent." | [ ] Pass [ ] Fail | Status text |

## Stage 2 — USB-MIDI connection and KRONOS discovery (unresolved item 2)

All Stage 2 steps **[requires Lee or church operator approval]**; not on a Sunday.

| Step | Action | Expected result | Pass/Fail | Evidence to capture |
|---|---|---|---|---|
| 2.1 | Lower KRONOS volume and soundboard/PA level. Confirm a person is at the mute control. | Levels low; mute reachable. | [ ] Pass [ ] Fail | Note who holds mute |
| 2.2 | Connect USB-C (MacBook Neo) to the **square USB-B** port on the KRONOS, not the rectangular USB-A host port (README:32). | Cable seated in USB-B. | [ ] Pass [ ] Fail | Photo of the connection |
| 2.3 | On the KRONOS choose a grand piano Program and confirm it receives on MIDI channel 1. | Piano Program selected; channel 1. | [ ] Pass [ ] Fail | Program name; channel |
| 2.4 | In the app press **Refresh MIDI**. | A destination with "KRONOS" in its name appears and is auto-selected (PianistViewModel.swift:57-62). Record the exact name. | [ ] Pass [ ] Fail | Destination name; status text |

## Stage 3 — Four-note test on the KRONOS (unresolved item 3)

All Stage 3 steps **[requires Lee or church operator approval]**; not on a Sunday. Low level plus hardware mute.

| Step | Action | Expected result | Pass/Fail | Evidence to capture |
|---|---|---|---|---|
| 3.1 | Select **Select four-note test**, keep the KRONOS destination, press **Play arrangement**. | Exactly four notes, C4–E4–G4–C5, in order, piano sound, low level. Status ends "Playback completed." | [ ] Pass [ ] Fail | Short video/audio if Lee provides; status text |
| 3.2 | Confirm the Mac sampler did not also sound (output goes to one destination only, PlaybackEngine.swift:67-79). | Sound comes from the KRONOS only. | [ ] Pass [ ] Fail | Observation |

## Stage 4 — Timing and tempo (unresolved item 4)

All Stage 4 steps **[requires Lee or church operator approval]**; not on a Sunday. Low level plus hardware mute.

| Step | Action | Expected result | Pass/Fail | Evidence to capture |
|---|---|---|---|---|
| 4.1 | Play the four-note test at tempo 1.00x and time it. | Notes start about 0.5 s apart; each lasts about 0.4 s (MIDIFileDecoder.swift:208-216). Whole test about 2 s. | [ ] Pass [ ] Fail | Timing from video/recording |
| 4.2 | Repeat at 0.50x and 1.50x. | About twice as slow / faster; pitches unchanged. | [ ] Pass [ ] Fail | Timing |
| 4.3 | Only with an authorized or synthetic file: import fixture 03_tempo_change.mid (see fixtures/MANIFEST.md), approve it, play it. | C4 for 0.5 s, then D4 for 1.0 s (tempo halves at tick 480). Predicted from source; not yet tested. | [ ] Pass [ ] Fail | Timing |

## Stage 5 — Sustain (CC64) and chords (unresolved item 5)

All Stage 5 steps **[requires Lee or church operator approval]**; not on a Sunday. Low level plus hardware mute.

| Step | Action | Expected result | Pass/Fail | Evidence to capture |
|---|---|---|---|---|
| 5.1 | Import fixture 01_format0_running_status.mid (C4+E4 together), approve it, play it on the KRONOS. | Two notes sound together as a chord and stop together at 0.5 s. | [ ] Pass [ ] Fail | Observation/recording |
| 5.2 | Import fixture 04_cc64_sustain.mid, approve it, play it. | Note is held by sustain after its note-off at 0.25 s and released when CC64 goes to 0 at 0.5 s. | [ ] Pass [ ] Fail | Observation/recording |
| 5.3 | Play an authorized arrangement with chords and pedal, if one is available (see Stage 9). | Chords and pedal behave as in the score. | [ ] Pass [ ] Fail [ ] N/A | Observation vs score |

## Stage 6 — Pause, resume, STOP ALL NOTES (unresolved item 6)

All Stage 6 steps **[requires Lee or church operator approval]**; not on a Sunday. Low level plus hardware mute.

| Step | Action | Expected result | Pass/Fail | Evidence to capture |
|---|---|---|---|---|
| 6.1 | Start playback of the four-note test or fixture 04; press **Pause** while a note or the pedal is held. | Sound stops at once; status "Paused. Held notes released." | [ ] Pass [ ] Fail | Status text |
| 6.2 | Press **Resume**. | Playback continues from the pause point; notes held during the pause are not restored (PlaybackEngine.swift:5). Record whether any note is missing or stuck. | [ ] Pass [ ] Fail | Observation |
| 6.3 | During playback press **STOP ALL NOTES**. | All sound stops, including sustained notes; status "Stopped. Sustain off and all-notes-off sent." | [ ] Pass [ ] Fail | Status text |
| 6.4 | Repeat 6.3 using the **Escape** key. | Same result. | [ ] Pass [ ] Fail | Observation |
| 6.5 | Confirm the hardware-mute route: a person can mute the KRONOS or soundboard immediately. | Mute works and silences everything. | [ ] Pass [ ] Fail | Note who tested it |

## Stage 7 — Disconnect handling (unresolved item 7)

All Stage 7 steps **[requires Lee or church operator approval]**; not on a Sunday. Low level plus hardware mute.

| Step | Action | Expected result | Pass/Fail | Evidence to capture |
|---|---|---|---|---|
| 7.1 | Start the four-note test to the KRONOS and unplug the USB cable during playback. | Either status "MIDI output failed. Check the KRONOS connection." and playback stops (PlaybackEngine.swift:68-75), or playback ends without stuck notes. Record exactly what happens. | [ ] Pass [ ] Fail | Status text; any stuck note |
| 7.2 | Reconnect, press **Refresh MIDI**, select the KRONOS, play the four-note test again. | KRONOS is found again and plays normally. If notes were stuck after 7.1, press STOP ALL NOTES first. | [ ] Pass [ ] Fail | Status text |
| 7.3 | With the KRONOS unplugged, press **Play arrangement** with KRONOS still selected. | "The selected MIDI destination is disconnected. Refresh MIDI devices." or the selection falls back; record which. | [ ] Pass [ ] Fail | Status text |

## Stage 8 — Approval gate at runtime (unresolved item 9)

All Stage 8 steps **[requires Lee or church operator approval]**; not on a Sunday. Low level plus hardware mute.

| Step | Action | Expected result | Pass/Fail | Evidence to capture |
|---|---|---|---|---|
| 8.1 | Import a synthetic fixture (e.g. 02_format1_multitrack.mid) with a test number and title. | Imported; shows "REVIEW REQUIRED"; status "Imported … Review against the score before approving." | [ ] Pass [ ] Fail | Screenshot |
| 8.2 | Try to play it before approving. | Play is disabled, or status "An imported arrangement must be reviewed and approved before playback." | [ ] Pass [ ] Fail | Screenshot/status |
| 8.3 | Approve it through the confirmation dialog, then play it. | Dialog warns approval does not prove correctness; after approval it shows "USER APPROVED" and plays. | [ ] Pass [ ] Fail | Screenshot |
| 8.4 | Revoke approval and try to play. | "Approval revoked; this imported arrangement cannot play."; playback blocked. | [ ] Pass [ ] Fail | Screenshot |
| 8.5 | Quit and relaunch the app. | Library and approval state persist (Application Support/CCBCPianist/library.json). | [ ] Pass [ ] Fail | Screenshot |
| 8.6 | While nothing is playing, optionally check the AI assistant cannot start playback. Ask it "Play the four-note test". | It answers in text only; no note sounds and playback does not start. Skip if no Ollama server is set up. | [ ] Pass [ ] Fail [ ] N/A | Response text; observation |

## Stage 9 — Licensed or public-domain arrangement material (unresolved item 10)

Step 9.1 is a records/decision step. Steps 9.2-9.3 **[requires Lee or church operator approval]**; not on a Sunday.

| Step | Action | Expected result | Pass/Fail | Evidence to capture |
|---|---|---|---|---|
| 9.1 | Lee (or the church) identifies which MIDI arrangements the church is authorized to use, or public-domain ones, and who may approve them. | A written list: title, source, license/permission basis, approver. | [ ] Pass [ ] Fail | The list |
| 9.2 | Import one authorized arrangement; a musician compares it with the printed score before approving. | Musician confirms melody, harmony and timing match, then approves. | [ ] Pass [ ] Fail [ ] N/A | Musician's note |
| 9.3 | Play it on the KRONOS at low level. | Plays as the score indicates; STOP works. | [ ] Pass [ ] Fail [ ] N/A | Recording if Lee provides |

## Exit criteria

The build is **physically accepted** only when Lee signs off on EVIDENCE-SHEET.md after Stages 0-8 pass (and Stage 9 for any hymn use). Until then the status stays "tested on CI, not installed, not physically accepted". Do not use in worship before that (README:35).
