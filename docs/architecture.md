# Architecture (planned)

Three parts, all on the user's computer.

1. **Web screen:** the open space, the agent boxes and their chats.
2. **Local server:** saves agents, passes messages and streams replies.
3. **Claude Code:** the user's own installation, one session per agent.

An agent is a name, a colour, a position, a folder, settings and a Claude Code session ID.

## Connected agents

- A line from A to B means B receives A's final answer and the paths of any files A made.
- B starts when every agent pointing to it has finished.
- If A fails or waits, the agents after it wait too, and say why.
- Circles are not allowed in the first version.
- Every run is saved with each agent's input, result and status.

## Rules that always hold

- The server accepts connections from the same computer only.
- There is no TeamRegent login, and Claude login details are never collected or stored.
- Claude Code is never modified.
- The dispatcher creates nothing before the user approves its plan.

## Open

- How sessions stay running: one long-lived process per agent, or the Claude Agent SDK.
