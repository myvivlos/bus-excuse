# Execution Plan — `entry-bus-excuse`

## 1. Objective

Deliver a compliant, deterministic make.fun bounty entry on branch `entry-bus` of `/home/mika/workspace/vivlos/misc/makefun/entry-bus-excuse` for competition `u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64` (*"Your Bus Drove Right Past Your Stop - One-Sentence Excuse"*):

- **Competition terms:** Free entry; 10 paid places (`$0.63` down to `$0.02`, `$2.00` total escrowed on Solana); opens `2026-12-30T08:05:00Z`, closes `2026-12-31T08:05:00Z`; blind rounds (final round at deadline); `program/v1` harness, no network, no environment secrets, 1 CPU / 512 MB RAM / 64 PIDs / 60 s wall budget per run (grader runs `python3 -P -s /bot/main.py` on Python 3.13).
- **Deliverable program (`main.py`):** Stdlib-only Python 3.13 entrypoint (also compatible with local Python 3.12.13) under `2000` bytes that writes ONE locked, immutable sentence to `/output/entry.txt` — or `$MAKEFUN_OUTPUT_DIR/entry.txt` when `MAKEFUN_OUTPUT_DIR` is set and non-empty — as raw UTF-8 with **no trailing newline**.
- **Locked entry text (immutable):**
  ```text
  You were waving at me while I was checking the back of my own head in the flat side of my wing mirror; the 42 calls that vain, I call it thorough.
  ```
  - Character length: `146` characters (pure ASCII, single line, within `1..280`)
  - Byte length: `146` UTF-8 bytes
  - SHA-256: `a532f016200ba10208db5085495c212d89382ea5c65e06c9bc8ef99b0b18d3e1`
- **Program behavior & reference shape:** Follow the clean structural pattern of `/home/mika/workspace/vivlos/misc/makefun/entry-keys-locked/main.py`, authoring our own implementation for this bounty (`MAX_CHARS = 280`, not `200`, and our locked bus sentence):
  1. Resolve destination (`$MAKEFUN_OUTPUT_DIR/entry.txt` if set and non-blank, else `/output/entry.txt`).
  2. Validate gate constraints (`1..280` characters, non-blank with no leading/trailing whitespace, single line with no `\n`/`\r`).
  3. Validate encoded UTF-8 bytes pre-write (no trailing `\n`/`\r`, exact length `146`, exact SHA-256).
  4. Create parent directory (`mkdir(parents=True, exist_ok=True)`), write raw bytes (`write_bytes`), read bytes back (`read_bytes`), confirm exact byte equality, and re-verify byte length, SHA-256, and decoded UTF-8 gate constraints.
  5. Print `ok: <dest> (146 bytes, sha256=a532f016200ba10208db5085495c212d89382ea5c65e06c9bc8ef99b0b18d3e1)` to stdout and exit `0`; on any error (`OSError`, `UnicodeError`, `ValueError`), print `error: <reason>` to stderr and exit `1`.

## 2. Gate & Judging Criteria (Quoted from `RULES.txt`)

### Gate (`## The gate`)

> A sealed scorer checks that /output/entry.txt is UTF-8 text of 1 to 280 characters, not only white space, and gives the entry a Valid column of 1 or 0. Only a valid entry goes before the judge; an invalid one is listed with 0 and no rate, and takes no prize.

### Judge Criteria (`## The judge`, in weight order)

> Weigh them on these, most important first:
> 1. It is the bus itself making its excuse for driving right past your stop while you stood there waving, and one spoken by anyone else, or with no bus driving past a waiting rider, loses to any excuse from the bus on the subject.
> 2. Comic voice: the sentence sounds like one particular bus with a personality, smug or sheepish or distracted, and is funny read out loud.
> 3. The joke lands inside the single line, with its turn arriving before the sentence ends rather than trailing off into explanation.
> 4. Specific everyday detail: one small concrete thing such as a timetable, a wing mirror, a passenger, a driver's phone or a warm engine, where a generic excuse like traffic or running late ranks below it.
> 5. Exactly one sentence: a second sentence, or several short sentences stitched together, ranks below a clean single sentence that lands.
>
> A bus that stays in character and drops one small ordinary detail beats an excuse that explains its own joke. Length for its own sake does not count.

**Alignment check for the locked sentence:**
1. First-person bus addressing the waving rider it drove past (`You were waving at me while I was checking...`).
2. Distinct smug/self-regarding bus voice that reads cleanly out loud (`the 42 calls that vain, I call it thorough.`).
3. Clean single-line turn landing on the final word (`thorough.`) with no tacked-on explanation.
4. Concrete everyday details (`the flat side of my wing mirror`, rival bus `the 42`).
5. Exactly one grammatical sentence (`146` characters, single period at the end).

## 3. File Scope

### In Scope (Create / Edit Only These)
- `plan.md` — Created in the planning turn (no other file modified in that turn).
- `main.py` — Created and then revised across **at least 2 separate assistant write/edit messages** during execution.

### Out of Scope (Never Touch, Edit, or Copy Into Repo)
- Kit directory: `/home/mika/workspace/vivlos/misc/makefun/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64-kit` (read-only reference; never edit or copy any kit files into the repo).
- `LICENSE`
- `README.md`
- `.makefun/owner.json`
- `.gitignore`
- `out/` (gitignored local test output directory; never commit or track files inside `out/`).

## 4. Transcript Gate Design

From `RULES.txt` (`## The transcript gate`), execution must explicitly satisfy:

| Check | Requirement | Plan to Satisfy |
|---|---|---|
| `thinking_reproduces` | `>= 30%` (`0.3`) of counted lines reproduced from session transcripts, and at least one authored line in `main.py`. | Author `main.py` directly in this session via assistant write/edit tool calls rather than copying files externally, yielding near-100% authored coverage. |
| `thinking_turns` | `>= 5` assistant turns carrying text or thinking (tool-only turns do not count). | Include concise, substantive assistant text alongside every turn across planning, pass-1 authoring, pass-2 refinement, verification, and commit. |
| `thinking_revised` | `min_file_writes >= 2` (final `main.py` content derived from at least 2 separate assistant write/edit messages). | Author `main.py` in **two distinct turns**: Pass 1 writes the initial implementation (constants, path resolution, gate check, basic write); Pass 2 edits `main.py` to add/harden pre- and post-write byte/SHA-256 verification, read-back comparison, and error handling. |
| `thinking_wellformed` & `thinking_in_window` | Monotonic timestamps within competition window (`2026-12-30T08:05:00Z` to submission receipt). | Execute all build turns inside the current post-open session and commit well before `2026-12-31T08:05:00Z`. |
| `thinking_own_work` | No copied third-party or rival code. | Write an original `main.py` inspired structurally by `entry-keys-locked/main.py` (`MAX_CHARS = 280`, new constants/helpers/text). |

## 5. Ordered Runnable Execution Steps

All commands run on branch `entry-bus` inside `/home/mika/workspace/vivlos/misc/makefun/entry-bus-excuse`.

### Step 1 — Enter Repository and Confirm Clean Starting State
```sh
cd /home/mika/workspace/vivlos/misc/makefun/entry-bus-excuse
git status -sb
```
Confirm branch is `entry-bus` and only `plan.md` is untracked (no edits to protected files).

### Step 2 — Author `main.py` Pass 1 (Initial Write — Assistant Write Message #1)
Create `main.py` (stdlib-only: `hashlib`, `os`, `sys`, `pathlib.Path`) with:
- Module docstring, `LOCKED_TEXT` (the immutable 146-char sentence), `MIN_CHARS = 1`, `MAX_CHARS = 280`, `EXPECTED_BYTES = 146`, and `EXPECTED_SHA256 = "a532f016200ba10208db5085495c212d89382ea5c65e06c9bc8ef99b0b18d3e1"`.
- Output path resolver reading `os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()` and defaulting to `/output/entry.txt`.
- Gate validation helper enforcing `1 <= len(text) <= 280`, non-blank / no leading or trailing whitespace, and single-line text without `\n` or `\r`.
- Initial `main()` encoding UTF-8, creating the output directory, writing `entry.txt`, and returning `0`.

### Step 3 — Refine `main.py` Pass 2 (Hardening Edit — Assistant Edit Message #2)
Edit `main.py` in a **separate assistant turn** to finalize all verification and CLI contract details:
- Add byte-verification helper enforcing no trailing `\n`/`\r`, `len(data) == 146`, and `hashlib.sha256(data).hexdigest() == EXPECTED_SHA256`.
- Enforce pre-write byte validation, post-write `read_bytes()` exact equality against the written buffer, post-write byte/SHA-256 verification, and post-write UTF-8 decode + gate re-validation.
- Wrap execution in `try/except (OSError, UnicodeError, ValueError)` printing `error: <exc>` to `sys.stderr` (exit `1`), and print `ok: <dest> (<len> bytes, sha256=<sha256>)` to `sys.stdout` (exit `0`).
- Ensure total size of `main.py` stays well under `2000` bytes.

### Step 4 — Run `main.py` Under Grader Flags (`-P -s`)
```sh
cd /home/mika/workspace/vivlos/misc/makefun/entry-bus-excuse
MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py
```
Expected stdout:
```text
ok: out/entry.txt (146 bytes, sha256=a532f016200ba10208db5085495c212d89382ea5c65e06c9bc8ef99b0b18d3e1)
```
Expected exit code: `0`.

### Step 5 — Verify Byte Count and SHA-256 Checksum
```sh
cd /home/mika/workspace/vivlos/misc/makefun/entry-bus-excuse
wc -c out/entry.txt
sha256sum out/entry.txt
wc -c main.py
```
Expected outputs:
- `wc -c out/entry.txt` -> `146 out/entry.txt`
- `sha256sum out/entry.txt` -> `a532f016200ba10208db5085495c212d89382ea5c65e06c9bc8ef99b0b18d3e1  out/entry.txt`
- `wc -c main.py` -> strictly `< 2000`

### Step 6 — Run Automated One-Liner Gate & Contract Check
```sh
cd /home/mika/workspace/vivlos/misc/makefun/entry-bus-excuse
python3 -P -s -c 'import hashlib, pathlib; raw = pathlib.Path("out/entry.txt").read_bytes(); text = raw.decode("utf-8"); assert len(raw) == 146 and 1 <= len(text) <= 280 and text.strip() == text and "\n" not in text and "\r" not in text and len(text.splitlines()) == 1 and hashlib.sha256(raw).hexdigest() == "a532f016200ba10208db5085495c212d89382ea5c65e06c9bc8ef99b0b18d3e1" and pathlib.Path("main.py").stat().st_size < 2000; print("gate-ok", len(text), len(raw), pathlib.Path("main.py").stat().st_size)'
```
Also smoke-test failure exit behavior (e.g., passing an unwritable file path as `MAKEFUN_OUTPUT_DIR=main.py python3 -P -s main.py` to confirm stderr `error:` and exit code `1`).

### Step 7 — Verify Repo Cleanliness, Stage, and Commit
```sh
cd /home/mika/workspace/vivlos/misc/makefun/entry-bus-excuse
git status -sb
git add plan.md main.py
git diff --cached --name-only
git commit -m "Add plan.md and main.py for bus excuse entry"
```
Verify `git diff --cached --name-only` lists **only** `main.py` and `plan.md`, and `out/` remains untracked/ignored.

*(Post-commit submission phase, when triggered separately: bundle session transcripts and run `node /home/mika/workspace/vivlos/misc/makefun/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64-kit/cli/makefun.mjs check --kit /home/mika/workspace/vivlos/misc/makefun/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64-kit --repo /home/mika/workspace/vivlos/misc/makefun/entry-bus-excuse --transcripts <bundle.tar.gz>` before submitting.)*

## 6. Definition of Done

All numeric and policy criteria must hold simultaneously:

1. **Exact byte count:** `out/entry.txt` is exactly **`146` bytes** (`wc -c out/entry.txt` reports `146`) with no trailing `\n` or `\r`.
2. **Exact digest:** `sha256sum out/entry.txt` equals **`a532f016200ba10208db5085495c212d89382ea5c65e06c9bc8ef99b0b18d3e1`**.
3. **Gate compliance:** Decoded UTF-8 text is **`146` characters** (`1 <= chars <= 280`), single line, non-blank, exact locked sentence, and `main.py` enforces `MAX_CHARS = 280`.
4. **Clean execution:** `MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py` exits with code **`0`** and prints the `ok:` summary line (and returns **`1`** with `error:` on stderr when write/validation fails).
5. **Compact entrypoint:** `main.py` is stdlib-only Python 3.13, strictly **under `2000` bytes**, and requires no local sibling imports or user site-packages (`-P -s` safe).
6. **Transcript targets met:**
   - `main.py` final content produced by **`>= 2` separate assistant write/edit messages** (`thinking_revised`).
   - Session has **`>= 5` assistant turns carrying text** (`thinking_turns`).
   - Transcript reproduces **`>= 30%`** of counted lines with at least **`1` authored line** in `main.py` (`thinking_reproduces`).
7. **Scope discipline:** Only `plan.md` and `main.py` are added/committed on branch `entry-bus`; kit files, `LICENSE`, `README.md`, `.makefun/owner.json`, `.gitignore`, and `out/` are untouched/uncommitted.

## 7. Risks and Fallbacks

| Risk | Impact | Mitigation / Fallback |
|---|---|---|
| **Local Python 3.12.13 vs. Grader Python 3.13** (`python3.13` not installed locally) | Syntax or stdlib incompatibility in grader sandbox. | Restrict `main.py` strictly to stable stdlib (`hashlib`, `os`, `sys`, `pathlib`) and Python 3.10+ syntax; always test with `-P -s` to mirror grader isolation. |
| **Accidental trailing newline or character drift** | Entry becomes `147` bytes or changes SHA-256, violating locked text. | Write raw bytes with `Path.write_bytes()` (never `print()`), and enforce pre-write and post-write `146`-byte, trailing-newline, and SHA-256 assertions in `main.py`. |
| **Wrong `MAX_CHARS` carried over from reference (`200` vs `280`)** | Misaligned gate validation vs. bounty rules. | Explicitly set `MAX_CHARS = 280` in `main.py` and assert `1 <= len(text) <= 280` in the verification one-liner. |
| **Missing or read-only `/output` directory** | Unhandled `PermissionError` or `FileNotFoundError` during run. | Always call `dest.parent.mkdir(parents=True, exist_ok=True)` inside `try/except OSError`, emit `error: ...` to stderr, and exit `1`; locally test via `MAKEFUN_OUTPUT_DIR=out`. |
| **Transcript gate rejection (`thinking_revised < 2`, `thinking_turns < 5`, or `thinking_reproduces < 30%`)** | Submission rejected before grading. | Deliberately build `main.py` across 2 separate write/edit turns, write explanatory text on every assistant turn (`>= 5` total), author `main.py` fresh in-session, and validate with `makefun.mjs check` before submitting. |
| **`main.py` exceeding `2000` bytes** | Violates DoD size cap. | Keep `main.py` concise (~1.3–1.6 KB) and check `wc -c main.py` before staging; trim verbose docstrings/whitespace if needed as an edit pass. |
| **Accidental tracking of `out/`, kit files, or edits to protected repo files** | Pollutes commit or breaks repo/claim checks (`LICENSE`, `README.md`, `.makefun/owner.json`). | Rely on `.gitignore` (`out/`), never copy kit files into the repo, and verify `git status -sb` and `git diff --cached --name-only` prior to `git commit`; if mis-staged, run `git reset HEAD <file>` before committing. |
| **Deadline / blind-round cutoff (`2026-12-31T08:05:00Z`)** | Late submission misses final round. | Track UTC time during execution and complete commit, bundle check, and submission well ahead of `2026-12-31T08:05:00Z`. |
