# AI Coding Workshop — speaker notes

What to say on each slide. The slides: [index.html](index.html) (open in a browser) or [the PDF](ai-coding-workshop.pdf).

The talk starts wide and zooms in: what AI is (Part 1), why it needs checking (Part 2), then the web app we
build today (Part 3). Then we build one app live: I drive the laptop and Claude Code, the room makes every
decision — which idea, what goes in the plan, what to change. Nobody needs a laptop or any setup. The slides
carry only a few words; the explanation is here.

## Timing (2 hours)

| Block | Slides | Time |
|---|---|---|
| Talk: big picture, the problem, what we build | 1–19 | ~25 min |
| The room decides the tickets; I start the session and send them | 20–27 | ~20 min |
| While it builds: one slide, then narrate the screen and take questions | 28 | ~40 min |
| Look, refine with the room's changes, going online | 29–33 | ~30 min |

**Cut point: slide 27.** After I press enter, the AI works for several minutes; slide 28 explains what is
happening on the screen. Slide 29 brings everyone back to the app.

Big one-sentence slides (5, 11, 27, 29) take about 20 seconds: say the line, pause, move on.

The small grey line at the top of each slide (“Part 2 of 6 · The problem”) only shows where we are in the
talk; the big line is the slide’s title.

**Before the workshop:** the starter running (`make up`), Claude Code open in the project, http://localhost:5173
open in the browser, terminal font large. The project's `.claude/settings.json` lets Claude Code run `make`,
`uv`, `npm`, `docker` and the browser without asking, so most of the build runs without approval prompts. Have a
second copy where you already built the recipe tickets (#12–#14), in case the live build stalls.

## Part 1 — The big picture

### 1. Building a web app with AI

Welcome everyone. *(Show of hands: who has used ChatGPT or another AI chat? Who has asked it to write code?)* Today is hands-on: by the end, each of you will have built a small web app together with an AI. You don't need to know how to code. You need to know what you want, and I'll show you how to check that you got it.

### 2. What we'll do today

Here's the plan for our two hours, in six parts. The first three are me talking, about 25 minutes: what AI is, where it shines and what it's bad at; how to work with something that is sometimes wrong; and what we're building today — a recipe collector, and what is already built under it. Then we build it together, live. I type, you decide: the open questions are GitHub tickets, you vote, and I hand the tickets to the AI. While it builds, I'll show you what it's doing. And at the end we try the app, improve it, and see how it would go online.

### 3. What used to take me a year, I now do in 1–3 days.

Let me start with why I'm here. Projects that used to take me a year, I now finish in one to three days. I'm not exaggerating. And it doesn't stop when I stop: I give agents tasks during the day, and they keep working through the night — one builds, another tests, another reviews. But there's a catch, and it's the whole point of today: it only works if you know what to ask for, and how to check that you got it. So let's start with what this thing actually is.

### 4. An LLM is autocomplete that read almost everything.

*(Before you talk: ask the room to finish the sentence "The cat sat on the…" out loud. Most will say "mat".)* You just did what an LLM does. A large language model does one thing: given some text, it guesses the next word. Then it adds that word and guesses again, and again. You know this from your phone's keyboard. The difference is scale: it has read a huge part of everything people have written — books, websites, and a lot of code. That one trick, done at that scale, writes essays, answers questions and writes software. And it has a consequence for how you talk to it: it gives you the most likely answer — the average of everything it has read. Ask a vague question and you get the average answer, the one that fits most people. Ask precisely — who it's for, what it must do, what it must never do — and you get *your* answer. Most of today is about asking precisely.

### 5. It picks the likely word — not the true one.

*(Statement slide — say it and pause.)* This one sentence explains both halves of today: why it's so good, and why it always sounds sure even when it's wrong.

### 6. AI could do most office work. So far it does a third, at most.

This is research from Anthropic, published in March: for each group of jobs, how much of the work AI could do in theory (the grey bar), and how much people actually use it for today (the orange bar). Two things to see. First, the grey bars are long: in office, finance, legal and computer jobs, AI could in theory do around 90% of the tasks. Second, the orange bars are much shorter — at most about a third. And the longest orange bar is computer and math: coding is where people really use it. Down at the bottom, construction: almost nothing, in theory or in practice. The gap between the two bars is what this workshop is about: what it takes to turn "could" into "does", safely. And why is computer work the furthest along? That's the next slide. *(Data: Anthropic, March 2026, as charted by The Independent.)*

### 7. Coding is one of the places where AI shines.

Why coding in particular? An app is just thousands of lines of written instructions, and writing text is exactly what a language model is best at. And here's the part people miss: unlike an essay, code can be checked. You can run it and see whether it works. A guess you can check is a guess you can fix. That's why coding is one of the places where AI has moved fastest — the chart we just saw shows it.

### 8. From chat window to colleague, in four years

Look how fast this went. A few years ago most of us met AI in a chat window: you ask, it answers, and you still do all the work. Then people started asking it for code: it writes it in the chat, you copy it somewhere and hope it works. Now we have agents. An agent is the same LLM, but given tools — it can open files, write them, run them, read the errors — and allowed to keep going until the job is done. It isn't a chat window any more; it's a colleague working in the same project. That's what we use today.

### 9. What AI is bad at

Before we trust it with anything, know its weak spots — and notice they all come from "it picks the likely word". Hallucination: it can be confidently wrong — invent a setting that doesn't exist, or say "it's done" when it isn't. Drift: on a long task it slowly moves away from what you asked. Context rot: the longer the conversation, the less weight it gives the rules you set at the start. And untested code: it writes something that never actually ran, or that only ran on your laptop. None of this shows up in a chat demo. All of it shows up in a real project.

### 10. Imagine ten expert colleagues who do exactly what you ask.

Here's how I think about working with it. Imagine ten expert colleagues. Brilliant, fast, never tired. But they do exactly what you ask — nothing more. If you say "make me a recipe app", they'll each guess: which fields, which language, cups or grams, who can see what. Ten experts, ten different apps, and probably none of them is the one you had in mind. If you say "any language in, English and grams out, nobody sees my recipes unless I share them, and prove it with tests" — you get the app you wanted. That is the app we build today. Whatever you leave out, they decide for you.

## Part 2 — The problem

### 11. We don't trust the AI more. We check it more.

*(Statement slide.)* So: a fast, literal colleague who is sometimes confidently wrong. How do you work with that? Not by trusting it more. By checking it more — automatically.

### 12. Developers met these problems long ago, and built tools for them.

Good news — these aren't new problems. Human developers hallucinate too; we call it "I was sure that function existed". We drift, we forget, and "it works on my machine" is a decades-old joke. So the software world built tools for exactly this. Against hallucination: checkers and tests that verify every claim by running it. Against drift: a written plan and tests written first — a target that doesn't move. Against context rot: a rulebook in a file that it rereads. Against untested code: a standard box the app runs in, the same on every laptop.

### 13. Developers set the stage. AI fills in the gaps.

And that changes what the job is. Less typing, more of this: set up the environment — the checks, the rules, the tools. Write the plan in as much detail as you can. Then the AI writes the code, checking as it goes, and you look, judge and decide. The plan and the checks are the job now. The typing isn't. Today I've done the first step for you — the environment is ready. You'll do the rest.

## Part 3 — What we build today

### 14. Let's build a real web app. Together, with AI.

So instead of talking about AI, we build something with it. A real web app that runs in a browser, with a page, a server behind it and a database. We've done the big picture and the problem; now we zoom in: what a web app is, and how the AI builds one safely. Today that is a recipe collector. You decide how it works, the AI does the typing, and together we check that it really works.

### 15. A website shows you something. A web app does something for you.

First, what are we building? A website is a poster on the internet: everyone sees the same thing, and it only changes when someone edits it. A web app is a program you use through your browser. Easy test: same address, different page. You and I both go to gmail.com, but your Gmail isn't my Gmail. There's a program behind the page that knows who you are, remembers what you did, and does work for you. That program is what we build today.

### 16. A web app is like a restaurant with three rooms.

Every web app — Netflix, Instagram, Uber, Gmail — has the same three parts, and a restaurant is a good picture of them. Guests only see the dining room: that's the frontend, the page in your browser. The kitchen does the work and keeps the secret recipes: that's the backend, and the secrets are passwords and API keys, which must never be brought out to the dining room. The pantry is the database, where things are kept so they're still there tomorrow. The waiter between dining room and kitchen is the API: you can only order what's on the menu, and you get a fixed answer back. When our app uses AI or sends an email, the kitchen phones a supplier; the guest never does. *(Quick question to the room: in Netflix, what's the dining room? The kitchen? The pantry?)*

### 17. Don't start in an empty field.

You could just ask an AI to "make me an app", and it would. It works — the first time. The hard part is the tenth change, when something you didn't touch quietly stops working. So we don't start in an empty field. The starter kit is a plot with the foundations poured: the app already runs — today even with sign-in already built — and one command starts all three rooms the same way on every laptop — a tool called Docker, a shipping container for software. The utilities are connected: database, AI and email, ready to use. And there's an inspector who checks every wall the moment it goes up, and points at the exact file and line when something's wrong.

### 18. What the AI works inside.

Here's what's actually in that plot — all of it in the repository, ready before we start. Left: the rules it reads. CLAUDE.md is the house rulebook — like the handbook you give a new colleague: where things are, which commands to run, "write the tests first", "secrets never leave the .env file". It rereads it every session. Plus the GitHub tickets you're about to decide, and the recipe format. Middle: the checks it must pass — the inspector. Formatters make the code look the same every time; linters catch common mistakes; type checkers check that every piece fits the next; and three kinds of tests: the backend, the page, and a real browser clicking through it. One command, make check, runs all of it. Right: its tools. Docker starts the whole app the same way on every laptop. A browser it can open to look at the page. A second AI, the reviewer, that only sees the changes. And an allow list: safe commands run without asking me. The key sentence is at the bottom: "done" doesn't mean "the AI says it's done" — it means make check is green. *(Every name on the slide is a link to that file on GitHub — click CLAUDE.md and scroll through it with the room: it is plain English.)*

### 19. The AI works inside the safety net.

This is the heart of it. You describe what you want. The AI writes the code. Then the automatic checks run, in seconds — the main one is tests — you'll see them at work in a few minutes. The AI reads what they found and fixes it. Without the starter kit, the loop stops after step 2: the AI writes something and you find out later whether it works. With it, steps 2 to 4 repeat on their own until everything is green. Then it opens the page to look at it, a second AI reviews the changes, and you decide.

## Part 4 — Decide and send

### 20. A good plan is half the app.

Now the most important skill of the day: the plan — and you write it, out loud. Remember the ten colleagues. A good plan answers four things. What: who uses it, what they can do, what "done" looks like. With what: does it need the database, email, AI? How: the rules — who may see or change what, and what must never happen. And proof: how will we know it works, in plain words — "2 kopjes bloem comes back as 250 grams". The AI turns each of those sentences into a test. Every answer you give is one the AI doesn't have to guess. Today those questions are already written down for you, as tickets.

### 21. Changing your mind later costs more. With AI too.

One more thing before we decide. Changing something big later is much harder than deciding it at the start. Moving a wall on the drawing takes an eraser; moving it after the house is built means walls, wiring and plumbing. With AI it's the same: switching the login method of a finished app touches dozens of files, the database and every test. AI makes building fast. It doesn't make rebuilding free. So decide the big things now: who logs in, and where the data lives.

### 22. Today's app: a recipe collector.

Here's what we build. You paste a recipe — from a website, a message from your grandmother, a photo you typed out — in any language. Our own AI, running on the lab's computers, turns it into one standard format: English, grams and millilitres, the same fields every time. You check it and keep it in your collection, or share it with everyone. Sign-in is already done: I make the accounts, there's no email and no sign-up. That leaves the interesting decisions for you. *(Ask: who has a recipe on their phone in another language? Keep it for the try-out at the end.)*

### 23. Where we start.

*(If you like, show it live instead: localhost:5173 in the browser.)* This is the app as it is right now — before any of you has decided anything. You sign in with an account I made; there's no sign-up and no email. And then… a title and a button. That's it. No recipes, no paste box, no AI. Everything you'll see at the end of today gets built in the next hour, from your decisions. Keep this picture in mind — we'll come back to it.

### 24. What we have, and what we build today.

Here's the app on the restaurant picture from before. *(Point left to right.)* The dining room is the page; the kitchen is the backend; the pantry is the database; and the AI is a supplier the kitchen phones — the browser never talks to it, so the key stays in the kitchen. Everything grey is already there: you can sign in, accounts exist, the database is running, the AI answers, and the checks run on every change. Everything orange is a GitHub ticket, and that's today's work. Look at #13: it touches the page *and* the kitchen — a paste box on the page, and in the kitchen: send the text to the AI, check its answer against our format, try once more if it doesn't fit. Then #14 saves it in the pantry, only for you. And #15, if we have time, lets you share. We build them in that order, because each one stands on the one before.

### 25. Together: decide it, send it.

The plan is already split into tickets on GitHub — like a to-do list with a comment thread under each item. *(Switch to the pinned board, issue #21.)* Six are decisions: what goes in a recipe, which language, which units, how sharing works, whether we check the AI before saving, and what happens when it fails. Each one has options and my recommendation. We go through them: I read the options, you vote, I write the decision as a comment and close the ticket. Push back on each other — "can someone else delete my recipe?" is exactly the kind of question the AI would otherwise answer for us. Then I send a build ticket to Claude Code: "Implement issue #13". It reads the ticket and every decision you made, then writes the tests first. *(About 15–20 minutes. The order and the exact prompt are in docs/recipe-app/workshop-runbook.md on the recipe-collector branch.)*

### 26. Start the session.

*(Switch to the terminal and type this, or paste it from the runbook.)* Before any code, I ask it to orient itself — like a new colleague's first hour. Read the rulebook and the docs. Read the board and every decision you just made. Run the checks, so we know we start from green. Then tell us, in five bullets, what's there, what each ticket adds, and the order. And: don't change any code yet. This is our first check on the AI — if its summary gets one of your decisions wrong, we correct it now, not after it has built the wrong thing. *(Read its five bullets out loud with the room.)* Then, one ticket at a time: "Implement issue #12."

### 27. Press enter. Let it work.

*(The cut point.)* Sent. The AI is now working on our app, and that takes a while. One more slide, about what's happening on the screen right now.

**While it works, narrate:** "It's reading the rulebook… now it wrote the tests… they fail — good, that's what we want… now it writes the code… the checks run… one failed, it's reading the error, fixing it… green."

**If it's slow or stalls:** say so — "this is exactly why the checks exist" — and switch to the copy you built before the workshop. Don't debug on stage.

## Part 5 — While it builds

### 28. What the AI is doing right now

This is what's happening on the screen while we talk. First it reads the house rules — a file in the project called CLAUDE.md, like the onboarding handbook you give a new colleague; it rereads it every time, so it doesn't forget the rules. Then it writes the tests — your proof, written down — and runs them before anything is built. They fail. That's good: red means the test works and the feature isn't there yet. Then it writes the code and runs the checks. When a check finds a mistake, it points at the exact file and line, and the AI reads that and fixes it — this loop can go round several times. When everything is green, it opens the page in a browser and looks at it. Finally a second AI, which only sees the changes, reviews them with fresh eyes. *(Ask: which step is it on? Then switch to the terminal, narrate it, and take questions while it works.)*

## Part 6 — Look and refine

### 29. Our app is ready — or nearly. Now look at it like a user.

*(Statement slide — switch to the browser. If the build isn't finished, say so; "nearly" is the honest word.)*

### 30. Try it on the laptop.

The AI has probably started the app already; if not, this is how. `make up` starts all three rooms in Docker — the dining room, the kitchen and the pantry. Open localhost:5173 in the browser: that's our app. Now you call a small change, like "make the button blue", and watch the page reload by itself. One thing to know: "localhost" means *this computer*. Nobody else can open that address — not you, not your phone. We'll come back to that at the end.

### 31. Look, try, refine.

Let's try it like a user would. *(Ask for a real recipe from the room — someone's phone, another language — and paste it.)* Does it come back in English, in grams, the way we decided? Then you call the changes, one at a time, as concretely as the plan — "let me scale it for 6 people", not "make it nicer". The `refine-menu` tickets on the board are ready-made options. If something breaks, don't describe the symptom: "the check fails — fix the first error", and let the checker explain. Before we call it done, the reviewer gives a second opinion, and you decide: done, or one more change?

### 32. Put it online: same box, different computer.

*(After refining, before the closing slide.)* Last question: how do other people use our app? On my laptop it's three boxes in Docker, and only I can see it. To put it online, we pack it into one box — the page built once, served by the kitchen — and give it a real database in the cloud. I use Azure; any place that runs Docker works the same way. Then you get a real https address that anyone can open, on any phone. *(If you deployed a demo before the workshop: show its address — or a QR code — and let people open it on their phones.)* The steps are written down in the repo, in docs/deploy-azure.md, and you can ask the AI to follow them. Expect about an hour the first time. And it costs a little money while it runs, so delete it when you're done.

**Before the workshop, if you want to show a live one:** follow docs/deploy-azure.md for a small demo app (about $18/month while it exists: database ~$13, registry ~$5, the app itself almost free when idle). Run `az containerapp update … --min-replicas 1` before the session so the first visitor doesn't wait 10–20 seconds. Afterwards: `az group delete -n <resource group>`.

### 33. The skill is no longer typing code.

If you remember one thing: the bottleneck has moved. Typing code is now the easy part. What matters is setting up the environment, describing exactly what you want, and having a way to check that you got it — that's what the starter kit gives you. The repository stays online, so you can keep building after today. Thank you!
