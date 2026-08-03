# Issue tracker: GitHub

Issues, maps, and PRDs for this repo live as GitHub issues on `mattrob333/instinct`.

## Tooling note — MCP, not `gh`

This repo is worked from Claude Code on the web, where the `gh` CLI is **not available**.
All GitHub operations go through the **GitHub MCP tools** (`mcp__github__*`). The upstream
skill templates are written against `gh`; the table below is the translation. If you are
working in an environment that does have `gh`, either form is fine.

| Operation | MCP tool | `gh` equivalent |
|---|---|---|
| Create an issue | `issue_write` (`method: create`) | `gh issue create` |
| Update an issue | `issue_write` (`method: update`) | `gh issue edit` |
| Read an issue | `issue_read` (`method: get`) | `gh issue view` |
| Read comments | `issue_read` (`method: get_comments`) | `gh issue view --comments` |
| List issues | `list_issues` / `search_issues` | `gh issue list` |
| Comment | `add_issue_comment` | `gh issue comment` |
| Labels | `labels` array on `issue_write` | `gh issue edit --add-label` |
| Close | `issue_write` (`state: closed`, `state_reason`) | `gh issue close` |
| Assign | `assignees` array on `issue_write` | `gh issue edit --add-assignee` |
| Sub-issues | `sub_issue_write` (`method: add`) | `gh api .../sub_issues` |

## Pull requests as a triage surface

**PRs as a request surface: no.** _(Set to `yes` if this repo treats external PRs as feature
requests; `/triage` reads this flag.)_

GitHub shares one number space across issues and PRs, so a bare `#42` may be either — resolve
with `pull_request_read` and fall back to `issue_read`.

## When a skill says "publish to the issue tracker"

Create a GitHub issue.

## When a skill says "fetch the relevant ticket"

`issue_read` with `method: get`, then `method: get_comments`.

## Wayfinding operations

Used by `/wayfinder`. The **map** is a single issue with **child** issues as tickets.

- **Map**: a single issue labelled `wayfinder:map`, holding the Destination / Notes /
  Decisions-so-far / Not-yet-specified / Out-of-scope body.
- **Child ticket**: an issue attached to the map as a native GitHub **sub-issue** via
  `sub_issue_write` (`method: add`, `sub_issue_id` = the child's **database id**, not its
  `#number` — read it from the `id` field of the child's `issue_write` response). Labels:
  `wayfinder:<type>` (`research` / `prototype` / `grilling` / `task`).
- **Blocking**: GitHub's native issue-dependencies API has **no MCP tool**, so this repo uses
  the documented fallback: a `Blocked by: #<n>, #<n>` line at the top of the child body. A
  ticket is unblocked when every issue on that line is closed. The cost of the fallback is that
  the frontier is not rendered visually in GitHub's UI — it has to be computed by reading the
  blocker lines. If `gh` (or a token) later becomes available here, switch to native
  dependencies and delete this paragraph.
- **Frontier query**: `list_issues` with `state: OPEN` over the map's sub-issues; drop any whose
  `Blocked by:` line names an open issue, and any with an assignee. First in map order wins.
- **Claim**: `issue_write` (`method: update`) adding yourself to `assignees` — the session's
  first write, before any work.
- **Resolve**: `add_issue_comment` with the answer, then `issue_write` closing the issue with
  `state_reason: completed`, then append a context pointer (gist + link) to the map's
  Decisions-so-far.
