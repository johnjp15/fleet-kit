Asked: <UTC>, "<the owner's words>"
Job: <job>
Branch: <prefix>/<id>
Title: <what a person will see, in a few plain words, starting with a verb>
Reviews: <model and effort> + <model and effort>
Checks: full{land-fast:, smoke}
Lands: after its reviews{land-fast: | at once}

# Brief <id>: <short name>

Area: <slug> · Priority: P0 | P1 | P2 · Size: small fix | change · Risky (fleet.md): no | yes · Ready: no | yes

(The lines at the top are read by `job`: one each, as they stand. Reviews: one name per reviewer `fleet.md` asks for.{land-fast: Lands "at once" only if roles/_rules.md, "Land fast", lets it.} On the status page under another id: add a line `Row: <that id>`; briefs with the same one share its row, done when all are in (one given up: take its line out). `Note: <words>` is the row's note. Done only once people can have it: add `Done when: released`, just so; its row then stays in progress until `job record <job> … --released <id>@<commit>`. Each file in this folder has its own writer: `roster.md`.)

## Goal
<What should be true when this is done, in the owner's terms, and why they want it.>

## Done means
- <observable result>
- <checks that must pass, by name; none exist for this: what a reader looks at to see it's right>

## May touch
- <files or areas>. Nothing else without asking the chat that wrote this.

## Don't
- <known traps; what's ruled out; project rules that apply>

{breaking-cases} ## What broke changes like this before
{breaking-cases} - <a risky change: the lines for this part from broke-before.md; else leave this section out>
{breaking-cases}
## Context
- <links to docs, measurements, earlier decisions>
