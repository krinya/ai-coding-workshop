# Recipe collector

The app we build live in the workshop, on this `recipe-collector` branch.

**Paste a recipe in any language. The local AI turns it into one standard format — English, metric
units — and you keep it in your own collection, or share it with everyone.**

## Who uses it

A small group — a family, a team, a workshop room. An admin creates each account and hands over the
password; there is no sign-up and no email.

## What version 1 does

1. Sign in with a username and password ([#11](https://github.com/krinya/ai-coding-workshop/issues/11) — built before the workshop).
2. Paste recipe text, press **Format**, check the result, save it ([#13](https://github.com/krinya/ai-coding-workshop/issues/13), [#14](https://github.com/krinya/ai-coding-workshop/issues/14)).
3. Browse **My recipes**; open a recipe as a clean page.
4. Share a recipe: every signed-in user sees it, read-only ([#15](https://github.com/krinya/ai-coding-workshop/issues/15)).

**Not in version 1, on purpose:** sign-up, email, password reset, photos, importing from a link
(many recipe sites block automatic reading; pasting the text always works).

## Where things are decided

Every open question is a `decision` ticket with options and a recommendation; the room's choice is
the comment that closes it. The pinned [workshop board (#21)](https://github.com/krinya/ai-coding-workshop/issues/21)
lists them in order. The tickets are the record — this folder does not repeat their answers.

| Doc | For |
| --- | --- |
| [format.md](format.md) | the standard recipe format, as recommended (final once #5–#7 are closed) |
| [workshop-runbook.md](workshop-runbook.md) | what to prepare, and how to run the build on stage |

## The AI

`qwen4` (the thinking model) on the lab's LLM gateway, OpenAI-compatible, called only from the
backend. It takes about 5–10 seconds per recipe. `qwen4-nothink` is faster but kept "2 cups" as cups
in the 2026-12-07 test, so the unit conversion needs the thinking model.
