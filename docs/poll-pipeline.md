# The "you pick the next story" pipeline

**Owner, 2026-12-04:** "This will force us to have the next 4 videos always in the pipeline. Not necessarily made already but the ideas. We can always create the video once it's voted on and if no votes then we just choose one of the options."

## How it works
1. **Four slots, always full.**
   - At any time there are 4 upcoming episodes. Each has a topic, a passage, a modern lead character and a painted thumbnail.
   - The thumbnail costs about $0.08 and nothing else is made yet.
2. **Every episode ends with the poll card** showing the current 4, numbered 1–4: "Comment 1, 2, 3 or 4 below."
3. **The next topic follows the default order below.** Owner, 2026-12-04: "you could probably just pick one of the options because no one is going to check back to see which got the most votes".
   - The owner doesn't need to tally anything.
   - If the comments ever show a clear favourite, the owner mentions it and that topic moves up. That's optional.
4. **Honesty rule:** never say "you voted for this" unless viewers actually did. The poll's real value is comment engagement and showing what's coming next.
5. **The winner gets made.** Its thumbnail becomes the real thumbnail, and its thumbnail character becomes the episode's lead.
6. **Refill the empty slot** with the next idea from the topic list, `docs/launch-package.md` §7. That means one new thumbnail per episode, about $0.08. The other 3 options carry over, so they're never wasted.
7. **Shorts per long-form** (owner, 2026-12-05): "2 shorts minimum for every long form we post. If there's more opportunity and makes sense we can do 3 per long form video." They post on separate days after the long-form and point back to it.
8. **Shorts point to the poll too.** A Short's end card can show the same 4 options, or the long-form it was cut from.

## Current slots (from the ep001 end card)

| # | Topic | Passage | Lead (from the thumbnail) | Thumbnail | Default order |
|---|---|---|---|---|---|
| 1 | Worry | Matthew 6:25–34 | nurse, late 20s, teal scrubs | `deliverables/thumbnails/v6/thumb_worry.jpg` | 1st (strongest search demand) |
| 2 | Unanswered prayer | Luke 18:1–8; 2 Corinthians 12:7–10 | father, 40s, grey hoodie | `thumb_prayer.jpg` | 2nd |
| 3 | Loneliness | 1 Kings 19; Psalm 25:16 | young man, mid-20s, olive jacket | `thumb_alone.jpg` | 3rd |
| 4 | Doubt | John 20:24–29; Mark 9:24 | teen girl, about 16, mustard hoodie | `thumb_doubt.jpg` | 4th |

**Next to refill an empty slot:** habits (Proverbs 6), then waiting (Abraham and Sarah), anger (Jonah 4) and comparison (Matthew 20). Analytics may reorder these.

## Notes
- **Every episode still needs the owner's go-ahead**, and nothing is published without "Approved to publish". The vote only decides the order.
- **I can't read YouTube or TikTok comments from here.** The owner tallies the comments and sends the result.
- **The poll card is made fresh for each episode** with the current 4. It's built in code at $0 (`episodes/ep001/ai/endcard.js`).
