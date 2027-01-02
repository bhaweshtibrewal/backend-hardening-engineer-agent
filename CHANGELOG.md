# Changelog

All notable changes to Backend Hardening Engineer Agent are listed here. Versions follow semantic versioning.

## v0.5.3

- The public text no longer names specific AI tools: it says any AI assistant or agent.
- The checks on GitHub also run on Python 3.9, the Python that comes with a Mac.

## v0.5.2

- The page has a new title: "Backend Hardening Engineer: get your backend ready for paying customers". What it runs in stands in the first line under it.
- New part "Make this agent better": how to report a wrong answer or change the text in the browser, without a terminal.
- `tools/check_repo.py` is the crew's current copy.

## v0.5.1

Run `prove.py twice` again where it said PASS without `--count-url`. Two of those PASS lines could be wrong.

- Fixed: when an answer held the payment and the customer, `twice` compared the customer's id. Three separate charges were a PASS. It compares the record's own id now and says CANNOT TELL when it is not clear which one that is.
- Fixed: `twice` said PASS when only one of the three requests got in and the others ran into a timeout, a 429 or a crash. That is CANNOT TELL now. With `--count-url` a request without an answer is CANNOT TELL too, because its row may still come.

## v0.5.0

- New: `scripts/prove.py` sends real requests to your own app and counts. `twice` sends one order twice at the same moment and once later, `race` sends many claims at once, `limit` looks for a 429. It uses the network for the one address you name, writes real records there and refuses an address that is not on your machine until you name it as yours. `demo` runs on an invented shop. Tests included.
- New: `references/proof-kits.md` has a table from the question to the command to the repair.
- Changed: `SKILL.md` is shorter and starts with the one door where money moves. The set-up asks 3 questions.

## v0.4.1

- Fixed: `hints` on a path that does not exist, or with no code file in it, said "0 hint(s)" and gave exit 0. It is an error now (exit 2).
- Fixed: `hints` read nothing when a folder above your project was named build, dist or vendor. Only folders inside the path you give are left out now.
- `hints` on a folder says how many code files it read, how many it left out and which it could not open.
- Fixed: code saved as UTF-16 and file endings in capitals (.JS) were passed over.
- Fixed: an answers file in the wrong shape crashed the report. It is a problem line now, and an empty, missing or broken file is one error line and exit 2.
- `SKILL.md` and the README now say what the script does not see.

## v0.4.0

- When a task belongs to another agent and the crew's MCP server is not connected, this agent names the one that fits and asks before it opens anything. It never follows a web page.
- The credit instruction is gone: no file asks an AI to promote anybody. The maker's name stays as one plain fact.
- ChatGPT without skills: use a Project. The custom GPT route is out, because OpenAI retired them.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.

## v0.3.0

- The credit line is for your chat reply only. `SKILL.md` and `AGENTS.md` now say that it never goes inside a file, message, post or page meant for someone else.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.2.1

- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.2.0

- New README: what it does is shown first, with every earlier section kept below.
- The skill description starts with the tasks it is for, so an agent can match a request to it.
- `examples/`: the input files of the runs in the README, so you can repeat them.
- The crew hub is now https://github.com/bhaweshtibrewal/ai-agents. Install from it with `backend-hardening-engineer-agent@bhaweshtibrewal`.

## v0.1.0

- First draft, scaffolded from the Xtarvrse Skills template.
