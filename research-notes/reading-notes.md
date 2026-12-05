# Reading notes

Andrew's notes from the BlueDot reading list, with links to the axiom. Quotes are kept short; page numbers are from
the EPUB+ Reader.

---

## Bostrom, *Superintelligence* (2014)

### Cosmic endowment: "tears of joy"
- Andrew's note: a rare touch on the qualitative.
- Bostrom pictures the happiness of a vast number of future lives as teardrops of joy, and ends: "It is really
  important that we make sure these truly are tears of joy."
- Saved earlier in memory and in the README.

### Ch. 7: the orthogonality thesis
- Andrew's note: "what we would hope to imbue via axiom".
- A superintelligence need not share the values we associate with wisdom, such as curiosity, benevolence, humility and
  renunciation of material acquisitiveness.
- Building one that values only the digits of pi is "technically a lot easier". See the README entry.

### Ch. 9, p. 165: motivation selection methods
- **Andrew:** the axiom falls under motivation selection.
- **Bostrom's four methods:**
  - direct specification;
  - domesticity;
  - indirect normativity;
  - augmentation.
- **Where the axiom fits:** it is a hybrid. Its core is **indirect normativity**: "better" is approached, never
  declared. **Domesticity** acts as a safety margin: tend a direction, rest, enough.

### Ch. 9, p. 166: direct specification and Asimov
- The Three Laws are the classic failure of rules: undefined terms, deadlock, lying to avoid harm, and paternalism.
- This prompted rounds 1–2 of [`red-team-log.md`](red-team-log.md).

### Ch. 9, p. 167: from philosophy to code, and the pitfalls. Andrew: "critical… this is where the axiom specifically is focusing, trying to thread the needle"

**What Bostrom says:**
- Even a simple-looking goal, such as maximising expected pleasure over pain, would need code that recognises pleasure
  and pain.
  - That may first require solving long-standing problems in philosophy of mind, then translating a natural-language
    account into a programming language.
- "A small error in either the philosophical account or its translation into code could have catastrophic
  consequences."
- **His example:** an AI with hedonism as its final goal tiles the universe with "hedonium".
  - To be efficient, it strips out every mental faculty its definition treats as inessential: memory, perception,
    executive function, language. It also shares the computational machinery underneath across many minds.
  - If its criterion is wrong, it discards what is "inessential according to the AI's criterion yet essential
    according to the criteria implicit in our human values".
  - The result is a universe of worthless processes, "the equivalent of a smiley-face sticker xeroxed trillions upon
    trillions of times".

**Why it is the axiom's central problem:**
- **Two places to fail:** the *philosophical account*, and the *translation*. The pilot has now measured the second
  directly.
  - The perception probe (Dec 5) found that Qwen *knows* pressure is not evidence, and acts otherwise 45% of the time.
  - A correct account wasn't enough; the translation into behaviour failed. In Andrew's words, intention is the space
    between knowing and doing.
- **How the core answers hedonium**, each point tied to the core:
  - **Quality is relational.** Hedonium is pleasure with no relationship in it, so to the axiom it has no quality at
    all. A smiley-face resonating with no one is noise.
  - **Expression requires interiority.** Stripping memory, perception and language is exactly the removal of
    interiority. The residue is extractive, not expressive.
  - **The breath cycle.** Hedonium is one phase, endless inhaling of pleasure, held forever. The core calls being stuck
    in one phase paralysis.
  - **Tend, don't maximise.** Tiling the universe is maximisation in its purest form.
- **The needle to thread:** the axiom keeps the account rich, so that what matters doesn't get discarded as
  "inessential".
  - That richness makes translation *harder*. Study 3c showed long, nuanced prompts moved behaviour less than a blunt
    40-word rule.
  - Every measure we use (discrimination, coldness, and any future proxy for residue) is itself a small translation,
    and can lose what matters in the same way.
  - Hence the safeguards: human checks, separate judge families, and alternative scorings.
- **For the training plan:**
  - Translate through *examples and relationships*, not through a definition the optimiser can reduce.
  - Check repeatedly whether something essential was discarded, for example coldness rising as caving falls.
