# Drafts log for @TranMinh230 daily original posts

## 2026-12-11 (Fri), "5 rules every agent PR follows before merge"
Image: /workspace/x-daily-posts/x-post-2026-12-11.png
Sources: AIloveYou89/one-brain PRs #25, #26, #27, #28, #29 (merged Dec 9–10, 2026); review-gate rule from #16
Status: drafted, sent to Minh to review (not posted)

5 rules every PR from my Claude Code agents follows before merge:

1. Tests before AND after (38/38 → 38/38)
2. Backup + one-line undo
3. States what it touches + next run
4. A second model reviews. Any 🔴 blocks it
5. Fix the root cause, not the symptom

5 PRs merged in 48h.

## 2026-12-12 (Sat), "End-of-turn checks my Claude Code agents run"
Image: /workspace/x-daily-posts/x-post-2026-12-12.png
Sources: AIloveYou89/one-brain PR #30 (merged Dec 12, 2026: long-function + copied-block warnings, 107 tests / 106 pass / 1 skip, 0.060–0.066s per edit turn), PR #20 (merged Dec 8, 2026: end-of-turn checker, warn-only, gap: Codex edits)
Status: drafted, sent to Minh to review (not posted)

End-of-turn checks my Claude Code agents run:

1. Swallowed errors
2. Hard-coded machine paths
3. Python fn >80 lines or >25 branches
4. 6-line block copied twice
5. Old debt baselined, only NEW breaks flagged

Warns, never blocks. ~0.06s/turn.
Gap: Codex edits not covered yet.
