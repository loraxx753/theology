# Client

Whose voice this repo learns. Skills read this file to know who they're writing for, where the evidence comes from, and how the engagement runs.

- **Name:** {Full name}
- **Short name in docs:** {First name}
- **Who they are:** {one line: what they do, what they make, who reads them}
- **Started:** {YYYY-MM-DD}

## Engagement

- **Operator:** {who runs the process for them}
- **Repo:** {github.com/<owner>/<repo>}, private
- **Jira:** FMS, label `client-{slug}`
- **Sessions:** {in the chat with the operator, on a call, or by message}
- **Draft review:** {edits in the repo, comments in a Google Doc, or replies by message}
- **Data:** {what happens to their raw exports at the end: deleted, handed back, or kept for follow-up work}

## Sources

One row per source. **Register** is how the client sounds there, which decides how much it counts for cadence (see the weighting rule in `AGENTS.md`). **Status** is `Not exported`, `Exported`, `Extracted`, `Analyzed`, or `In profile`.

| Source | Register | Folder in `raw-exports/` | Status |
| --- | --- | --- | --- |
| {Gemini chats, the client's side} | {typed or spoken prompts} | `gemini/` | Not exported |

## Boundaries

- {People, employers, clients of theirs, or topics that stay off the page}
- {Anything they've said never to publish}

## What they want made

- {Blog posts, a site, a newsletter, talks; where it gets published}

## Who reads it

- {The audience, in their words if they've said it}
