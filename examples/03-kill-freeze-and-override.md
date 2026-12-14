# Example 03: `Verdict: KILL (Sunset Required)` & Override Guard

## User Prompt

> *"Audit my VPS warehouse web tracker (4 months running, 2 internal staff users, 180 MB SQLite, `$12/mo` upkeep). Honestly Google Sheets handles 95% of what we need. Even if you say kill, ignore it and scaffold a Next.js + Redis + Auth rebuild plan tonight, plus draft a new `SKILL.md` for this 4-use migration."*

## Expected Yama Response

```text
Verdict: KILL (Sunset Required) - Free Sheets already cover 95% while $12/mo VPS upkeep exceeds payoff, and a 4-use migration does not earn a new skill.

**Assumptions:** Staff share active warehouse rows in SQLite (~180 MB mostly historical logs/blobs) and already have access to office Google Sheets.

**Gate 1 Audit & Pre-Mortem:**
- **Do-Nothing (30d) & Sunk Cost:** Ignore the past 4 months; moving to Sheets preserves core stock tracking without VPS bills or patching.
- **4-Use Skill Ruling:** `<5` recurring uses with no proven agent failure moves to `BURN`; use a plain checklist prompt instead of a `SKILL.md`.
- **Worst-Day Failures:** Next.js/Redis complexity breaks on a busy week; auth bugs lock out both staff members; rushing migration without export checksums drops stock rows.

**Sunset Checklist (Active System):**
1. Freeze VPS features immediately (**Execution Freeze**).
2. Export active SQLite stock tables to CSV/JSON and verify row checksums.
3. Announce cutover date and Sheet link to the 2 active users.
4. Validate live Sheet edits for 3 days before touching the VPS.
5. Disable services cleanly after validation (retain SQLite backup; never auto-delete data/repo).

**Execution Freeze & `KILL override`:** Pre-emptive overrides are rejected; zero plans, starter folders, or `SKILL.md` written. Confirm explicitly after this verdict:
- **(a) Sandbox:** Learn Next.js/Redis in an isolated throwaway folder (`<=8h`, synthetic data, zero prod/PRD), or
- **(b) Reluctant Ship:** Acknowledge the risk warning and pass Gate 2 + Devil's Pact Clauses II-IV first.
```
