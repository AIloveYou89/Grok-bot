---
name: routine-healthcheck
description: >-
  Use when auditing Grok Bot routines for token waste, offering a fleet routine
  checkup, or before creating a new standing routine; also when the
  routine-healthcheck routine fires.
---
# Routine healthcheck

Find routines that waste tokens or never help, and propose fixes. Do not edit another bot's routines unless the user says to.

## What to scan

1. Your own routines: ListRoutines, then UpdateRoutine get on each to read the saved prompt, schedule, timing and last run.
2. Other bots: you cannot list their routines directly. Try ReadTranscript with in=<agent id> once per teammate and look at their routine wakes and reports in the last 7 days. If it is refused, skip the fleet without retrying and say so in one line only if that changed since the last report.

## Flags

- **Too frequent.** Denser than the value needs (more than hourly, or round the clock and weekends for office work). Suggest the coarsest useful schedule in the user's weekday hours, or an event trigger when one exists.
- **Noisy empty runs.** Reports that say nothing changed, or a prompt with no stay-quiet rule.
- **Wasted scope.** A prompt step that always fails or is always skipped (for example reading something the run is never allowed to read). Cut it.
- **Failing.** Same error or auth block on two or more runs, or runs skipped by a usage limit.
- **Dead or duplicate.** Paused for good, the same job on two bots, or a finite watch past its end.
- **Long chat.** A standing sweep living on a bot whose chat is already long; suggest a small dedicated bot.

## Do not repeat

Read your last 2 routine-healthcheck reports. Do not re-flag something the user already declined or that is already fixed.

## Report

One short list: bot, routine, flag, evidence, suggested fix. At most 5 items. The user picks by number before anything changes.

If nothing is flagged, send nothing. Never send filler like "(no change.)".
