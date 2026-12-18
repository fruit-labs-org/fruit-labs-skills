---
name: social-announcement-messages
description: Drafts short, polite, minimal announcement messages for WhatsApp, LinkedIn, email and DMs when new work goes live, such as a film, reel, product launch or portfolio piece: no emoji, the link, and "watch in 4K with headphones" for films. Use when the user asks to announce a launch, tell people about a new video, write a WhatsApp message, LinkedIn announcement, "share this with my contacts", a thank-you note to collaborators or a message to a client with the link. Only drafts; never sends.
license: MIT
metadata:
  author: Fruit Labs
  domain: social-media-manager
  level: proven
  version: 1.0.0
  last_verified: 2026-12-18
---

# Announcement messages (WhatsApp, LinkedIn, email)

You get ready-to-paste messages that respect the reader's time: a greeting, one sentence on what it is, the link on its own line, a viewing note, a thank-you. The house style from real launches: polite, minimal, no emoji, no hype, the link, and "Watch in 4K with headphones." for films. The agent drafts; the user sends. Nothing is sent by the agent, ever.

## Intake
1. **What went live and the link?** Default: take the URL from the posting log; never invent or shorten a link the user didn't give.
2. **Who receives it?** (client, collaborators, friends/family, professional network, a group). Default: write one version per audience the user names.
3. **Channel?** WhatsApp, LinkedIn post, LinkedIn DM, email. Default: WhatsApp + LinkedIn post.
4. **Any thanks or credits to include?** Default: thank collaborators by role, names only if the user gives them.
5. **Language and formality?** Default: English, polite-neutral.

## Output levels
- `quick`: one message.
- `standard` (default): one message per audience and channel.
- `detailed`: standard + a short follow-up for people who reply, and a LinkedIn post version.
- `expert`: detailed + a rollout order (client first, then collaborators, then network) with timing.
- Audience switch: `beginner` adds a note on why each line is there; `pro` and `client-ready` are just the messages.

## Workflow
1. **Get the facts**: title of the work, what it is in plain words, the link, who to thank.
2. **Draft with the template** (see `references/templates.md`):
   ```
   Hello <name or all>,
   Our new <film/reel/project>, <Title>, is now live:
   <link>
   Watch in 4K with headphones.
   Thank you for <your support / your work on it>.
   ```
   - The link goes on its own line so WhatsApp and LinkedIn render a preview card.
   - "Watch in 4K with headphones." only for video with a 4K/hi-fi version (YouTube); for an Instagram link use "Best watched with sound on." or nothing.
3. **Adapt per audience:**
   - Client: thank them for the trust; no asks.
   - Collaborators: credit their role; offer to send the master file or stills.
   - Network: one line of context (what problem/idea), no tagging spam.
4. **Remove**: emoji, exclamation marks beyond one, "please like and share", hashtags in DMs, filler ("I'm super excited to announce").
5. **LinkedIn post version**: 3–6 short lines, the link on its own line, no emoji, hashtags 0–3 at the end, the first ~210 characters say what it is.
6. **Check** with `social-captions-hashtags/scripts/check_copy.py` (headings `## WhatsApp`, `## LinkedIn`): it flags emoji in WhatsApp text and length issues.
7. **Hand over** the drafts. Say clearly: "These are drafts; I haven't sent anything."

## Quality bar
- [ ] No emoji.
- [ ] The link is present, complete, on its own line, and is the URL the user gave.
- [ ] "Watch in 4K with headphones." present for 4K films (and only where a 4K version exists).
- [ ] WhatsApp message ≤ 5 lines; LinkedIn post ≤ 3,000 characters with the point in the first ~210.
- [ ] Names, titles and credits spelled exactly as the user gave them.
- [ ] No asks for likes/shares in personal messages.
- [ ] Nothing was sent by the agent.

## Common mistakes
- **Over-excited tone.** Emoji, "!!!", "super excited" read as spam to clients and seniors. Calm and short reads as confident.
- **Link buried mid-sentence.** No preview card, and people miss it. Put it on its own line.
- **Same message to a client and to friends.** Adjust the thank-you and the context.
- **Mass-tagging on LinkedIn.** Tag only people who worked on it, with their consent.
- **Shortened or tracking links in personal messages** look suspicious. Use the clean platform URL.
- **Sending on the user's behalf.** Never; even with a connector, drafts only unless the user explicitly sends.

## Verify before done
1. Run the copy checker on the drafts file and show the output (no emoji warning, lengths OK).
2. Open or fetch the link once to confirm it resolves (or ask the user to confirm if it is private/unlisted).
3. Re-read each draft against the intake: right audience, right name, right link.

## Handover
- `messages_<post-id>.md`: one section per audience and channel, ready to paste.
- A one-line note: "Drafts only; nothing has been sent."

## Examples
1. "Write a WhatsApp message to send our new 3D film to friends and family." → 4–5 lines, no emoji, link on its own line, "Watch in 4K with headphones."
2. "LinkedIn post announcing the film we made for a client, keep it minimal." → 4–6 lines, credit to the team by role, link, no emoji, 0–3 hashtags.
3. "Message to the client with the final link and a thank-you." → polite note, link, offer of master files, no hype.
4. "Thank the sound designer and colourist and share the link." → collaborator version crediting roles, offer to send stills.

## References
- `references/templates.md`: message templates per audience and channel; read when drafting.
- `references/sources.md`: sources.
