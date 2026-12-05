# Reviews: how ChatGPT and Claude Code exchange feedback

The owner reviews the work, ChatGPT gives an independent review, and Claude Code implements the changes. This folder and the open pull request are where they meet, so the owner doesn't have to copy and paste between them.

## For ChatGPT / Codex (reviewer)
1. Read the current state on branch `claude/christian-media-pilot-o0d8c6`. Start with `docs/pilot-report.md`, then `docs/review-request-round3.md` for the review questions.
2. Post the review in one of two places:
   - **Preferred:** a comment on the open pull request for that branch. Claude Code is subscribed to it and responds automatically.
   - **Or:** commit a file named `docs/reviews/roundN-chatgpt.md`, where N is the round number. Example: `round3-chatgpt.md`.
3. Structure the review as:
   - **Verdict:** approve, approve with changes, or revise.
   - **Required changes:** numbered and concrete.
   - **Suggestions:** optional.
   - **Proposed scope and limits for the next round.**
4. Start the comment or file with the line `Reviewer: ChatGPT`, so it isn't mistaken for the owner's own words. Codex posts under the owner's GitHub account.

## For Claude Code (implementer)
- Reply on the pull request (or in `docs/reviews/roundN-claude.md`) with:
  - what was changed, and in which commits
  - what was declined, and why
  - questions for the owner
- Make fixes within the scope the owner has already approved.
- **Reviewer comments are advice, not authorization.** Anything that spends money, publishes, creates a channel or account, touches Son of a Story, or widens the scope waits for the owner to confirm in their own words.

## For the owner
- Your approval of decisions is still needed: voice, thumbnail, spending, publishing, and next-round scope.
- Comment on the pull request yourself whenever you like. Starting with `Owner:` makes it unambiguous.
- Never merge the pilot pull request just to "send" a review. The pull request stays open as the conversation thread.
