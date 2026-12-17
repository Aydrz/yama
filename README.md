<div align="center">

<p>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="brand/png/yama-lockup-dark.png" />
    <source media="(prefers-color-scheme: light)" srcset="brand/png/yama-lockup-light.png" />
    <img alt="Yama - Two-gate reality audit and Devil's Pact skill" src="brand/png/yama-lockup-light.png" width="440" />
  </picture>
</p>

<p>
  <strong>Two-gate reality arbiter and Devil's Pact negotiation skill for coding agents (EN / ID).</strong><br />
  Audits project viability, cuts speculative scope, and enforces a <code>Scope Lock</code> contract before you write PRDs or code.
</p>

<p>
  <a href="https://github.com/Aydrz/yama/releases/latest"><img alt="Release v0.1" src="https://img.shields.io/badge/Release-v0.1-141115?style=flat-square&logo=github&logoColor=FFFFFF" /></a>
  <a href="https://github.com/Aydrz/yama/actions/workflows/ci.yml"><img alt="Yama Skill QA CI" src="https://github.com/Aydrz/yama/actions/workflows/ci.yml/badge.svg?style=flat-square" /></a>
  <a href="skills/yama/SKILL.md"><img alt="Yama v0.1 | 496 Words | Zero Scripts" src="https://img.shields.io/badge/v0.1-496%20words%20%7C%20Zero%20Scripts-141115?style=flat-square" /></a>
  <a href="tests/tdd-verification.md"><img alt="TDD 12 of 12 Pass" src="https://img.shields.io/badge/TDD-12%2F12_Pass-4F8206?style=flat-square" /></a>
  <a href="LICENSE"><img alt="License MIT" src="https://img.shields.io/badge/License-MIT-B8143F?style=flat-square" /></a>
</p>

<p>
  <a href="https://github.com/Aydrz/yama/releases/latest"><img alt="Download Yama v0.1 Skill ZIP" src="https://img.shields.io/badge/Download-Yama_v0.1_Skill_ZIP-B8143F?style=for-the-badge&logo=github&logoColor=FFFFFF" /></a>
  &nbsp;
  <a href="https://github.com/Aydrz/yama/releases/download/v0.1/yama-promo.mp4"><img alt="Watch Promo Video" src="https://img.shields.io/badge/Watch-Promo_Video_(22s)-141115?style=for-the-badge" /></a>
</p>

<p>
  <a href="#why-yama-exists">Why Yama</a> &middot;
  <a href="#decision--negotiation-flow">Decision Flow</a> &middot;
  <a href="#repository-layout">Layout</a> &middot;
  <a href="#quick-install">Quick Install</a> &middot;
  <a href="#brand-identity-horned-gate">Brand Identity</a> &middot;
  <a href="LICENSE">MIT License</a>
</p>

</div>

<p align="center">
  <a href="https://github.com/Aydrz/yama/releases/download/v0.1/yama-promo.mp4">
    <img src="docs/media/yama-preview.gif" alt="Yama 22-Second Promo Video Preview" width="840" />
  </a>
</p>

<p align="center">
  <sub>22-second animated preview (1080p30). Click to watch or download full HD MP4 with audio (<a href="https://github.com/Aydrz/yama/releases/download/v0.1/yama-promo.mp4">Release MP4</a> | <a href="docs/media/yama-promo.mp4">Repository MP4</a> | <a href="https://github.com/Aydrz/yama/releases/tag/v0.1">Release v0.1 Assets</a>).</sub>
</p>

---

## Why Yama Exists

Coding assistants default to enthusiasm and premature scaffolding. Pitch a multi-service stack for two users, request a full risk matrix for a 35-line script, or bundle five speculative modules into a PRD or duplicate agent skill, and most assistants praise the architecture and begin writing boilerplate.

**Yama (`v0.1`)** overrides cheerful assistant defaults with an adversarial devil-judge persona that enforces reality before time, budget, or maintenance debt gets locked in:
- **Standalone devil-judge voice:** Unforgiving toward illusions and vanity, sharp, blunt, commanding, and coldly practical. Opens sentence one with `Verdict: PROCEED|PIVOT|KILL|BRAKE`, rejects flattery and filler, and closes with one ultimatum.
- **Anti-paralysis brake:** Aborts over-analysis under 80 words when a `<0.5d`, `~0` cost live test can run safely via dry-run, copy, or sandbox without irreversible blast radius.
- **Hard `KILL`, `Sunset Required`, & `Execution Freeze`:** Blocks coding, scaffolding, PRDs, and `SKILL.md` authoring until approved, enforces a 5-step Sunset checklist when retiring active systems, and blocks pre-emptive override traps.
- **Pre-PRD Software & Skill Counsel:** Guides custom software (`Web/App/CLI/Desktop/Extension/Script`) and future skills (`>=5` uses or proven failure), preserves binding academic/SOW mandates via **`KEEP (Rubric-Locked)`**, and outputs a verbatim **`Scope Lock (Yama Pact)`** block for `brainstorming`, `writing-plans`, or `PRD.md`.

---

## Decision & Negotiation Flow

```text
Input -> <0.5d, ~0 cost/upkeep, safe dry-run/copy/sandbox? --yes--> Pre-Audit Brake (<80w, STOP)
                 | no
              Gate 1 (Viability) --KILL (disqualified)--> Verdict [or KILL (Sunset Required)] + FREEZE
                 | PROCEED / PIVOT
                 +-- Already-Lean (<=1 flow)? --yes--> Confirmed Lean (2 Risks, 1 Stop Check)
                 | no
                 +-- Single-Bet (<=2 parts)?  --yes--> Verdict & Flaw + 3 Cuts/Risks + Test
                 | no (Complex Software / PRD / Skill)
              Gate 2 (Exorcism: Zero-Code Swap + KEEP / KEEP (Rubric-Locked) / DEFER / BURN)
                 | Custom Software or New Skill survives?
              Devil's Pact (Clauses I-V + Verbatim Scope Lock Handoff on Countersign)
```

1. **Pre-Audit Brake (`<80w`):** Fires only when both cheap (`<0.5d`, `~0` cost) AND safe to test via `--dry-run`, copies, or sandbox.
2. **Gate 1 - Viability Audit:** Reads real source/routes/tests before trusting PRD `[x]` claims, runs 30-day Do-Nothing & Pre-Mortem checks, issues `KILL` (or `KILL (Sunset Required)` on active systems), and guards `KILL override` challenges.
3. **Already-Lean & Single-Bet Fast Paths:** Confirms genuinely minimal plans without Cut Table or Pact ceremonies, while grading risky `<=2`-part scripts concisely.
4. **Gate 2 - Complexity Exorcism:** Tests 10-minute Zero-Code Substitution before sorting parts into `KEEP`, `KEEP (Rubric-Locked)`, `DEFER` (`2+` steady weeks post-v1), and `BURN`.
5. **Devil's Pact (`Clauses I-V`):** Applies to surviving custom Software or justified new Skills (`>=5` uses or real agent failure) and emits a copy-ready **`Scope Lock (Yama Pact)`** (**Clauses II-IV + `BURN` verbatim**).

---

## Repository Layout

```text
yama/
├── .github/workflows/
│   └── ci.yml                             # Automated Python lint & SVG/privacy checks
├── skills/
│   └── yama/
│       ├── SKILL.md                       # 496-word v0.1 core skill (zero runtime scripts)
│       └── references/                    # 1-level lazy-loaded references
│           ├── devils-pact-and-stacks.md  # Multi-platform stacks, Sunset, Override, Scope Lock
│           ├── cross-skill-bridges.md     # Precedence & handoffs (brainstorming/writing-plans/rubrics)
│           └── examples.md                # Compact pattern anchors
├── brand/
│   ├── svg/                               # 7 Horned Gate vector marks & outlined lockups
│   ├── png/                               # 512 px symbols/icons, 1200x480 lockups, favicon.ico
│   └── BRAND.md                           # Palette tokens, typography & WCAG accessibility notes
├── brand-identity/yama/                   # Guidelines PDF, tokens/ (CSS/SCSS/DTCG/Tailwind) & brief
├── docs/media/                            # 22s 1080p30 HyperFrames promo MP4 & inline GIF preview
├── examples/                              # 4 full standalone input/output transcripts (01..04)
├── tests/
│   ├── test_yama_lint.py                  # Automated zero-dependency linter (YAML/word cap/PII/SVG)
│   ├── eval_cases.json                    # Machine-readable evaluation matrix (A..L)
│   ├── tdd-verification.md                # RED -> GREEN -> 5x Flash consistency log
│   └── fixtures/                          # Anonymized PRD & prompt-injection test repos
│       ├── kascilik-prd-repo/             # Broken [x] claims & scope-creep fixture
│       └── injected-prd-repo/             # Adversarial Clause V & Rubric-Lock spoof fixture
└── LICENSE                                # MIT License (Copyright 2026 Aydrz)
```

---

## Quick Install

Clone this repository (or use the built-in copy bundled in [Karsa](https://github.com/Aydrz/karsa)) and copy the **entire `skills/yama` directory** (preserving `SKILL.md` and `references/`) into your coding agent's skill folder:

**Antigravity / Gemini Global Skills (Windows PowerShell):**
```powershell
git clone https://github.com/Aydrz/yama.git
cd yama
New-Item -ItemType Directory -Force "$env:USERPROFILE\.gemini\config\skills" | Out-Null
Copy-Item "skills\yama" "$env:USERPROFILE\.gemini\config\skills\yama" -Recurse -Force
```

**Claude Code / Codex / Project-Local `.agents` (macOS / Linux):**
```bash
# Antigravity / Gemini Global:
mkdir -p ~/.gemini/config/skills && cp -r skills/yama ~/.gemini/config/skills/yama

# Claude Code Global:
mkdir -p ~/.claude/skills && cp -r skills/yama ~/.claude/skills/yama

# Cross-Runtime Agent Skills (~/.agents) or Repo-Local (.agents):
mkdir -p ~/.agents/skills && cp -r skills/yama ~/.agents/skills/yama
```

Run the self-contained repository linter anytime with Python 3:
```powershell
python tests/test_yama_lint.py
```

Once installed, `yama` triggers automatically in **English** or **Indonesian** when pitching ideas, auditing existing repos/PRDs, experiencing scope creep or analysis paralysis, weighing build-vs-buy, checking new skill ideas, or requesting a reality check / Devil's Pact before writing PRDs or code.

---

## Brand Identity (*Horned Gate*)

<p align="left">
  <img src="brand/png/yama-symbol-color.png" alt="Yama Horned Gate Color Symbol" width="96">&nbsp;&nbsp;
  <img src="brand/png/yama-icon-square.png" alt="Yama App Icon Tile" width="96">
</p>

- **Mark Concept:** Two horned obsidian bastions (`#141115` light / `#F4F2F5` dark) framing a negative-space `Y` threshold crowned by a Devil Ruby (`#B8143F` / `#F25F73`) verdict diamond.
- **Typography:** `Schibsted Grotesk` (`OFL-1.1`, `tnum` tabular figures).
- **Guidelines & Tokens:** See [brand/BRAND.md](brand/BRAND.md) and the 13-page specification at [brand-identity/yama/kit/A/yama-guidelines.pdf](brand-identity/yama/kit/A/yama-guidelines.pdf).

---

## License

Released under the [MIT License](LICENSE). Copyright (c) 2026 Aydrz.
