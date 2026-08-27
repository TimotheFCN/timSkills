---
name: t3-resume-timers
description: List, schedule, or stop one-shot timers that resume an existing T3 Code thread after a provider usage limit resets. Use when the user asks to manage a timed T3 thread continuation on this machine. Do not use for general reminders or recurring jobs.
---

# T3 resume timers

Use `scripts/manage-timers` for every operation. Do not recreate its `systemd` or T3 API calls by hand.

The thread reference must have the form `environment-id/thread-id`, for example:

```text
7a231315-e324-4511-bfec-1cca79e43286/7a68e8de-95cd-4a4e-ae39-5e659c186f42
```

Timers are one-shot and persistent across reboot. The helper checks that the environment ID matches this machine and that the thread exists before scheduling. It sends this fixed message when the timer fires:

```text
The usage limit has reset. Resume work from where you stopped.
```

## List timers

Run:

```bash
scripts/manage-timers list
```

Report each timer's ID, status, activation time, and thread reference. Include fired and failed timers until the user stops them.

## Set a timer

The user must provide a thread reference and activation time. If either is missing or the time is ambiguous, ask for the missing value. Otherwise run:

```bash
scripts/manage-timers set '<environment-id>/<thread-id>' '<absolute date and time>'
```

Use `Europe/Paris` when the user gives a local time without a timezone. Pass an explicit timezone in the value sent to the helper, for example `2026-08-28 09:00:00 Europe/Paris`. The helper rejects recurring calendar expressions and past dates.

After scheduling, report the timer ID and the interpreted activation time. Repeating the same thread and activation time is safe and returns the same timer.

## Stop a timer

Use the timer ID returned by `list` or `set`:

```bash
scripts/manage-timers stop '<timer-id>'
```

If the user identifies a timer ambiguously, list timers and ask which timer ID to stop. Stopping removes only that timer's managed user units and metadata.

## Constraints

- Treat setting and stopping as mutations authorized by the user's direct request. Listing is read-only.
- Do not alter the fixed resume message unless the user explicitly asks to change the skill itself.
- Do not schedule a timer for a different T3 environment.
- If the helper fails, report its error. Do not bypass its validation with direct `systemctl`, database, or HTTP edits.
