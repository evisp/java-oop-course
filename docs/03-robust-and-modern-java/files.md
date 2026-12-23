# Files

*Data that outlives the program*

<p class="meta"><span class="badge">50 minutes</span><span class="badge">Week 9, session 2</span><span class="badge badge--accent">Needs: Exceptions</span><a class="badge badge--link" href="https://github.com/evisp/java-oop-lectures/tree/main/week-09-exceptions-and-files">Lecture code</a></p>

**What you will learn**

- How to save objects to a file and load them back, as text and as binary data
- How try-with-resources makes sure a file is always closed, even when something fails
- How to read real data that contains mistakes without stopping at the first one

## The problem

The online shop from the last lecture restarts its servers every night at three o'clock to install updates. When a program stops, everything it held in memory is gone: every order, every customer, every basket. Yet the next morning, your order history is still there.

The shop also receives a file from its warehouse every evening, with the day's deliveries. It has a few thousand lines, some of them typed by people, and a few of them are wrong: a missing field, a price with a letter in it. The shop has to process every good line and report the bad ones, instead of giving up at the first one.

Where does the order history wait overnight? And how does a program read a file it did not write, when it knows that some of the lines will be wrong?

## Building the idea

### Somewhere that outlives the program

Objects live in memory, and memory belongs to the running program. When the program ends, so do they. A file lives on the disk, and it is still there after the program, and the computer, have been switched off.

<svg viewBox="0 0 520 216" role="img" xmlns="http://www.w3.org/2000/svg"><title>Saving before the program closes, loading when it starts</title><desc>Run 1 holds three objects in memory and saves them to orders.csv on disk. Then the program closes and memory is empty. Run 2 loads orders.csv and has the same three objects again.</desc><text x="16" y="20" font-family="Inter, sans-serif" font-size="10.5" fill="var(--c-muted)" font-weight="600">memory</text><text x="16" y="136" font-family="Inter, sans-serif" font-size="10.5" fill="var(--c-muted)" font-weight="600">disk</text><rect x="16" y="28" width="150" height="76" rx="8" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1.5"/><text x="91" y="46" font-family="Source Serif 4, Georgia, serif" font-size="12.5" fill="var(--c-ink)" font-weight="700" text-anchor="middle">Run 1</text><rect x="32" y="58" width="34" height="30" rx="5" fill="var(--c-raised)" stroke="var(--c-accent)" stroke-width="1.5"/><rect x="74" y="58" width="34" height="30" rx="5" fill="var(--c-raised)" stroke="var(--c-accent)" stroke-width="1.5"/><rect x="116" y="58" width="34" height="30" rx="5" fill="var(--c-raised)" stroke="var(--c-accent)" stroke-width="1.5"/><rect x="185" y="28" width="150" height="76" rx="8" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1.5" stroke-dasharray="5 4"/><text x="260" y="62" font-family="Inter, sans-serif" font-size="11" fill="var(--c-muted)" text-anchor="middle">program closed</text><text x="260" y="78" font-family="Inter, sans-serif" font-size="11" fill="var(--c-muted)" text-anchor="middle">memory is empty</text><rect x="354" y="28" width="150" height="76" rx="8" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1.5"/><text x="429" y="46" font-family="Source Serif 4, Georgia, serif" font-size="12.5" fill="var(--c-ink)" font-weight="700" text-anchor="middle">Run 2</text><rect x="370" y="58" width="34" height="30" rx="5" fill="var(--c-raised)" stroke="var(--c-accent)" stroke-width="1.5"/><rect x="412" y="58" width="34" height="30" rx="5" fill="var(--c-raised)" stroke="var(--c-accent)" stroke-width="1.5"/><rect x="454" y="58" width="34" height="30" rx="5" fill="var(--c-raised)" stroke="var(--c-accent)" stroke-width="1.5"/><path d="M222 128 h62 l14 14 v38 h-76 z" fill="var(--c-surface)" stroke="var(--c-accent)" stroke-width="2"/><text x="260" y="160" font-family="JetBrains Mono, monospace" font-size="11" fill="var(--c-ink)" font-weight="700" text-anchor="middle">orders.csv</text><line x1="120" y1="106" x2="218" y2="150" stroke="var(--c-accent)" stroke-width="2"/><polyline points="210.0,150.6 218,150 213.2,143.6" fill="none" stroke="var(--c-accent)" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><text x="150" y="146" font-family="Inter, sans-serif" font-size="11" fill="var(--c-accent)" font-weight="700" text-anchor="middle">save</text><line x1="302" y1="150" x2="400" y2="106" stroke="var(--c-accent)" stroke-width="2"/><polyline points="395.2,112.4 400,106 392.0,105.4" fill="none" stroke="var(--c-accent)" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><text x="370" y="146" font-family="Inter, sans-serif" font-size="11" fill="var(--c-accent)" font-weight="700" text-anchor="middle">load</text><text x="16" y="206" font-family="Inter, sans-serif" font-size="12" fill="var(--c-muted)">Objects live only while the program runs. A file is still there tomorrow.</text></svg>

So the shop does two things. Before it stops, it writes what it needs into a file. When it starts, it reads the file and builds the same objects again. Nothing in the file is an object. It holds enough about each object to make a new one exactly like it.

### Two ways to write the same order

There is more than one way to write an order into a file. Look at the receipt in your email, and at the barcode on the parcel label. Both describe the same order. The receipt is written for people: you can read it, check it, and correct it by hand. The barcode is written for machines: the scanner reads it in one go, and a person cannot read it at all.

Files come in the same two kinds. Here is one order line written both ways:

<svg viewBox="0 0 520 186" role="img" xmlns="http://www.w3.org/2000/svg"><title>One order line as text and as binary</title><desc>The order line 1042, Desk lamp, 2, 29.00 written as text is 22 characters, one byte each. Written as binary it is 27 bytes: 4 bytes for the int 1042, 2 bytes of length and 9 letters for Desk lamp, 4 bytes for the int 2, and 8 bytes for the double 29.00.</desc><text x="16" y="22" font-family="Inter, sans-serif" font-size="11.5" fill="var(--c-ink)" font-weight="700">As text: one byte per character</text><text x="504" y="22" font-family="JetBrains Mono, monospace" font-size="11" fill="var(--c-accent)" font-weight="700" text-anchor="end">22 bytes</text><rect x="16" y="30" width="19" height="26" rx="3" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1"/><text x="25.5" y="47" font-family="JetBrains Mono, monospace" font-size="11" fill="var(--c-ink)" text-anchor="middle">1</text><rect x="37" y="30" width="19" height="26" rx="3" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1"/><text x="46.5" y="47" font-family="JetBrains Mono, monospace" font-size="11" fill="var(--c-ink)" text-anchor="middle">0</text><rect x="58" y="30" width="19" height="26" rx="3" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1"/><text x="67.5" y="47" font-family="JetBrains Mono, monospace" font-size="11" fill="var(--c-ink)" text-anchor="middle">4</text><rect x="79" y="30" width="19" height="26" rx="3" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1"/><text x="88.5" y="47" font-family="JetBrains Mono, monospace" font-size="11" fill="var(--c-ink)" text-anchor="middle">2</text><rect x="100" y="30" width="19" height="26" rx="3" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1"/><text x="109.5" y="47" font-family="JetBrains Mono, monospace" font-size="11" fill="var(--c-ink)" text-anchor="middle">,</text><rect x="121" y="30" width="19" height="26" rx="3" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1"/><text x="130.5" y="47" font-family="JetBrains Mono, monospace" font-size="11" fill="var(--c-ink)" text-anchor="middle">D</text><rect x="142" y="30" width="19" height="26" rx="3" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1"/><text x="151.5" y="47" font-family="JetBrains Mono, monospace" font-size="11" fill="var(--c-ink)" text-anchor="middle">e</text><rect x="163" y="30" width="19" height="26" rx="3" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1"/><text x="172.5" y="47" font-family="JetBrains Mono, monospace" font-size="11" fill="var(--c-ink)" text-anchor="middle">s</text><rect x="184" y="30" width="19" height="26" rx="3" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1"/><text x="193.5" y="47" font-family="JetBrains Mono, monospace" font-size="11" fill="var(--c-ink)" text-anchor="middle">k</text><rect x="205" y="30" width="19" height="26" rx="3" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1"/><text x="214.5" y="47" font-family="JetBrains Mono, monospace" font-size="11" fill="var(--c-ink)" text-anchor="middle">␣</text><rect x="226" y="30" width="19" height="26" rx="3" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1"/><text x="235.5" y="47" font-family="JetBrains Mono, monospace" font-size="11" fill="var(--c-ink)" text-anchor="middle">l</text><rect x="247" y="30" width="19" height="26" rx="3" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1"/><text x="256.5" y="47" font-family="JetBrains Mono, monospace" font-size="11" fill="var(--c-ink)" text-anchor="middle">a</text><rect x="268" y="30" width="19" height="26" rx="3" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1"/><text x="277.5" y="47" font-family="JetBrains Mono, monospace" font-size="11" fill="var(--c-ink)" text-anchor="middle">m</text><rect x="289" y="30" width="19" height="26" rx="3" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1"/><text x="298.5" y="47" font-family="JetBrains Mono, monospace" font-size="11" fill="var(--c-ink)" text-anchor="middle">p</text><rect x="310" y="30" width="19" height="26" rx="3" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1"/><text x="319.5" y="47" font-family="JetBrains Mono, monospace" font-size="11" fill="var(--c-ink)" text-anchor="middle">,</text><rect x="331" y="30" width="19" height="26" rx="3" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1"/><text x="340.5" y="47" font-family="JetBrains Mono, monospace" font-size="11" fill="var(--c-ink)" text-anchor="middle">2</text><rect x="352" y="30" width="19" height="26" rx="3" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1"/><text x="361.5" y="47" font-family="JetBrains Mono, monospace" font-size="11" fill="var(--c-ink)" text-anchor="middle">,</text><rect x="373" y="30" width="19" height="26" rx="3" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1"/><text x="382.5" y="47" font-family="JetBrains Mono, monospace" font-size="11" fill="var(--c-ink)" text-anchor="middle">2</text><rect x="394" y="30" width="19" height="26" rx="3" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1"/><text x="403.5" y="47" font-family="JetBrains Mono, monospace" font-size="11" fill="var(--c-ink)" text-anchor="middle">9</text><rect x="415" y="30" width="19" height="26" rx="3" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1"/><text x="424.5" y="47" font-family="JetBrains Mono, monospace" font-size="11" fill="var(--c-ink)" text-anchor="middle">.</text><rect x="436" y="30" width="19" height="26" rx="3" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1"/><text x="445.5" y="47" font-family="JetBrains Mono, monospace" font-size="11" fill="var(--c-ink)" text-anchor="middle">0</text><rect x="457" y="30" width="19" height="26" rx="3" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1"/><text x="466.5" y="47" font-family="JetBrains Mono, monospace" font-size="11" fill="var(--c-ink)" text-anchor="middle">0</text><text x="16" y="92" font-family="Inter, sans-serif" font-size="11.5" fill="var(--c-ink)" font-weight="700">As binary: each value as its own bytes</text><text x="504" y="92" font-family="JetBrains Mono, monospace" font-size="11" fill="var(--c-accent)" font-weight="700" text-anchor="end">27 bytes</text><rect x="16.0" y="100" width="15.600000000000001" height="26" rx="3" fill="var(--c-raised)" stroke="var(--c-accent)" stroke-width="1"/><text x="23.8" y="117" font-family="JetBrains Mono, monospace" font-size="8.5" fill="var(--c-ink)" text-anchor="middle">00</text><rect x="33.6" y="100" width="15.600000000000001" height="26" rx="3" fill="var(--c-raised)" stroke="var(--c-accent)" stroke-width="1"/><text x="41.400000000000006" y="117" font-family="JetBrains Mono, monospace" font-size="8.5" fill="var(--c-ink)" text-anchor="middle">00</text><rect x="51.2" y="100" width="15.600000000000001" height="26" rx="3" fill="var(--c-raised)" stroke="var(--c-accent)" stroke-width="1"/><text x="59.0" y="117" font-family="JetBrains Mono, monospace" font-size="8.5" fill="var(--c-ink)" text-anchor="middle">04</text><rect x="68.80000000000001" y="100" width="15.600000000000001" height="26" rx="3" fill="var(--c-raised)" stroke="var(--c-accent)" stroke-width="1"/><text x="76.60000000000001" y="117" font-family="JetBrains Mono, monospace" font-size="8.5" fill="var(--c-ink)" text-anchor="middle">12</text><line x1="16" y1="132" x2="84.4" y2="132" stroke="var(--c-accent)" stroke-width="1.5"/><text x="50.2" y="146" font-family="Inter, sans-serif" font-size="9.5" fill="var(--c-muted)" text-anchor="middle">int 1042</text><rect x="90.4" y="100" width="15.600000000000001" height="26" rx="3" fill="var(--c-raised)" stroke="var(--c-accent)" stroke-width="1"/><text x="98.2" y="117" font-family="JetBrains Mono, monospace" font-size="8.5" fill="var(--c-ink)" text-anchor="middle">00</text><rect x="108.0" y="100" width="15.600000000000001" height="26" rx="3" fill="var(--c-raised)" stroke="var(--c-accent)" stroke-width="1"/><text x="115.8" y="117" font-family="JetBrains Mono, monospace" font-size="8.5" fill="var(--c-ink)" text-anchor="middle">09</text><rect x="125.60000000000001" y="100" width="15.600000000000001" height="26" rx="3" fill="var(--c-raised)" stroke="var(--c-accent)" stroke-width="1"/><text x="133.4" y="117" font-family="JetBrains Mono, monospace" font-size="8.5" fill="var(--c-ink)" text-anchor="middle">D</text><rect x="143.20000000000002" y="100" width="15.600000000000001" height="26" rx="3" fill="var(--c-raised)" stroke="var(--c-accent)" stroke-width="1"/><text x="151.00000000000003" y="117" font-family="JetBrains Mono, monospace" font-size="8.5" fill="var(--c-ink)" text-anchor="middle">e</text><rect x="160.8" y="100" width="15.600000000000001" height="26" rx="3" fill="var(--c-raised)" stroke="var(--c-accent)" stroke-width="1"/><text x="168.60000000000002" y="117" font-family="JetBrains Mono, monospace" font-size="8.5" fill="var(--c-ink)" text-anchor="middle">s</text><rect x="178.4" y="100" width="15.600000000000001" height="26" rx="3" fill="var(--c-raised)" stroke="var(--c-accent)" stroke-width="1"/><text x="186.20000000000002" y="117" font-family="JetBrains Mono, monospace" font-size="8.5" fill="var(--c-ink)" text-anchor="middle">k</text><rect x="196.0" y="100" width="15.600000000000001" height="26" rx="3" fill="var(--c-raised)" stroke="var(--c-accent)" stroke-width="1"/><text x="203.8" y="117" font-family="JetBrains Mono, monospace" font-size="8.5" fill="var(--c-ink)" text-anchor="middle">␣</text><rect x="213.60000000000002" y="100" width="15.600000000000001" height="26" rx="3" fill="var(--c-raised)" stroke="var(--c-accent)" stroke-width="1"/><text x="221.40000000000003" y="117" font-family="JetBrains Mono, monospace" font-size="8.5" fill="var(--c-ink)" text-anchor="middle">l</text><rect x="231.20000000000002" y="100" width="15.600000000000001" height="26" rx="3" fill="var(--c-raised)" stroke="var(--c-accent)" stroke-width="1"/><text x="239.00000000000003" y="117" font-family="JetBrains Mono, monospace" font-size="8.5" fill="var(--c-ink)" text-anchor="middle">a</text><rect x="248.8" y="100" width="15.600000000000001" height="26" rx="3" fill="var(--c-raised)" stroke="var(--c-accent)" stroke-width="1"/><text x="256.6" y="117" font-family="JetBrains Mono, monospace" font-size="8.5" fill="var(--c-ink)" text-anchor="middle">m</text><rect x="266.4" y="100" width="15.600000000000001" height="26" rx="3" fill="var(--c-raised)" stroke="var(--c-accent)" stroke-width="1"/><text x="274.2" y="117" font-family="JetBrains Mono, monospace" font-size="8.5" fill="var(--c-ink)" text-anchor="middle">p</text><line x1="90.4" y1="132" x2="282.0" y2="132" stroke="var(--c-accent)" stroke-width="1.5"/><text x="186.20000000000002" y="146" font-family="Inter, sans-serif" font-size="9.5" fill="var(--c-muted)" text-anchor="middle">length, then letters</text><rect x="288.0" y="100" width="15.600000000000001" height="26" rx="3" fill="var(--c-raised)" stroke="var(--c-accent)" stroke-width="1"/><text x="295.8" y="117" font-family="JetBrains Mono, monospace" font-size="8.5" fill="var(--c-ink)" text-anchor="middle">00</text><rect x="305.6" y="100" width="15.600000000000001" height="26" rx="3" fill="var(--c-raised)" stroke="var(--c-accent)" stroke-width="1"/><text x="313.40000000000003" y="117" font-family="JetBrains Mono, monospace" font-size="8.5" fill="var(--c-ink)" text-anchor="middle">00</text><rect x="323.2" y="100" width="15.600000000000001" height="26" rx="3" fill="var(--c-raised)" stroke="var(--c-accent)" stroke-width="1"/><text x="331.0" y="117" font-family="JetBrains Mono, monospace" font-size="8.5" fill="var(--c-ink)" text-anchor="middle">00</text><rect x="340.8" y="100" width="15.600000000000001" height="26" rx="3" fill="var(--c-raised)" stroke="var(--c-accent)" stroke-width="1"/><text x="348.6" y="117" font-family="JetBrains Mono, monospace" font-size="8.5" fill="var(--c-ink)" text-anchor="middle">02</text><line x1="288.0" y1="132" x2="356.4" y2="132" stroke="var(--c-accent)" stroke-width="1.5"/><text x="322.2" y="146" font-family="Inter, sans-serif" font-size="9.5" fill="var(--c-muted)" text-anchor="middle">int 2</text><rect x="362.4" y="100" width="15.600000000000001" height="26" rx="3" fill="var(--c-raised)" stroke="var(--c-accent)" stroke-width="1"/><text x="370.2" y="117" font-family="JetBrains Mono, monospace" font-size="8.5" fill="var(--c-ink)" text-anchor="middle">40</text><rect x="380.0" y="100" width="15.600000000000001" height="26" rx="3" fill="var(--c-raised)" stroke="var(--c-accent)" stroke-width="1"/><text x="387.8" y="117" font-family="JetBrains Mono, monospace" font-size="8.5" fill="var(--c-ink)" text-anchor="middle">3D</text><rect x="397.59999999999997" y="100" width="15.600000000000001" height="26" rx="3" fill="var(--c-raised)" stroke="var(--c-accent)" stroke-width="1"/><text x="405.4" y="117" font-family="JetBrains Mono, monospace" font-size="8.5" fill="var(--c-ink)" text-anchor="middle">00</text><rect x="415.2" y="100" width="15.600000000000001" height="26" rx="3" fill="var(--c-raised)" stroke="var(--c-accent)" stroke-width="1"/><text x="423.0" y="117" font-family="JetBrains Mono, monospace" font-size="8.5" fill="var(--c-ink)" text-anchor="middle">00</text><rect x="432.79999999999995" y="100" width="15.600000000000001" height="26" rx="3" fill="var(--c-raised)" stroke="var(--c-accent)" stroke-width="1"/><text x="440.59999999999997" y="117" font-family="JetBrains Mono, monospace" font-size="8.5" fill="var(--c-ink)" text-anchor="middle">00</text><rect x="450.4" y="100" width="15.600000000000001" height="26" rx="3" fill="var(--c-raised)" stroke="var(--c-accent)" stroke-width="1"/><text x="458.2" y="117" font-family="JetBrains Mono, monospace" font-size="8.5" fill="var(--c-ink)" text-anchor="middle">00</text><rect x="468.0" y="100" width="15.600000000000001" height="26" rx="3" fill="var(--c-raised)" stroke="var(--c-accent)" stroke-width="1"/><text x="475.8" y="117" font-family="JetBrains Mono, monospace" font-size="8.5" fill="var(--c-ink)" text-anchor="middle">00</text><rect x="485.6" y="100" width="15.600000000000001" height="26" rx="3" fill="var(--c-raised)" stroke="var(--c-accent)" stroke-width="1"/><text x="493.40000000000003" y="117" font-family="JetBrains Mono, monospace" font-size="8.5" fill="var(--c-ink)" text-anchor="middle">00</text><line x1="362.4" y1="132" x2="501.2" y2="132" stroke="var(--c-accent)" stroke-width="1.5"/><text x="431.79999999999995" y="146" font-family="Inter, sans-serif" font-size="9.5" fill="var(--c-muted)" text-anchor="middle">double 29.00</text><text x="16" y="176" font-family="Inter, sans-serif" font-size="12" fill="var(--c-muted)">Text has to be read and turned back into numbers. Binary is read straight into them.</text></svg>

As **text**, every value is turned into characters. The quantity 2 becomes the character `2`, and the price becomes the five characters `29.00`. Any editor can show the file, and any person can fix a line in it. To use the values again, the program has to read the characters and turn them back into numbers.

As **binary**, every value is written as the bytes the computer already keeps in memory. An `int` is always 4 bytes, and a `double` is always 8 bytes, whatever its value. Reading it back needs no conversion, and a `double` comes back exactly. Here the binary version is longer, because these numbers are short as text. In a whole file the binary version is usually smaller, because text repeats labels and separators on every line.

There is a third way. Instead of writing each value, a program can pack up its objects whole, the way a removal company moves a shelf with everything still on it. It is the least work, and it only fits back into the same kind of shelf: if the shelf has changed, the load no longer fits.

### Open, use, close

Writing to a file takes three steps: open it, write, close it. Closing matters. Until a file is closed, part of what you wrote may still be waiting in memory, and another program may not be allowed to open the file.

But writing can fail halfway: the disk is full, or the program throws while preparing the next line. The close has to happen anyway.

<svg viewBox="0 0 520 162" role="img" xmlns="http://www.w3.org/2000/svg"><title>try-with-resources closes the file on every path</title><desc>Open, then use, then close. Whether the block ends normally or throws an exception, the path leads to close, which Java does by itself.</desc><rect x="16" y="40" width="128" height="52" rx="8" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1.5"/><text x="80" y="62" font-family="Source Serif 4, Georgia, serif" font-size="13" fill="var(--c-ink)" font-weight="700" text-anchor="middle">open</text><text x="80" y="80" font-family="JetBrains Mono, monospace" font-size="9.5" fill="var(--c-muted)" text-anchor="middle">try (... = open)</text><rect x="196" y="40" width="128" height="52" rx="8" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1.5"/><text x="260" y="62" font-family="Source Serif 4, Georgia, serif" font-size="13" fill="var(--c-ink)" font-weight="700" text-anchor="middle">use</text><text x="260" y="80" font-family="JetBrains Mono, monospace" font-size="9.5" fill="var(--c-muted)" text-anchor="middle">{ read or write }</text><rect x="376" y="40" width="128" height="52" rx="8" fill="var(--c-raised)" stroke="var(--c-accent)" stroke-width="2"/><text x="440" y="62" font-family="Source Serif 4, Georgia, serif" font-size="13" fill="var(--c-ink)" font-weight="700" text-anchor="middle">close</text><text x="440" y="80" font-family="JetBrains Mono, monospace" font-size="9.5" fill="var(--c-muted)" text-anchor="middle">Java does this</text><line x1="144" y1="66" x2="192" y2="66" stroke="var(--c-muted)" stroke-width="1.5"/><polyline points="185.0,69.8 192,66 185.0,62.2" fill="none" stroke="var(--c-muted)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/><line x1="324" y1="58" x2="372" y2="58" stroke="var(--c-muted)" stroke-width="1.5"/><polyline points="365.0,61.8 372,58 365.0,54.2" fill="none" stroke="var(--c-muted)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/><text x="348" y="46" font-family="Inter, sans-serif" font-size="9.5" fill="var(--c-muted)" text-anchor="middle">it ends</text><path d="M324 78 C 340 112, 356 112, 372 80" fill="none" stroke="var(--c-accent)" stroke-width="1.8"/><line x1="366" y1="88" x2="372" y2="80" stroke="var(--c-accent)" stroke-width="1.8"/><polyline points="370.9,87.9 372,80 364.7,83.3" fill="none" stroke="var(--c-accent)" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/><text x="348" y="124" font-family="Inter, sans-serif" font-size="9.5" fill="var(--c-accent)" font-weight="700" text-anchor="middle">or it throws</text><text x="16" y="152" font-family="Inter, sans-serif" font-size="12" fill="var(--c-muted)">Either way the file is closed, and nothing is left half written or locked.</text></svg>

### Reading what someone else wrote

A file you did not write can contain anything. The careful way to read the warehouse file is one line at a time, with a plan for each kind of problem:

- A line that cannot be read, such as a price with a letter in it, is set aside and reported. The next line is read as usual.
- A line that is fine but describes something the shop refuses, such as a delivery to an address the shop does not serve, is a refusal. It is reported too, separately, because a different person has to deal with it.
- A file that is missing altogether stops the whole job. There is nothing to read, and whoever started the job has to be told.

The same shape appears all around you:

- **A spreadsheet** can be saved as CSV, a text file that any program can open, or in its own binary format, which keeps the formulas and the colours.
- **A photo** is a binary file. Opening it in a text editor shows nonsense.
- **A game** saves your progress when you quit and loads it when you start again.

## Naming it

!!! abstract "Definitions"

    **File and path.** A file is named data on a disk. A path says where it is, such as `data/bank.csv`. A relative path like this one starts from the program's working directory.

    **Text file.** A file of characters, organised in lines. **CSV** (comma-separated values) is a text format with one record per line and the fields separated by commas.

    **Binary file.** A file of bytes that only the program that wrote it knows how to read. With `DataOutputStream`, each value is written as its bytes, and `DataInputStream` reads them back in the same order.

    **Serialization.** Writing whole objects to a file, and reading them back, with `ObjectOutputStream` and `ObjectInputStream`. Every class involved must implement `Serializable`.

    **`IOException`.** The checked exception for anything that goes wrong outside the program while reading or writing: a missing file, a full disk, no permission.

    **try-with-resources.** A `try` that opens a resource, such as a file, in brackets after `try`. Java closes it when the block ends, whether it ends normally or with an exception.

## In our bank

### A class for saving

Saving and loading is a job of its own, so it gets a class of its own, as week 6 asked. `Bank`, `Customer` and `Account` know nothing about files. `BankStorage` knows where the files are, and how each one is written:

```java
    public BankStorage(Path folder) {
        this.folder = folder;
        this.textFile = folder.resolve("bank.csv");
        this.binaryFile = folder.resolve("bank.dat");
        this.snapshotFile = folder.resolve("bank.ser");
    }
```

`Path.of("data")` in `ConsoleApp` gives the folder. `resolve` adds a file name to it.

### Text: a CSV file

The text file has three kinds of line, and the first field says which:

```text
BANK,Bank of Tirana
CUSTOMER,C-1001,Ada Lovelace
ACCOUNT,C-1001,AC-1001,CHECKING,500.00
ACCOUNT,C-1001,AC-1002,SAVINGS,2000.00
CUSTOMER,C-1002,Alan Turing
ACCOUNT,C-1002,AC-1003,CHECKING,2500.00
ACCOUNT,C-1002,AC-1004,TERM_DEPOSIT,5000.00
CUSTOMER,C-1003,Grace Hopper
ACCOUNT,C-1003,AC-1005,SAVINGS,1200.00
```

Writing it walks the bank, the customers and their accounts, and writes one line for each:

```java
    public void saveText(Bank bank) throws IOException {
        Files.createDirectories(folder);
        try (BufferedWriter out = Files.newBufferedWriter(textFile)) {
            out.write("BANK," + bank.getName());
            out.newLine();
            for (Customer customer : bank.getCustomers()) {
                out.write("CUSTOMER," + customer.getCustomerId() + ","
                        + customer.getName());
                out.newLine();
                for (Account account : customer.getAccounts()) {
                    out.write(String.join(",", "ACCOUNT",
                            customer.getCustomerId(),
                            account.getAccountNumber(),
                            account.getType().name(),
                            money(account.getBalance())));
                    out.newLine();
                }
            }
        }
    }
```

The `try (...)` is a try-with-resources. `out` is opened inside the brackets, and Java closes it at the closing brace of the block, whatever happens inside. The method declares `throws IOException` and does not catch it: `BankStorage` cannot fix a full disk, and its caller decides what to tell the person.

`getType().name()` writes the enum constant as it is spelled in the code, `CHECKING`. Loading turns it back with `AccountType.valueOf`.

Loading reads the file one line at a time:

```java
    public Bank loadText() throws IOException {
        Bank bank = null;
        try (BufferedReader in = Files.newBufferedReader(textFile)) {
            String line;
            int lineNumber = 0;
            while ((line = in.readLine()) != null) {
                lineNumber++;
                if (line.isBlank()) {
                    continue;
                }
                try {
                    bank = readLine(bank, line);
                } catch (IllegalArgumentException e) {
                    throw new IOException(textFile + ", line " + lineNumber
                            + ": " + e.getMessage(), e);
                }
            }
        }
        if (bank == null) {
            throw new IOException(textFile + " has no BANK line.");
        }
        moveCountersPast(bank);
        return bank;
    }
```

`readLine()` returns the next line, or `null` at the end of the file. `readLine(bank, line)` looks at the first field and builds a bank, a customer or an account. If a line is damaged, `readLine` throws an `IllegalArgumentException`. For our own save file, a damaged line means the file cannot be trusted, so loading stops. The exception is turned into an `IOException` that names the file and the line, and keeps the original exception as its *cause*, the last argument. Change `2500.00` to `25OO.00` in the file and start the program:

```text
Could not read the saved bank: data/bank.csv, line 6: not a number: 25OO.00
Starting with three sample customers.
```

### Binary: DataOutputStream

The binary file holds the same data as bytes. Before each list, the method writes how many items follow, so the reader knows how many to read:

```java
    public void saveBinary(Bank bank) throws IOException {
        Files.createDirectories(folder);
        try (DataOutputStream out = new DataOutputStream(
                new BufferedOutputStream(Files.newOutputStream(binaryFile)))) {
            out.writeUTF(bank.getName());
            List<Customer> customers = bank.getCustomers();
            out.writeInt(customers.size());
            for (Customer customer : customers) {
                out.writeUTF(customer.getCustomerId());
                out.writeUTF(customer.getName());
                List<Account> accounts = customer.getAccounts();
                out.writeInt(accounts.size());
                for (Account account : accounts) {
                    out.writeUTF(account.getAccountNumber());
                    out.writeUTF(account.getType().name());
                    out.writeDouble(account.getBalance());
                }
            }
        }
    }
```

Nothing in the file says where one value ends and the next begins. The only description of the format is this method, and `loadBinary` must make the same calls in the same order: `readUTF`, `readInt`, then for each customer `readUTF` twice, and so on. Read one value in a different order and every value after it is wrong.

### A snapshot: ObjectOutputStream

The third way is the shortest:

```java
    public void saveSnapshot(Bank bank) throws IOException {
        Files.createDirectories(folder);
        try (ObjectOutputStream out = new ObjectOutputStream(
                new BufferedOutputStream(
                        Files.newOutputStream(snapshotFile)))) {
            out.writeObject(bank);
        }
    }
```

One call writes the bank, its list of customers, every customer, and every account each of them holds. Java follows every reference and writes every object it reaches. For that, each class must say it agrees to be written:

```java
public abstract class Account
        implements HasBalance, Comparable<Account>, Serializable {

    private static final long serialVersionUID = 1L;
```

`Serializable` is an interface with no methods at all. Implementing it only says *this class may be written*. `serialVersionUID` is a version number for the class. If the class changes and the number does not match the one in the file, Java refuses to read the file, instead of loading something that no longer fits.

Reading a snapshot builds the objects without running their constructors, and `static` fields are never saved, because they belong to the class and not to any object. So after any load, `BankStorage` moves the two id counters past every id it has just read:

```java
    private static void moveCountersPast(Bank bank) {
        for (Customer customer : bank.getCustomers()) {
            Customer.noteIdInUse(customer.getCustomerId());
            for (Account account : customer.getAccounts()) {
                Account.noteNumberInUse(account.getAccountNumber());
            }
        }
    }
```

Without this, the next account opened after a restart would get the number `AC-1001`, which Ada already has.

### Three files, compared

Option 8 in the console saves the bank three ways, and reads each file back to check it:

```text
Saved the bank three ways:
  data/bank.csv    307 bytes   read back: 3 customers, 11200.00 EUR
  data/bank.dat    234 bytes   read back: 3 customers, 11200.00 EUR
  data/bank.ser    790 bytes   read back: 3 customers, 11200.00 EUR
```

<svg viewBox="0 0 520 176" role="img" xmlns="http://www.w3.org/2000/svg"><title>The size of the bank saved three ways</title><desc>bank.csv, text, 307 bytes. bank.dat, binary with DataOutputStream, 234 bytes. bank.ser, a snapshot with ObjectOutputStream, 790 bytes.</desc><text x="16" y="28" font-family="JetBrains Mono, monospace" font-size="11.5" fill="var(--c-ink)" font-weight="700">bank.csv</text><text x="16" y="43" font-family="Inter, sans-serif" font-size="9.5" fill="var(--c-muted)">text: any editor reads it</text><rect x="176" y="16" width="92.1" height="20" rx="4" fill="var(--c-raised)" stroke="var(--c-accent)" stroke-width="1.5"/><text x="276.1" y="30" font-family="JetBrains Mono, monospace" font-size="10.5" fill="var(--c-accent)" font-weight="700">307 bytes</text><text x="16" y="74" font-family="JetBrains Mono, monospace" font-size="11.5" fill="var(--c-ink)" font-weight="700">bank.dat</text><text x="16" y="89" font-family="Inter, sans-serif" font-size="9.5" fill="var(--c-muted)">binary: DataOutputStream</text><rect x="176" y="62" width="70.2" height="20" rx="4" fill="var(--c-raised)" stroke="var(--c-accent)" stroke-width="1.5"/><text x="254.2" y="76" font-family="JetBrains Mono, monospace" font-size="10.5" fill="var(--c-accent)" font-weight="700">234 bytes</text><text x="16" y="120" font-family="JetBrains Mono, monospace" font-size="11.5" fill="var(--c-ink)" font-weight="700">bank.ser</text><text x="16" y="135" font-family="Inter, sans-serif" font-size="9.5" fill="var(--c-muted)">snapshot: ObjectOutputStream</text><rect x="176" y="108" width="237.0" height="20" rx="4" fill="var(--c-raised)" stroke="var(--c-accent)" stroke-width="1.5"/><text x="421.0" y="122" font-family="JetBrains Mono, monospace" font-size="10.5" fill="var(--c-accent)" font-weight="700">790 bytes</text><text x="16" y="166" font-family="Inter, sans-serif" font-size="12" fill="var(--c-muted)">The same bank, three ways. The snapshot also stores the names of the classes.</text></svg>

| | Text (CSV) | Binary | Snapshot |
|---|---|---|---|
| A person can read it | yes | no | no |
| Another program can read it | yes | only if it knows the order | only a Java program with the same classes |
| Code to write | the most | some | the least |
| Breaks when a class changes | no | no | yes |

### Loading at start

`ConsoleApp` loads the text file when the program starts:

```java
    private static Bank loadOrStart(BankStorage storage) {
        try {
            Bank bank = storage.loadText();
            System.out.println("Loaded " + bank + " from "
                    + storage.getTextFile() + ".");
            System.out.println();
            return bank;
        } catch (NoSuchFileException e) {
            System.out.println("No saved bank yet. Starting with three "
                    + "sample customers.");
        } catch (IOException e) {
            System.out.println("Could not read the saved bank: "
                    + e.getMessage());
            System.out.println("Starting with three sample customers.");
        }
        Bank bank = new Bank("Bank of Tirana");
        seed(bank);
        return bank;
    }
```

The first time, there is no file yet, and Java throws `NoSuchFileException`, which is one kind of `IOException`. That is not an error on the first run, so it gets its own, calm message. Any other `IOException` means the file is there but cannot be read. Both cases end the same way, with the sample customers. The specific `catch` comes first, for the reason you met last lecture.

### Real data: a file of transactions

The lecture code includes `data/transactions.csv`: 299 transactions from December, in the format a bank's other systems might send:

```text
date,type,from,to,amount
2026-12-01,DEPOSIT,,AC-1004,282.00
2026-12-01,WITHDRAWAL,AC-1005,,1150.00
2026-12-01,TRANSFER,AC-1001,AC-1002,327.50
```

Some of its lines are broken on purpose. This is the warehouse file from the story, and it is read the careful way, one line at a time, each with its own `try`:

```java
    public ImportReport importTransactions(Bank bank, Path file)
            throws IOException {
        ImportReport report = new ImportReport();
        try (BufferedReader in = Files.newBufferedReader(file)) {
            String line = in.readLine();       // the header
            int lineNumber = 1;
            while ((line = in.readLine()) != null) {
                lineNumber++;
                if (line.isBlank()) {
                    continue;
                }
                try {
                    apply(bank, line);
                    report.recordApplied();
                } catch (BankException e) {
                    report.recordRefused(lineNumber, e.getMessage());
                } catch (IllegalArgumentException e) {
                    report.recordBroken(lineNumber, e.getMessage());
                }
            }
        }
        return report;
    }
```

Three outcomes, three places in the code:

- `apply` works, and the line counts as applied.
- The bank refuses, with one of the `BankException`s from the last lecture. That is a real transaction the bank said no to.
- The line itself is broken, and parsing it throws an `IllegalArgumentException`. That is bad data, and someone has to fix the file.

A missing file is an `IOException`. It is not caught here, because nothing in this method can fix it. It goes to the caller, the console, which tells the person.

<svg viewBox="0 0 520 238" role="img" xmlns="http://www.w3.org/2000/svg"><title>Importing a file of transactions line by line</title><desc>The file transactions.csv has 299 lines, and each line gets its own try. 280 are applied. 14 are refused, because the bank threw a BankException. 5 are broken lines, which threw an IllegalArgumentException.</desc><rect x="16" y="70" width="120" height="62" rx="8" fill="var(--c-raised)" stroke="var(--c-accent)" stroke-width="2"/><text x="76" y="94" font-family="JetBrains Mono, monospace" font-size="9.5" fill="var(--c-ink)" font-weight="700" text-anchor="middle">transactions.csv</text><text x="76" y="112" font-family="Inter, sans-serif" font-size="11" fill="var(--c-muted)" text-anchor="middle">299 lines</text><text x="76" y="124" font-family="Inter, sans-serif" font-size="9.5" fill="var(--c-accent)" font-weight="600" text-anchor="middle">one try each</text><line x1="136" y1="101" x2="210" y2="42" stroke="var(--c-muted)" stroke-width="1.5"/><polyline points="206.9,49.4 210,42 202.1,43.4" fill="none" stroke="var(--c-muted)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/><rect x="214" y="14" width="290" height="56" rx="8" fill="var(--c-raised)" stroke="var(--c-accent)" stroke-width="1.8"/><text x="230" y="38" font-family="Source Serif 4, Georgia, serif" font-size="13" fill="var(--c-ink)" font-weight="700">Applied</text><text x="490" y="40" font-family="JetBrains Mono, monospace" font-size="18" fill="var(--c-accent)" font-weight="700" text-anchor="end">280</text><text x="230" y="57" font-family="Inter, sans-serif" font-size="10" fill="var(--c-muted)">the bank did it</text><line x1="136" y1="101" x2="210" y2="108" stroke="var(--c-muted)" stroke-width="1.5"/><polyline points="202.6,111.2 210,108 203.4,103.5" fill="none" stroke="var(--c-muted)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/><rect x="214" y="80" width="290" height="56" rx="8" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1.8"/><text x="230" y="104" font-family="Source Serif 4, Georgia, serif" font-size="13" fill="var(--c-ink)" font-weight="700">Refused</text><text x="490" y="106" font-family="JetBrains Mono, monospace" font-size="18" fill="var(--c-ink)" font-weight="700" text-anchor="end">14</text><text x="230" y="123" font-family="Inter, sans-serif" font-size="10" fill="var(--c-muted)">BankException: the bank said no</text><line x1="136" y1="101" x2="210" y2="174" stroke="var(--c-muted)" stroke-width="1.5"/><polyline points="202.3,171.8 210,174 207.7,166.3" fill="none" stroke="var(--c-muted)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/><rect x="214" y="146" width="290" height="56" rx="8" fill="var(--c-surface)" stroke="var(--c-muted)" stroke-width="1.8"/><text x="230" y="170" font-family="Source Serif 4, Georgia, serif" font-size="13" fill="var(--c-ink)" font-weight="700">Broken</text><text x="490" y="172" font-family="JetBrains Mono, monospace" font-size="18" fill="var(--c-muted)" font-weight="700" text-anchor="end">5</text><text x="230" y="189" font-family="Inter, sans-serif" font-size="10" fill="var(--c-muted)">IllegalArgumentException: bad data</text><text x="16" y="228" font-family="Inter, sans-serif" font-size="12" fill="var(--c-muted)">A missing file stops the whole import: that IOException goes to the caller.</text></svg>

Option 9 in the console, starting from the three sample customers:

```text
280 applied, 14 refused, 5 broken
Refused:
  line 3: Savings account AC-1005 refused: a savings account must keep 100.00 EUR.
  line 28: Term deposit AC-1004 refused: a term deposit is locked until the end of its term.
  line 34: Current account AC-1001 holds 47.00 EUR, and this needs 373.00 EUR.
  ...
Broken:
  line 100: not a number: 12O.00
  line 157: unknown transaction type: REFUND
  line 209: expected 5 fields, found 4
  line 266: not a positive amount: -20.00
  line 292: the amount is missing
```

The exceptions from the last lecture are what make this possible. Each refusal arrives with its reason, so the report can say exactly what happened on each line.

## Common mistakes

!!! mistake "Reading binary data in a different order"

    Swap two lines in `loadBinary`, so that it reads the type before the number:

    ```java
                        AccountType type = AccountType.valueOf(in.readUTF());
                        String number = in.readUTF();
    ```

    ```text
    Could not save: java.io.IOException: data/bank.dat is damaged: No enum constant AccountType.AC-1001
    ```

    The bytes of `AC-1001` were read as the name of a type. Here the mistake happened to be caught, because `AC-1001` is not a type. If both values had been numbers, the bank would have loaded with the wrong values and no error at all. Write and read in the same order, and keep the two methods next to each other.

!!! mistake "Writing numbers with the computer's language settings"

    On a computer set to Albanian, `String.format("%.2f", 500.0)` gives `500,00`, with a decimal comma. In a CSV file that comma splits the amount in two:

    ```text
    ACCOUNT,C-1001,AC-1001,CHECKING,500,00
    ```

    ```text
    Could not read the saved bank: data/bank.csv, line 3: expected 5 fields, found 6
    ```

    A file is read by other programs and other computers, so it must not depend on the settings of the one that wrote it. `BankStorage` formats every amount with `Locale.ROOT`, which always writes a decimal point.

## The bigger picture

Real CSV is a little harder than the bank's. A customer called *Lovelace, Ada* would add a comma to her line. Real CSV puts such a field in quotes, and libraries such as Apache Commons CSV read and write it properly.

Most applications today use **JSON** for data they exchange: text, like CSV, but able to hold objects inside objects, such as a customer with a list of accounts. When the data grows, or many users change it at the same time, it goes into a **database**, which a program reads and writes with SQL. The ideas from this lecture stay the same: the data lives outside the program, something can always go wrong on the way, and every failure must be reported clearly.

??? note "Why snapshots are rarely used for real data"

    A snapshot is tied to the exact classes that wrote it. Add a field to `Account`, change `serialVersionUID`, and every saved file becomes unreadable. Reading a snapshot from an untrusted source is also a security risk, because it can create objects of any class on your computer, and Oracle's own security guidelines warn against it. It is still worth knowing: it shows what it takes to turn objects into bytes, and older programs use it.

## Summary

- Objects live only while the program runs. To keep them, a program writes their data to a file and builds the objects again from it.
- A text file can be read and fixed by people, and its values must be converted on every read. A binary file is read straight into values, and only in the order it was written. A snapshot writes whole objects, and only works with the same classes.
- Every file operation can throw `IOException`, a checked exception. Open files with try-with-resources, so they are closed on every path.
- Read data from outside one line at a time, give each line its own `try`, and keep refusals and broken lines apart.

**Key terms:** file, path, text file, CSV, binary file, `DataOutputStream`, serialization, `Serializable`, `IOException`, try-with-resources.

## Practice

**Quick checks.**

1.  What does `in.readLine()` return when there are no lines left?
2.  `saveBinary` writes a name with `writeUTF` and then a balance with `writeDouble`. In which order must `loadBinary` read them?
3.  Why does `importTransactions` declare `throws IOException` instead of catching it?
4.  Remove `Serializable` from `Customer` and save. Which of the three files can still be written?

??? success "Answers"

    1.  `null`. That is what ends the `while` loop.
    2.  The same order: `readUTF`, then `readDouble`.
    3.  A missing or unreadable file stops the whole import, and nothing in that method can fix it. The caller, the console, can tell the person.
    4.  `bank.csv` and `bank.dat`, which only write values. The snapshot fails: `Could not save: java.io.NotSerializableException: Customer`.

!!! verify "Coding exercise"

    The import report is printed and then lost. Keep it.

    1.  Add a method `saveReport(ImportReport report, Path file)` to `BankStorage`. It writes the summary line, then every refused line, then every broken line, to a text file.
    2.  Use try-with-resources, and let `IOException` go to the caller.
    3.  In `BankConsole.importTransactions`, save the report to `data/import-report.txt` after printing it.
    4.  Open the file in an editor. Then rename `transactions.csv` and run the import again. Which exception do you get, and which line of your code throws it?

**Think about it.**

1.  `CheckingAccount` counts the withdrawals of the month, and none of the three files saves that count. After a restart, every current account has three free withdrawals again. Is that a bug? How would you save it in each format?

    ??? success "Hint"

        Decide first whether the count is part of the account, or only part of the current month. Then look at what the CSV line, the binary record and the snapshot would each need.

2.  In the seminar you will save the university. Which classes need to be in the file, and in what order must the lines come, so that loading can rebuild every connection between them?

    ??? success "Hint"

        An `ACCOUNT` line names its customer, so the customer must already exist when the account is read. Look for the same kind of dependency between your courses, students and professors.

## Next

The bank now explains its refusals and survives a restart. In the seminar you do the same for the university.

<div class="page-nav" markdown>
[Back to the module](index.md){ .page-nav__next }
</div>
