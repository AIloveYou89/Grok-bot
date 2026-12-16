---
name: transcript-healthcheck
description: >-
  Use when auditing Grok Bot fleet transcripts for user friction and proposing
  new skills, bots, or routines; also when the transcript-healthcheck routine
  fires.
---
# Transcript healthcheck

Find real user friction in Grok Bot chats over a time window and propose small fixes. Evidence first, quiet when there is nothing. Never create anything until the user picks.

## Window

From the end of the last successful run (find it in your own chat: the last healthcheck report) to now. If unknown, the last 24 hours. State the window once in the report.

## Corpus

Read chats with the ReadTranscript tool, not files on disk.

1. Your own sessions in the window.
2. Each teammate bot: try ReadTranscript with in=<agent id> once. If it is refused (routine runs often cannot read other bots), skip the rest of the fleet. Do not retry, and do not report it as friction; mention it in one line only if it changed since the last report.
3. Skip bots with no user messages in the window.

If more than three bots are readable, fan out parallel miners, one slice each; keep only their findings.

## What counts as friction

- correction or frustration: "sai", "không phải", "anh đã bảo", "stop", "wrong", "i said", "undo"
- the same instruction given twice
- the user doing work a bot should own
- a bot asking something an experiment could settle
- a failed or blocked step (tool error, machine offline, usage limit, auth)
- a thread the user abandoned
- a message a bot sent that never reached the user

One-off hiccups that were already fixed in the same chat are not friction.

## Do not repeat

Before proposing, read your last 3 healthcheck reports. Do not re-propose anything already proposed, picked, built, or skipped. Pending picks get one line total ("còn N đề xuất cũ đang chờ"), not a re-list.

## Report

- At most 3 friction bullets, each with its evidence (quote or paraphrase plus time).
- At most 3 proposals, each tagged skill | bot | routine, saying which friction it fixes.
- The user picks by number; offer to build only after that.

If there is no new friction and no new proposal, send nothing. Never send filler like "(no change.)" or "mọi thứ ổn".
