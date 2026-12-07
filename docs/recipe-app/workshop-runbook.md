# Running the recipe build on stage

How the live part of the workshop goes: the room decides in GitHub tickets, Claude Code builds on
the big screen. The slides' timing and wording are in [the speaker notes](../slides/speaker-notes.md).

## The day before

- [ ] On the `recipe-collector` branch: `make up`, then `make admin u=<you>` and `make user u=demo`.
      Write the printed passwords down.
- [ ] `.env` has `LLM_API_KEY` (the `recipe-collector` gateway key) and `LLM_CHAT_MODEL=qwen4`;
      `make restart`, then <http://localhost:8000/api/health> shows the LLM key as set.
- [ ] Build a **backup copy** in a second folder: run #12–#14 there once, so you can switch to it if
      the live build stalls. Don't debug on stage.
- [ ] Have two or three real recipes ready to paste — one Dutch with "kopjes", one American with
      cups and °F, one that is clearly not a recipe.
- [ ] Browser tabs: the pinned [board (#21)](https://github.com/krinya/ai-coding-workshop/issues/21),
      the app at <http://localhost:5173>. Terminal font large.
- [ ] `gh auth status` works in the terminal Claude Code runs in — it reads the tickets with `gh`.
- [ ] Open Claude Code once in the folder you will use on stage and accept the **trust** dialog.
      Until you do, Claude Code ignores the project's allow list and asks before every command.

## On stage

1. **Decide** (slides 20–25, ~20 min; slide 23 shows where we start, slide 24 what each ticket adds). Open
   each `decision` ticket (#5–#10) on the screen, read the options and the recommendation, show of
   hands. Write the comment and close it:

   ```
   Decision: B — enough to cook from, and we keep the original text.
   ```

2. **Start the session** (slide 26). Open Claude Code in the repo and paste the orientation prompt.
   Read its five bullets with the room; correct it if it got a decision wrong.

   ```
   We are building the recipe collector in this repo (branch recipe-collector).
   1. Read CLAUDE.md and docs/recipe-app/.
   2. Read the board, issue #21, and the decision tickets #5–#10
      with their comments (gh issue view <n> --comments).
   3. Run make check and tell me whether it is green.
   Then tell us, in five bullets: what is already built, what each open
   ticket adds, and the order you will build them in. Don't change any code yet.
   ```

3. **Build** (slides 27–28, ~40 min). One ticket at a time, in order:

   > Implement issue #12. Read the decision comments on the linked tickets first. Write the tests
   > first, run them and see them fail, then make them pass. Run make check and fix anything it
   > reports.

   Then #13 (the main one: paste → format → preview), then #14. #15 if time allows. Narrate while it
   works; slide 28 is the map.

4. **Try and refine** (slides 29–31, ~30 min). Sign in as `demo`, paste the Dutch recipe, check
   the grams and millilitres. Then the room picks one `refine-menu` ticket (#16–#20).

5. **Close the loop.** Tick the boxes on #21. The closed tickets, with their comments, are the
   record of who decided what.

## What the dry run measured (2026-12-07)

The same prompts, run headless in a second clone, with each decision ticket's recommendation:

| Ticket | Build time | Result |
| --- | --- | --- |
| #12 format and table | ~4 min | green; reviewer agent ran |
| #13 paste → AI → preview | ~11 min | green; the real AI gives grams/ml in ~5–7 s |
| #14 save, list, recipe page | ~7 min | green |

About 22 minutes for the three, so #15 fits in the 40-minute block only if nothing stalls. Each
ticket also hit ~10 commands no allow list can sensibly cover (shell loops, inline Python, `sed -i`):
on stage each one is an approval prompt. Approve and narrate them ("it wants to run a script — this is
where I stay in charge"), or switch Claude Code to a more permissive mode before you start.

Worth showing on stage: pasting an American cookie recipe, the AI added "salt — as needed" that
the original doesn't have. The preview (#9) is where a person catches that.

The backup copy is `~/project_p/recipe-collector-backup` (#12–#14 built, its own database). To switch
to it: `make down` in the live clone, `make up` in the backup, sign in as `demo`.

## If something goes wrong

| Symptom | Do |
| --- | --- |
| The AI answer takes more than 30 s | Say "this is the local model thinking"; if it fails, show the backup copy. |
| `make check` keeps failing on the same error | Tell Claude Code: "the check fails — fix the first error". After two rounds, switch to the backup. |
| Claude Code asks for approval | Approve it; then add the command to `.claude/settings.json` afterwards. |
| The gateway is down (Format always fails, also in the backup copy) | Switch to the backup copy and show a recipe formatted earlier. |
