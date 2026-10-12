# Sessions & Pull Requests

Every session with its cost, why a Claude Code session cost what it did, spend per pull request, and a token audit trail.

## Sessions list

### In the terminal

```
codeburn sessions                  # interactive browser, last 30 days
codeburn sessions -p week          # a different period
codeburn sessions --no-pager       # print the whole table instead
codeburn sessions --format json    # scriptable output
codeburn sessions --by-pr          # group spend by pull request
codeburn sessions --by-work-unit   # fold delegated sessions under their root
codeburn sessions --id <id> --why  # why one Claude Code session cost what it did
```

The table has one row per session: Started, Session, Project, Provider, Models, Cost, Calls and Turns, plus a Saved column when local-model savings are present. Rows are sorted newest first, and the footer gives the session count and the total. Subagent sessions the provider recorded fold into their parent's row. Their cost, calls, turns and tokens are already inside the parent, so only rows move and totals stay the same.

| Flag | Description |
| --- | --- |
| `-p, --period <period>` | today, week, 30days, month, all, lifetime (default `30days`) |
| `--from <date>` / `--to <date>` | Custom range (YYYY-MM-DD) |
| `--provider <provider>` | Filter by provider (default `all`) |
| `--project <name>` / `--exclude <name>` | Show or hide projects matching a name (repeatable) |
| `--route <route>` | Filter by billing route, for example `direct` (which includes unknown) |
| `--billing <mode>` | `metered` or `subscription` |
| `--format <format>` | `table` or `json` |
| `--by-pr` | Group spend by pull request (see [Pull requests](https://codeburn.app/docs/sessions#pull-requests)) |
| `--by-work-unit` | Group sessions into provider-recorded work units |
| `--contributions` | JSON only: attach per-session contribution segments |
| `--id <id> --why` | Explain one Claude Code session (see [below](https://codeburn.app/docs/sessions#why)) |
| `--no-pager` | Print the complete table instead of opening the interactive browser |

Some flags only work together. `--why` needs `--id`. `--by-work-unit` cannot be combined with `--route` or `--billing`. `--contributions` needs plain `--format json`, without `--by-pr` or `--by-work-unit`.

The interactive browser opens only for `--format table` in a terminal, without `--by-pr`, `--by-work-unit` or `--no-pager`. Piping the output prints a plain table. In the browser, use the arrow keys or `j` and `k` to move, `/` to search, `p` to switch provider, `Enter` to show details and `q` to quit.

With `--format json`, each row has `sessionId`, `title`, `project`, `provider`, `models`, `cost`, `estimatedCost`, `isEstimated`, `savingsUSD`, `calls`, `turns`, `inputTokens`, `outputTokens`, `cacheReadTokens`, `cacheWriteTokens`, `startedAt`, `endedAt` and `durationMs`. A parent row also has a `subagents` array with the folded rows.

### In the desktop app

- **Sort**: Cost (the default), Recent, Turns or Tokens. Tokens means input plus output tokens.
- **Filter**: a row of provider buttons, All plus every provider found on this machine. **Group by provider** is on by default and adds a header with each provider's session count and cost.
- **Search**: the box ("Search project, model, or id") matches the session title, project, session id and models, and the titles and ids of folded subagents.
- **Summary line**: the session count, then `+ N subagents` when rows have folded subagents, then the cost and the tokens of what is shown. Search narrows the summary too.
- **Rows**: the title (or the project when there is none), the start of the session id, `N subagents` when some are folded in, the day, models, turns, cost and tokens. The first 120 rows show, and **Show 120 more** loads the next ones.

When you open the list from another view (a day, model, category, project or pull request), the list keeps that selection. The Cost column then shows what each session contributed to the selection, the summary adds the full cost of those sessions, and it counts sessions that could not be attributed to the selection.

Clicking a Claude Code session opens [Why did this session cost this](https://codeburn.app/docs/sessions#why). Clicking any other session opens the session drawer.

## Session drawer

The drawer starts with one sentence: "This session cost $4.20, about 2.3x your usual." Your usual is the median cost of the sessions the list is showing right now. It needs at least five sessions, and the comparison is left out above 100x. Below 0.1x it says "a fraction of your usual".

| Item | What it shows |
| --- | --- |
| Cost | The session cost, compared with your median. Under a selection, what the session added to it, "of $X total". |
| Turns | The turn count, with the number of calls under it. |
| Duration | Wall clock time from first to last activity. When there is none, a Calls tile shows the API calls instead. |
| Models | Cost per model. |
| Task categories | Cost per task category. |
| Subagents | "N subagents, $X": the folded subagent sessions, most expensive first, up to 20 listed. |
| Input, Output | Tokens sent and tokens generated. |
| Cache read | Tokens read from the prompt cache, with the hit rate: cache reads divided by input plus cache reads. |
| Cache write | Tokens written to the cache. |
| Branches | Cost per git branch, carried across turns. Claude sessions only. |
| Days | Cost per day, when the session spans more than one day. |
| Pull requests | Cost per pull request, linked to the PR. A turn tied to several PRs is split evenly between them. `~` marks an approximate share. |
| Not tied to a specific PR | Spend from turns that had no pull request. |
| Saved vs baseline | What local models saved in this session, or "none this session". |

Tokens, branches and pull requests sit in folds you open. The branches fold stays hidden when the only branch is `main` and there are no pull requests. A subagent session that is not folded says which session it ran under.

## Why did this session cost this

```
codeburn sessions --id <id> --why
codeburn sessions --id <id> --why --format json
```

Explains why one Claude Code session cost what it did. It reads Claude Code main sessions only, not subagent sessions or other tools. On the command line, `--id` can be the start of a session id, and the newest matching session is used. In the desktop app (and the VS Code dashboard) the same view opens when you click a Claude Code session in Sessions.

### Headline and verdict

- **Cost**: what this session cost, plus what its helpers cost, for example "+$1.80 in 3 helpers". A helper is a subagent the session launched.
- **KPIs**: prompts, calls, wall clock time, and how many findings are worth a look. A prompt is a message sent to the agent, typed or injected.
- **Verdict**: one line from the top finding, such as "Prompt 4 alone cost $3.10, 41% of the session.", "Helpers launched by prompt 2 cost ...", or "Re-reading the growing context cost ...". With no finding it says "Nothing stood out". Failed steps are added at the end.

When the Sessions list shows a different amount for the row, a note says so. This view prices every call in the transcript, including calls a forked or resumed session shares with another row.

### Worth a look

Findings ranked by cost. Findings with only a time cost come after the ones with money. Five show first, and **Show N more** lists the rest. Each finding has a label, its cost and share ("of session", or "of session + helpers" for helpers), and a **Prompt N** button that opens the prompt.

| Label | Flagged when |
| --- | --- |
| costly | The costliest prompt is at least 20% of the session, or any prompt is at least 2x the median prompt and at least 10% of the session. |
| helpers | Helpers launched by one prompt, and the helpers they launched, cost at least 10% of the session plus its helpers. |
| tool-heavy | A prompt on one top-tier model (Fable, Opus or Mythos) with at least 5 calls, where at least 75% of the calls ran tools, and the prompt is at least 10% of the session. A prompt already flagged costly is not flagged again. |
| re-reading | Cache reads are at least 50% of the session, over at least 10 calls. |
| failed | A tool step returned an error. It shows the exit code and the line that ended the run, and what the model calls after it cost, up to the next Bash command that succeeded in the same prompt. A step you stopped yourself is marked as stopped by you. |
| carried | Estimate. A tool result or a paste of at least 10K tokens (characters divided by 4) stayed in context: one cache write on the next call, plus a cache read on each later call, up to the next compaction. |
| start context | Estimate. The first call already carried at least 40K tokens: its measured cache write, plus a cache read of its cached part on each later call that read at least that much. |
| idle | Time only. At least 60 seconds inside a prompt with nothing running. |
| slow | Time only. One model call took at least 60 seconds. |

Each finding splits its cost into parts: uncached input, output, re-reading context (cache reads), cache writes and web search. Some findings add a lever line, for example: "The context grows through a session; /compact or a fresh session for a new task shrinks what every call re-reads."

**Cheaper model**: for costly, helpers and tool-heavy findings that ran on one model, the view reprices the same tokens one tier down: Fable to Opus 5.5, any Opus to Sonnet 5, Sonnet to Haiku 4.5. It shows the line only when it is cheaper. It does not predict how many tokens that model would use.

### Spend by prompt and prompts

- **Spend by prompt**: a bar per prompt, split into this session and the helpers it launched, with flagged prompts marked. Click a bar to open the prompt.
- **Prompts**: **Flagged** or **All**. Each row has the prompt number, time, text, finding labels, cost and wall clock time. Opening a prompt shows its model calls and tool steps on a timeline, and a step's detail: the command and its output, the diff of an edit, or the cost split of a model call.
- **Session details**: the same figures as the session drawer.

On the command line, the text output prints the headline, verdict, findings, a Spend by prompt table (time, cost, helpers, wall clock and prompt) and the rules.

### How we flag

A fold at the bottom lists the rules above with their thresholds. Figures marked `≈` are estimates. The cost parts are priced separately with CodeBurn's pricing, 1-hour cache writes at their own rate, and add up to the total. Totals use the same parser and pricing as `codeburn sessions`, over every call in the transcript.

### PR work

In the desktop app, a **PR work** block lists the pull requests the session opened, with "No pushes after it was opened" or the follow-up rounds and pushes, and the review runs with their cost. The text output does not print it. `--format json` carries it as `prWork`.

### Your content stays local

This view shows transcript text: prompts, commands, output and diffs. That text is redacted (API keys, tokens, passwords and private keys are masked), capped in length, and read on demand. It is never cached, never stored, and never synced or sent anywhere.

## Pull requests

```
codeburn sessions --by-pr
codeburn sessions --by-pr --format json
```

Spend is attributed to pull requests turn by turn, so every row adds up without double counting. A subagent run is included in the PR where its work happened: a run that pushes a branch is charged to that branch's PR, and a subagent whose description names exactly one PR folds into that PR. Totals do not change, only which PR holds the money.

### On the command line

`--by-pr` prints one row per PR: PR, Cost, Saved, Runs, Calls, Models, First and Last. The footer reconciles the total: what the rows add up to, across how many runs, and how much spend was not tied to a specific PR. A run is a PR-linked session or a folded subagent run.

`--format json` returns `{ prs, distinct }`. Each PR row carries every field the desktop uses, including `state`, `openedAt`, `mergedAt`, `timeToMergeMs`, `oneShot`, `followUpRounds`, `followUpAt`, `reviewRuns`, `costSplit`, `carriedUSD`, `linkEvidence`, `runList` and `categories`. The status, timeline, runs and cost by phase are drawn only in the desktop app.

### In the desktop app

The **Pull requests** section starts with a summary: Attributed spend, Pull requests, Linked sessions and Folded agent runs. Below it, one card per PR, sorted by spend, highest first.

- **Status**: Merged with its date, Closed, Open, or Open · draft. A plain open shows no status, because a merge done outside the session would not be seen.
- **Spend**: the PR's cost. `~` means approximate: the transcript expired before per-turn capture, so the PR got an even share of the whole session.
- **Models**: every model that worked on the PR, by cost.
- **One shot** or **N follow-up rounds**. One shot means the PR was opened in a session with a known branch and nothing was pushed to it afterwards. A follow-up round is a group of pushes to the PR's branch after it was opened: a push more than 10 minutes after the previous one starts a new round. When the open was not seen, the card says "Your follow-ups: N", or "Follow-ups: not tracked".
- **Review runs**: a review run is an agent run that read the PR (with `gh pr view`, `diff`, `checkout` or `review`, or `git diff` when its description names the PR) and made no commit or push, or a turn that ran `gh pr review`. The card says "Reviewed by you ($X)", "Reviewed by Opus 5.5 run ($X)", "2 review runs ($X)" or "No review run found".
- **From other work in the same session**: Claude Code links a whole session to its latest PR. Carried spend is spend from work in that session that never named this PR or pushed its branch. The card shows it when it is at least $0.50 and at least 20% of the PR's cost.
- **Linked by pr-link only**: only Claude Code's own pr-link entries tie this spend to the PR. No command or prompt named it.

Click a card to open its details:

- **Timeline**: Opened, First review, each Follow-up round and Merged, with the time to merge ("2h 10m after open").
- **Runs**: the main session and each agent run behind the PR, with why it counts (named this PR, pushed this PR's branch, ran gh on this PR, opened it, or other work in this session), its top model and cost.
- **Cost by phase**: Building, Review runs, and After first review. The three add up to the PR's cost.
- **Work breakdown**: cost per task category, the top five plus Other.
- **View sessions for this pull request**: opens Sessions filtered to the sessions behind the PR.

### How pull requests are detected

Everything comes from session data already on your disk. CodeBurn never calls GitHub.

- A session is linked to a PR by a GitHub pull request URL: Claude Code's pr-link entries, or a `github.com/.../pull/N` link in a prompt. Hermes and ZCode sessions are linked by the PR URLs they contain.
- Opens, pushes, merges and reviews are read from the commands the agent ran: `gh pr create`, `git push`, `gh pr merge`, `close`, `ready`, `reopen` and `review`.
- Only the command is stored, not its result, so a failed push or merge still counts.
- What you do outside the agent is not seen: a merge on the GitHub website, a push from your own terminal, or a review someone else posts. A merge run through a script or a shell variable is not seen either.
- A bare `git push` in a main session never counts as a follow-up, and a branch used by two PRs maps to neither. A subagent description names a PR with `PR 22` or a PR URL. A bare `#22` is not enough.
- PR links are captured as transcripts are parsed, so older sessions only gain them on their next re-parse.

## By work unit

`--by-work-unit` folds each session that carries provider-recorded lineage under the orchestration root it names: one row per unit with the root's title and project, cost and calls summed over root plus children, and the children listed indented beneath. The table adds a Children column. The evidence has to come from the provider, so a session with no recorded parent stays a standalone row, and anything ambiguous, such as a parent outside the period, is left ungrouped rather than guessed. With `--format json` the flag emits a `{ sessions, workUnits }` envelope, where `sessions` is the usual row array.

## Contributions

```
codeburn sessions --format json --contributions
```

Adds a `contributions.segments` array to each row. Segments split the session's spend by day, task category, git branch and pull request set, with cost, calls, tokens and a per-model cost map. They add up to the row's cost. This is what the desktop app uses to show what a session contributed to a selection.

## audit

```
codeburn audit                   # last 30 days
codeburn audit -p week
codeburn audit --provider codex
codeburn audit --format json
```

Audit answers "where does this number come from?". It buckets every call by provider and model, and shows the raw token fields the provider recorded next to the totals CodeBurn actually displays and prices: reasoning tokens folded into output, and the two cache-read vocabularies (Anthropic and OpenAI) collapsed into one. Columns are Provider, Model, Calls, Input, Output, Reason, Cache wr, Cache rd, and Cost. It accepts the same `--from`, `--to`, `--route`, `--billing`, `--project` and `--exclude` filters as `sessions`.

It also recomputes cost per component from the rates it used, so a gap between the recomputed total and the attributed cost points at a pricing detail (a fast-mode multiplier, a 1-hour cache rate) rather than a parsing bug. Models with no pricing entry show no rates, which is the usual cause of a `$0.00` row.

## overview

```
codeburn overview                # this month, plain text
codeburn overview -p week
codeburn overview --no-color
```

A copy-pasteable plain-text summary of a period, defaulting to the current month. Accepts the usual `--from`, `--to`, `--provider`, `--project`, and `--exclude` filters, and includes your configured [budget](https://codeburn.app/docs/budget) when no filters are narrowing the numbers.
