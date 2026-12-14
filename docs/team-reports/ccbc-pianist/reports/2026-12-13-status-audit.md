# CCBC AI Pianist — build and physical MIDI status audit

- Date: Sunday, Dec 13, 2026 (audit run about 20:35–20:50 CT). Sunday is Lee's church/family day, so this audit was strictly read-only.
- Role: physical integration / QA worker (read-only audit), for the CCBC Pianist Lead.
- Write scope used: only /workspace/teams/ccbc-pianist/ (clones, evidence/, reports/).
- Nothing was written to GitHub: no branches, commits, PRs, issues, comments or pushes. No messages were sent to anyone. Nothing was installed. No Mac, Gateway, HP or KRONOS was touched.

## 1. Records read

| Record | Revision | Notes |
|---|---|---|
| LeeRoberts-FA/LXRION-Memory | main 34585534b0540d2d46353db4c48367e50dbb6486 (2026-12-13 20:07 CT) | Cloned into /workspace/teams/ccbc-pianist/LXRION-Memory |
| LeeRoberts-FA/CCBC-pianist | main 203052832737af36549019756ced44b4254c9938 (2026-11-25 13:40 CT) | Cloned into /workspace/teams/ccbc-pianist/CCBC-pianist. **The repo is PUBLIC** (gh api: "private": false, "visibility": "public"), not private as the brief said. |

Both repos were accessible. No replacement repo was created.

Read in LXRION-Memory: AGENTS.md, MEMORY.md, architecture/OWNER-OPERATING-PROFILE.md v1.3 (sections 2, 7, 8, 10 inventory rows, 11, 13.8, 14.1, 14.2, 14.10, 14.17), registry/projects.json entry "ccbc-pianist", checkpoints/2026-11-25-security-baseline.md, checkpoints/2026-11-25-security-phase-two.md. I also checked the branch origin/cursor/office-trading-checkpoint-a902, which has only the same two security-checkpoint mentions. I searched all LXRION-Memory files for ccbc, pianist, kronos and midi. The Dec 13 checkpoints do not mention the pianist. No personal legal, custody, medical, school, financial or unemployment records were opened.

Records that mention the pianist:
- MEMORY.md:90: "Pianist build and Terminal EXE pending"
- MEMORY.md:93: "Terminal and Pianist builds passed"
- checkpoints/2026-11-25-security-baseline.md:8: "CCBC Pianist [2030528] ... checkout credential minimization and 15-minute build timeout. [Build] .../runs/45687572962 in progress."
- checkpoints/2026-11-25-security-phase-two.md:6: "Phase-one Terminal baseline and Windows EXE builds, and CCBC Pianist macOS build, all completed successfully."
- registry/projects.json:105-108: "separate church music application; approved MIDI playback only; physical acceptance separate"
- Profile 14.10 first action: "confirm existing build/physical MIDI status and unresolved acceptance, no new app."

**There is no record anywhere in LXRION-Memory of the app being installed on a MacBook, of a physical MIDI test with the Korg KRONOS, or of an owner acceptance.**

## 2. CCBC-pianist inventory

- Branches: main (2030528) and dependabot/github_actions/actions/checkout-7 (8401e65, 2026-11-25 13:42 CT).
- Commits: 30 on all refs. The first is 56aaed9 (2026-11-17 07:57 CT, "Add README.md to native CCBC Xcode app"). The last on main is 2030528 (2026-11-25 13:40 CT, "Minimize GitHub Actions checkout credential exposure"). Recent commits:
  - 2030528, 2026-11-25 13:40 CT, Minimize GitHub Actions checkout credential exposure
  - 8401e65, 2026-11-25 13:42 CT, deps: bump actions/checkout from 4 to 7 (dependabot branch)
  - 4cf23c7, 2026-11-25 11:32 CT, Add review-only dependency maintenance configuration
  - 6eeaff9, 2026-11-24 19:24 CT, Add original graphical portfolio cover
  - 8dc4400, 2026-11-24 10:40 CT, Bundle native macOS application icon in Xcode project
  - d10384d, 2026-11-18 16:51 CT, Preserve Ollama model selection when saving unchanged connection or refreshing models
  - There have been **no source changes since 2026-11-25**.
- PRs: #1 "deps: bump actions/checkout from 4 to 7" is **OPEN**. It is mergeable, has no reviews or comments, and its check "Compile SwiftUI Mac App" passed. No closed or merged PRs.
- Issues: none, open or closed.
- Releases: none (gh release list returned nothing).
- Project: CCBCPianist.xcodeproj, with one native app target "CCBCPianist" (productType application, bundle id org.cavecitybaptist.ccbcaipianist, MACOSX_DEPLOYMENT_TARGET 14.0, Swift 5). There is **no Package.swift** and **no XCTest target**. The only test is the command-line smoke test in Tests/MIDIParserSmoke/main.swift.
- CI: .github/workflows/macos-build.yml (runs-on macos-15, contents: read, checkout persist-credentials: false) runs bash scripts/verify.sh. That script runs plutil -lint, then compiles and runs the parser smoke test with swiftc, then runs xcodebuild Debug with CODE_SIGNING_ALLOWED=NO. On success it uploads the unsigned app as an artifact. .github/dependabot.yml covers GitHub Actions weekly and says "Never auto-merge".

CI runs (gh run list, 28 runs): 24 succeeded and 4 failed. All 4 failures were on 2026-11-17, between 08:53 and 08:55 CT (runs 44108009928, 44108011943, 44108199014, 44108344306). They failed with "cannot find 'OllamaConnection' in scope" in PianistViewModel.swift:21-22. The next commit, 835f58a, fixed that, and every run since has passed.
- Latest main run: **45687572962**, push to 2030528, started 2026-11-25 13:40 CT, **success**. Log (evidence/run-45687572962.log): runner macOS 15.8.2, Xcode 16.4 (16F6); "project.pbxproj: OK"; "MIDI PARSER SMOKE TEST PASSED"; "** BUILD SUCCEEDED **"; artifact CCBCPianist-macOS-debug-unsigned (ID 15056668373, 1,057,943 bytes, not expired). The only warnings were the benign appintents metadata warning and a Node 20 deprecation notice.
- Latest run overall: 45687900512, PR #1 at 8401e65, started 2026-11-25 13:42 CT, success.

CI artifact inspection (downloaded read-only to evidence/artifact-45687572962/): the bundle holds Contents/MacOS/CCBCPianist, CCBCPianist.debug.dylib, __preview.dylib, Resources/AppIcon.icns, Info.plist and PkgInfo. "file" reports "Mach-O universal binary with 2 architectures: [x86_64 ... arm64 ...]". Info.plist: CFBundleIdentifier org.cavecitybaptist.ccbcaipianist, version 0.1.0, LSMinimumSystemVersion 14.0. There is no _CodeSignature directory, so the build is unsigned, as expected from CODE_SIGNING_ALLOWED=NO. SHA-256 of the main binary: 29d8f653f11b84a285af32dfa9125567929e0c98b358b395ea0bf52b5933de32. The bundle contains no sound bank and no MIDI files.

### Feature map (source at 2030528)

| Area | Where | What the source does |
|---|---|---|
| SwiftUI app | App/CCBCPianistApp.swift, Views/ContentView.swift (916 lines) | Sanctuary Console with performance, library, AI and setup pages. "STOP ALL NOTES" is bound to Escape (ContentView.swift:429-435). The approval dialog is at :230-246. The setup checklist is at :816-820. |
| CoreMIDI discovery | Services/KronosMIDI.swift:32-45; ViewModels/PianistViewModel.swift:52-66 | Lists destinations by display name. Auto-selects the first destination whose name contains "KRONOS". Checks the destination still exists before playing (VM:152-156). |
| MIDI output | KronosMIDI.swift:47-76 | Sends 3-byte messages. silence() sends CC64 (sustain off), CC123 (all notes off) and CC120 (all sound off) on all 16 channels. |
| MIDI parsing | Services/MIDIFileDecoder.swift | SMF formats 0 and 1; PPQ timing only (SMPTE rejected, :88-90); tempo map; running status; SysEx skipped (:142-144). Keeps only note on/off and CC64 (:153-160). Strips the source channel, so output is channel 1 (:153-156). 12 MB and 200,000-event limits. The four-note test C-E-G-C is at :208-216. |
| Approved playback | Models/HymnRecord.swift:18,95-105; VM:39,137-142; PlaybackEngine.swift | New imports start unapproved. play() refuses an imported arrangement that is not approved. Background scheduler with speed 0.5–1.5x. Pause, stop and completion all call silence. Resume does not restore notes that were held during the pause (PlaybackEngine.swift:5, VM:187). |
| Local sampler | Services/PianoAudio.swift | AVAudioEngine + AVAudioUnitSampler. Looks for Apple's gs_instruments.dls (:22-25), or loads a user-chosen .sf2/.dls. |
| AI help kept separate | Services/OllamaService.swift; VM:259-311 | OllamaService imports only Foundation and Security. Its system prompt says "You cannot send MIDI, approve an imported arrangement or initiate music playback." (:170). askAI is refused while playback is running (VM:266-269). Nothing in the AI path calls PlaybackEngine, KronosMIDI or PianoAudio. |

## 3. What this Linux box can check

- Host: Debian GNU/Linux 13 (trixie), x86_64, running as uid 1000 (not root).
- Tool check: swift, swiftc, xcodebuild, plutil, xcrun and clang were all "not found". gcc, python3 and unzip are present.
- There is no Package.swift and no Linux-compatible SwiftPM target. MIDIFileDecoder.swift imports only Foundation, so it is pure Swift and could run on Linux Swift. But no Swift toolchain is installed, and I did not install one (no sudo; read-only day). **So I ran no swift build or swift test here.**
- **What cannot be built or run here:** the Xcode project (xcodebuild), the SwiftUI UI, CoreMIDI, AVFoundation/AVAudioUnitSampler, Security/Keychain and UniformTypeIdentifiers. These all need macOS and Xcode. The parser smoke test cannot be compiled here either, because swiftc is missing.
- What I could verify here: git history, GitHub metadata (read-only), CI logs, the CI-built artifact (file type and plist), and a manual source review.

## 4. Status with evidence

| Item | Label | Evidence |
|---|---|---|
| Native macOS build of main 2030528 | **tested** (compiled on GitHub-hosted macOS 15 / Xcode 16.4 CI; unsigned universal debug .app) | CI run 45687572962 "BUILD SUCCEEDED"; artifact 15056668373 |
| MIDI parser smoke test | **tested** (CI only; one format-0 fixture, one truncation case, the four-note test) | Log line "MIDI PARSER SMOKE TEST PASSED"; Tests/MIDIParserSmoke/main.swift:10-44 |
| Installed or launched on the MacBook Neo | **no evidence** | No release, no install record, no checkpoint. README:35: "a Mac/Xcode build and physical KRONOS behavior must be tested locally" |
| Physical MIDI with the Korg KRONOS | **no evidence; not physically accepted** | No record in LXRION-Memory or the repo. registry/projects.json:108: "physical acceptance separate". README:35: "Do not use in worship until all note, timing, PA, emergency-stop, and chord sustain behavior are verified." |
| Local sampler sound | **not verified** | Depends on a system DLS or a licensed bank (README:29). None is bundled in the artifact. |
| Approved-playback and AI-separation behavior | **source-reviewed only** (this audit); not tested at runtime | Section 2 feature map |

### Unresolved acceptance items
1. Launch and runtime check of the app on the actual MacBook Neo, by Lee. The CI artifact is unsigned, so Gatekeeper may block it and it may need a local Xcode build or signing with a Personal Team (README:17).
2. Physical USB-MIDI connection MacBook Neo → KRONOS (USB-C to USB-B), and KRONOS discovery and selection in the app (ContentView.swift:817-820).
3. Four-note test on the KRONOS: correct notes, channel 1, low level on the KRONOS and PA.
4. Timing and tempo accuracy, and tempo changes in imported files.
5. Sustain (CC64) and chord behavior on the KRONOS.
6. Pause, resume and STOP ALL NOTES (Escape), including all-notes-off and all-sound-off reaching the KRONOS. Emergency hardware-mute route (README:35).
7. Disconnect behavior: unplugging the KRONOS mid-play should produce the "MIDI output failed" error and silence (PlaybackEngine.swift:68-75).
8. Mac sampled-piano output: whether a sound bank loads on the MacBook Neo, and which licensed bank is approved.
9. Approval gate at runtime: an imported arrangement cannot play until approved, and revoking approval blocks it.
10. Licensed or public-domain arrangement material for hymn testing. None is in the repo (README:26, 37).
11. Parser coverage gaps: format 1 and multi-track, tempo changes, CC64, note-on with velocity 0, format 2 and SMPTE rejection are not covered by the smoke test.
12. Minor: open dependabot PR #1 (checkout v4→v7) awaits review. The CI log warns that Node 20 actions are deprecated. Merging is Lee's decision.

## 5. Backlog (profile 13.8 contract format)

All tasks are **proposed**. None has been dispatched. Host names below are the intended hosts; the Linux box is the only host I verified.

### Task A — FIRST ELIGIBLE (can be done on this Linux box, no hardware, no approval)
    parent_task_id: CCBC Pianist 14.10 first action — confirm existing build/physical MIDI status and unresolved acceptance, no new app
    task_id: CCBC-PIANIST-A-ACCEPTANCE-PACK
    project: ccbc-pianist (registry id ccbc-pianist; separate church music application)
    team_lead: CCBC Pianist Lead (Music Technology Lead)
    worker_role: Physical integration / QA worker
    provider: Bounded background executor worker on the shared Linux box (git, gh read-only, python3)
    objective: Produce a review-ready physical acceptance test protocol and evidence sheet for the MacBook Neo + Korg KRONOS, plus an offline, labelled set of original/synthetic SMF fixtures for the later parser-coverage task.
    context_refs: OWNER-OPERATING-PROFILE v1.3 sections 2, 13.8, 14.10, 14.17; AGENTS.md; registry/projects.json ccbc-pianist; /workspace/teams/ccbc-pianist/reports/2026-12-13-status-audit.md
    host_os: Shared Linux box, Debian 13 x86_64 (no Swift, no Xcode)
    source: LeeRoberts-FA/CCBC-pianist main 203052832737af36549019756ced44b4254c9938 (read-only clone)
    existing_work: CI run 45687572962 built main and passed the parser smoke test; this audit lists unresolved items 1-12. Do not re-audit CI.
    write_scope: Only /workspace/teams/ccbc-pianist/acceptance/ (protocol .md, evidence sheet .md, fixtures/*.mid, fixtures/manifest with SHA-256 and expected outcome). No writes to either repo, no branches or PRs.
    allowed_tools: Read-only git/gh, file reads, python3 for generating and checking fixture bytes. No installs, no sudo.
    prerequisites: This audit report. No approval needed (documents and synthetic data only).
    budget: Existing box compute only; no cost; about 1-2 hours.
    acceptance: (1) The protocol covers unresolved items 1-10, each with steps, expected result, pass/fail field, evidence to capture, and the safety rule of low level plus hardware mute. It marks every physical step "requires Lee or church operator approval". (2) The fixtures are synthetic or original only, with no copyrighted hymn material. They include format 0, format 1 multi-track, a tempo change, CC64 on/off, note-on velocity 0, running status, and malformed cases (truncated, format 2, SMPTE division, bad header). (3) python3 independently parses each fixture header/track and confirms the manifest labels (format, track count, division). (4) The worker states plainly that the fixtures were NOT run through MIDIFileDecoder, because there is no Swift on Linux.
    owner_gate: None to prepare. Running any step on the MacBook/KRONOS needs Lee or church operator approval, and must not be scheduled on a Sunday.
    next_action: Draft acceptance/PROTOCOL.md from README:28-37 and ContentView.swift:816-850.
    failure_handoff: Save partial files and a note in /workspace/teams/ccbc-pianist/acceptance/, with no side effects outside it; return to the CCBC Pianist Lead.
Why unfinished: there is no acceptance checklist or physical test evidence in the repo or records. The repo has no docs folder beyond README.md, and the smoke test covers only one format-0 case (Tests/MIDIParserSmoke/main.swift:10-25).

### Task B — parser and playback coverage (needs macOS CI or a Swift toolchain to run)
    parent_task_id: CCBC Pianist 14.10 first action
    task_id: CCBC-PIANIST-B-PARSER-COVERAGE
    project: ccbc-pianist
    team_lead: CCBC Pianist Lead
    worker_role: MIDI / audio engineer
    provider: Bounded worker; verification through the existing GitHub Actions macos-15 workflow on a review branch, or a Mac with Xcode
    objective: Extend Tests/MIDIParserSmoke to cover format 1/multi-track, tempo changes, CC64, note-on velocity 0, and rejection of format 2, SMPTE and malformed files, using Task A's fixtures.
    context_refs: Profile 14.10 MIDI/audio engineer row; README:22; MIDIFileDecoder.swift
    host_os: GitHub-hosted macOS 15 runner (verified in CI logs) or Lee's Mac; not the Linux box
    source: LeeRoberts-FA/CCBC-pianist main 2030528
    existing_work: Smoke test added in 7f540bf; CI runs it before xcodebuild (scripts/verify.sh:8-14).
    write_scope: A new branch only: Tests/MIDIParserSmoke/**, optional Tests/fixtures/**. Do not change app source unless a real defect is found, and then only as a separate reviewed change. Draft PR only; never merge or push to main.
    allowed_tools: git branch, swiftc on macOS, gh for draft PR. Pushing a branch triggers CI on pull_request.
    prerequisites: Task A fixtures. Lead approval to open a branch or draft PR (not on Sunday).
    budget: Existing free CI minutes; no cost.
    acceptance: CI log shows all new cases pass or fail with exact output; any decoder defect is reported with the fixture and observed output; draft PR left for review.
    owner_gate: Merging needs Lee. No hardware.
    next_action: After Task A, review fixtures and draft the extended smoke test.
    failure_handoff: Leave the branch unmerged with the failing log; report to the lead.
Why unfinished: the smoke test checks only format 0, running status and truncation (main.swift:10-44). The format 1, tempo-map and CC64 claims in README:22 have no test.

### Task C — static review of the approval gate and AI/MIDI separation
    parent_task_id: CCBC Pianist 14.10 first action
    task_id: CCBC-PIANIST-C-GATE-AI-REVIEW
    project: ccbc-pianist
    team_lead: CCBC Pianist Lead
    worker_role: SwiftUI application engineer
    provider: Bounded worker on the Linux box (source reading only)
    objective: Produce a traceable review of every code path that can start playback or send MIDI, showing that the approval gate and the AI separation hold, and list any UI, import or control defects with file:line.
    context_refs: Profile 14.10 SwiftUI engineer row; registry boundary "approved MIDI playback only"; README:23-25
    host_os: Shared Linux box
    source: LeeRoberts-FA/CCBC-pianist main 2030528
    existing_work: This audit's feature map (section 2).
    write_scope: Only /workspace/teams/ccbc-pianist/reviews/. No repo writes.
    allowed_tools: Read-only file reads, grep.
    prerequisites: None. No approval needed.
    budget: No cost; about 1 hour.
    acceptance: A table of each call to engine.start / midi.send with its guard conditions and file:line; confirmation that OllamaService has no reference to playback or MIDI types; a defect list labelled "source-reviewed, not runtime-tested".
    owner_gate: None.
    next_action: Trace play(), importHymn, setApproval and askAI.
    failure_handoff: Partial review saved in reviews/; report to the lead.
Why unfinished: separation is claimed in README:25 and the prompt text, but no review record exists. This is optional and lower priority than Task A; it can run in parallel because its write scope does not overlap.

### Task D — MacBook Neo install and launch check (needs Lee's Mac)
    parent_task_id: CCBC Pianist 14.10 first action
    task_id: CCBC-PIANIST-D-MAC-LAUNCH
    project: ccbc-pianist
    team_lead: CCBC Pianist Lead
    worker_role: SwiftUI application engineer
    provider: Lee on the MacBook Neo (agents must not access Lee's machines without his approval)
    objective: Build or open CCBCPianist 2030528 on the MacBook Neo, launch it, and record the Xcode version, launch result, sampler bank status text, and the MIDI destination list with no KRONOS attached.
    context_refs: README:9-17, 28-29; CI artifact 15056668373
    host_os: MacBook Neo, macOS (version unknown)
    source: main 2030528 or CI artifact CCBCPianist-macOS-debug-unsigned from run 45687572962
    existing_work: CI compile succeeded; no local run recorded.
    write_scope: Lee's Mac only, by Lee. The worker may only prepare instructions (part of Task A).
    allowed_tools: Xcode on the Mac.
    prerequisites: Lee's availability on a non-Sunday; his choice of local build vs unsigned artifact.
    budget: Lee's time; no cost.
    acceptance: Screenshot or note of the running app with version, pianoStatus text and MIDI list.
    owner_gate: Lee must perform or approve it.
    next_action: Include this as steps 1-3 of the Task A protocol.
    failure_handoff: Record the exact error; report to the lead.
Why unfinished: unresolved items 1 and 8; no install record.

### Task E — physical KRONOS MIDI test (needs Lee or church operator approval)
    parent_task_id: CCBC Pianist 14.10 first action
    task_id: CCBC-PIANIST-E-KRONOS-PHYSICAL
    project: ccbc-pianist
    team_lead: CCBC Pianist Lead
    worker_role: Physical integration / QA worker, with the MIDI / audio engineer reviewing results
    provider: Lee or the church operator at the instrument
    objective: Run the approved protocol: KRONOS discovery, four-note test at low level, timing, sustain/chord behavior, pause/resume, STOP ALL NOTES / Escape, disconnect handling, and the hardware-mute fallback.
    context_refs: Profile 14.10 physical integration row; README:31-35; ContentView.swift:816-820, 850
    host_os: MacBook Neo + Korg KRONOS over USB-C to USB-B
    source: main 2030528
    existing_work: None recorded.
    write_scope: Evidence sheet from Task A; no code changes during the test.
    allowed_tools: The app's four-note test and approved test material only.
    prerequisites: Task A protocol; Task D launch; Lee or church operator approval; a non-Sunday time outside worship.
    budget: Lee/operator time; no cost.
    acceptance: Completed evidence sheet with pass/fail for each item, photos or video if Lee provides them, and Lee's acceptance decision.
    owner_gate: **Required.** Physical MIDI test; Lee or church operator approval.
    next_action: Wait for Task A, then route the approval request through Grok.
    failure_handoff: Stop, use hardware mute, record what happened; report to the lead.
Why unfinished: no physical test record exists anywhere (section 1).

## 6. Commands run (exact) and results

    mkdir -p /workspace/teams/ccbc-pianist/reports
    gh auth status                                  -> logged in as LeeRoberts-FA
    command -v swift || echo "swift: not found"     -> swift: not found
    gh repo clone LeeRoberts-FA/LXRION-Memory       -> cloned
    gh repo clone LeeRoberts-FA/CCBC-pianist        -> cloned
    git -C <repo> log / branch -a / ls-files         -> inventory above
    grep/sed on AGENTS.md, MEMORY.md, OWNER-OPERATING-PROFILE.md, checkpoints, registry
    git log --all (CCBC-pianist)                    -> 30 commits; main 2030528
    gh repo view / gh pr list --state all / gh issue list --state all / gh run list --limit 50 / gh workflow list --all / gh api .../actions/artifacts / gh release list
                                                    -> public repo; PR #1 open; 0 issues; 28 runs (24 success, 4 failure); 21 artifacts; 0 releases
    gh run view 45687572962 --log > evidence/run-45687572962.log   -> MIDI PARSER SMOKE TEST PASSED; ** BUILD SUCCEEDED **
    gh run view 45687900512 --log                   -> smoke passed; BUILD SUCCEEDED
    gh run view 44108344306 --log                   -> BUILD FAILED; cannot find 'OllamaConnection' in scope
    gh run download 45687572962 -n CCBCPianist-macOS-debug-unsigned -D evidence/artifact-45687572962 -> rc=0
    file .../Contents/MacOS/CCBCPianist             -> Mach-O universal binary (x86_64, arm64)
    sha256sum .../Contents/MacOS/CCBCPianist        -> 29d8f653f11b84a285af32dfa9125567929e0c98b358b395ea0bf52b5933de32
    for t in swift swiftc xcodebuild plutil xcrun clang ...; do command -v $t; done -> swift/swiftc/xcodebuild/plutil/xcrun/clang not found
    No swift build or swift test was run, because Swift is not installed.

Both clones are clean (git status shows no changes).
