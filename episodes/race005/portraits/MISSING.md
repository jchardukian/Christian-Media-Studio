# race005 portraits: status (reserve race, NT names; not scheduled)

The renderer loads faces from `episodes/race005/portraits/<Name>.png` first, then from `episodes/race001/portraits/`.

**Faces on screen** (reused from race001, $0): Peter, Paul, Moses, Abraham, David, Elijah, Isaac, Solomon.

**Group bars:** the bar is several people with one name, so it never gets one person's face. These show a code-drawn group
emblem with an "Every X, grouped" subtitle and need no portrait:
- John, Simon, Herod, James, Joseph, Philip and Jacob (`group`);
- Mary (`group_w`).

## Missing (code-drawn "man" emblem for now)
Each of these is one person, and each is on screen in the top 10 at some point:

| Name | Who |
|---|---|
| Pilate | Pontius Pilate, Roman governor |
| Isaiah | the prophet |
| Jonah | the prophet |
| Zebedee | father of James and John |
| Perez | son of Judah (Matthew 1 genealogy) |
| Hezron | son of Perez (Matthew 1) |
| Amminadab | ancestor of David (Matthew 1) |
| Nahshon | ancestor of David (Matthew 1) |
| Salmon | father of Boaz (Matthew 1) |

9 portraits at $0.08 each = **$0.72**. None has been generated; that needs owner approval.

Only Pilate is a narrated name that holds a top-10 place for long. The five genealogy names show only in the first
seconds (Matthew 1). Generating Pilate alone ($0.08) would cover most of the screen time.
To fill a slot, drop a square PNG named `<Name>.png` here and re-render. No code change is needed.
