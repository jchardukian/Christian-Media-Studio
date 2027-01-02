// Verse in Context v002, Matthew 7:1 "Judge not"
VERSE_SHORT({
  ref: 'Matthew 7:1',
  hook: { lines: ['“Don’t judge”'], size: 132, y: 760, shrink: 2.7 },
  cards: [
    { ref: 'Matthew 7:1', main: true, text: 'Don’t judge, so that you won’t be judged.', t0: (w, b) => w(/^Don/, b('m2').start) - 0.3, t1: (w, b) => b('m2').end + 0.3 },
    { ref: 'Matthew 7:5', text: 'You hypocrite! First remove the beam out of your own eye, and then you can see clearly to remove the speck out of your brother’s eye.',
      t0: (w, b) => w(/^You$/, b('m3').start) - 0.3, t1: (w, b) => b('m3').end + 0.3 },
    { ref: 'Matthew 7:16', text: 'By their fruits you will know them.', t0: (w, b) => w(/^By$/, b('m4').start) - 0.3, t1: (w, b) => b('m4').sentences[0].end + 0.3 },
  ],
});
