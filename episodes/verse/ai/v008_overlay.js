// Verse in Context v008, Mark 1:40-42 with Leviticus 13:45-46 (story Short). The hook title is a spoken summary, not
// scripture, so no quotation marks. Cards name their script ref (src) and show its display_text ("…" where mid-verse).
// Mark 1:41 sits inside the card's “ ”, so its inner quotation takes single marks (‘I want to. Be made clean.’): display only;
// the script's text (checked by tools/scripture.py) keeps the WEB's marks. keepQuote keeps ‘I on the line with "want to".
const LEV_AND = (w, b) => w(/^And$/, b('k2').start);          // "Unclean! Unclean! And it said, He shall…": card hand-over
VERSE_SHORT({
  ref: 'Mark 1:40–42',
  hook: { lines: ['He touched him', 'before he healed him'], size: 100, y: 760, shrink: 3.2 },
  cards: [
    { ref: 'Leviticus 13:45', src: 'LEV 13:45', t0: (w, b) => w(/^Unclean/, b('k2').start) - 0.3, t1: (w, b) => LEV_AND(w, b) - 0.5 },
    { ref: 'Leviticus 13:46', src: 'LEV 13:46', t0: (w, b) => LEV_AND(w, b) - 0.1, t1: (w, b) => b('k2').end + 0.3 },
    { ref: 'Mark 1:40', src: 'MAR 1:40', t0: (w, b) => w(/^If$/, b('k3').start) - 0.3, t1: (w, b) => b('k3').end + 0.3 },
    { ref: 'Mark 1:41', main: true, keepQuote: true, text: 'Being moved with compassion, he stretched out his hand, and touched him, and said to him, ‘I want to. Be made clean.’',
      t0: (w, b) => w(/^Being$/, b('k4').start) - 0.3, t1: (w, b) => b('k4').end + 0.35 },
    { ref: 'Mark 1:42', src: 'MAR 1:42', t0: (w, b) => w(/^immediately$/, b('k5').start) - 0.3, t1: (w, b) => b('k5').sentences[0].end + 0.3 },
  ],
});
