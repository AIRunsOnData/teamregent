# TeamRegent™

**The workspace for your Claude Code agents.** By [AI Runs on Data™](https://airunsondata.com).

Running one AI agent is easy. Running five means switching between tabs, losing track of who is
doing what, and copying results from one chat to the next. TeamRegent gives every agent a place in
one workspace, where you can see the work, step in when needed and pass results along.

> **Status: planning (v0.0.1).** The repository structure is in place; the project is being built.
> Nothing below is released yet.

## Planned

1. **Launch:** each agent is a named box you can drag anywhere.
2. **Chat:** models, modes, slash commands and file upload, as in Claude Code.
3. **Approve:** allow or refuse a step while the agent is working.
4. **Return:** close the app and carry on later with the same session.
5. **Connect:** pass work from one agent to the next, with a record of every run.
6. **Build a team:** describe the team you need, review the plan, then approve it.

Nothing is created before you approve the plan.

## How it works

TeamRegent runs on your computer and uses your own, unmodified Claude Code. It has no login of
its own, and never collects or stores your Claude login details.

## Layout

| Path | Purpose |
|---|---|
| `src/teamregent/` | server, sessions, web, team and CLI |
| `tests/` | Unit tests |
| `docs/` | [Architecture](docs/architecture.md) and design records |

## Licence

Apache 2.0. See [LICENSE](LICENSE).

TeamRegent™ and AI Runs on Data™ are trademarks of Rakesh Chaudhary. TeamRegent is an independent
project, not affiliated with or endorsed by Anthropic. Claude and Claude Code belong to Anthropic.
