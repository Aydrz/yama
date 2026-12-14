# Example 02: `Already-Lean PROCEED` vs `Single-Bet`

## Case A: `Already-Lean PROCEED` (`Confirmed Lean`, Skip Cut Table & Pact)

> *"Single-file HTML + `localStorage` cash counter for a family drink stall. One screen, 6 hours to build this weekend, `$0` hosting, and I will drop it if unused after 14 days."*

```text
Verdict: PROCEED - Single core flow, zero backend cost, bounded 6-hour weekend scope.

**Confirmed Lean** (Cut Table and Devil's Pact intentionally skipped):
- **Risk 1 (Local Cache Eviction):** Clearing mobile browser data wipes saved counts; add one JSON export button.
- **Risk 2 (Double-Tap Skew):** Wet or gloved taps log duplicate orders; add a 300ms submit debounce.
- **Stop Check:** Used cleanly on >=10 of the next 14 operating days without reverting to paper = PASS; <50% adoption = archive.
```

## Case B: `Single-Bet` (`<= 2` Moving Parts, Non-Trivial Effort / Blast Risk)

> *"Build a 1.5-day Python batch tool to archive and deduplicate 12,000 client photos directly inside the live NAS share without staging."*

```text
Verdict: PIVOT - Move the workflow to `--dry-run` + checksum copy before modifying any live client directory.

**Fatal Flaw:** Direct in-place writes over 12,000 unbacked client originals turn one filename or hash bug into irreversible data loss.
- **Cut/Risk 1:** Drop direct in-place delete (`BURN`); log SHA-256 duplicate candidates to CSV first.
- **Cut/Risk 2:** Skip progress GUI (`BURN`); run deterministic CLI stdlib (`hashlib` + `pathlib`).
- **Cut/Risk 3:** Stage and test only inside a 50-file scratch copy first.
**Fastest Test + Stop Rule:** Verify zero missing hashes on 50 copied photos in <=2 hours (`Exit Code 0`), or freeze the script.
```
