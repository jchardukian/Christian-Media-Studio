// Verse in Context v003, Philippians 4:13
VERSE_SHORT({
  ref: 'Philippians 4:13',
  hook: { lines: ['“I can do', 'all things', 'through Christ”'], size: 112, y: 760, shrink: 2.7 },
  cards: [
    { ref: 'Philippians 4:11', text: 'I have learned in whatever state I am, to be content in it.',
      t0: (w, b) => b('p2').sentences[1].start - 0.3, t1: (w, b) => b('p2').sentences[2].start - 0.6 },
    { ref: 'Philippians 4:12', text: 'I know how to be humbled, and I also know how to abound.',
      t0: (w, b) => b('p2').sentences[2].start - 0.2, t1: (w, b) => b('p2').end + 0.3 },
    { ref: 'Philippians 4:13', main: true, text: 'I can do all things through Christ who strengthens me.',
      t0: (w, b) => w(/^can$/, b('p3').start) - 0.5, t1: (w, b) => b('p3').end + 0.3 },
  ],
});
