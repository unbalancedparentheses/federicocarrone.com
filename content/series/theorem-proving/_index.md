+++
title = "Theorem Proving"
sort_by = "date"
template = "series-overview.html"
page_template = "series-episode.html"
generate_feeds = true
weight = 1
insert_anchor_links = "left"
description = "A proof is a program and a theorem is a type. This series builds that idea from Curry-Howard to a tiny Python prover, a mini-Lean in Julia, and real proofs in Lean 4."
[extra]
meta_description = "A proof is a program and a theorem is a type. From Curry-Howard to a tiny Python prover, a mini-Lean in Julia, and real proofs in Lean 4."
subtitle = "From types and programs to machine-checked proofs"
complete = true
header_image = "/images/photos/bombe-rebuild-bletchley.webp"
header_image_caption = "The rebuilt Turing–Welchman Bombe at Bletchley Park, England. Photo: Mike Peel, CC BY-SA 4.0, via Wikimedia Commons."
header_image_note = "The Bombe ran through Enigma settings and threw out every one that contradicted a guessed piece of plaintext. It is an early case of the idea behind this series: reasoning written down precisely enough for a machine to check it."
header_image_alt = "The open back of a large electromechanical machine: rows of metal rotor drums on the left, and racks of relays laced with red wiring on the right"
+++

A proof is a program. A theorem is a type. Once you see that you cannot unsee it, and a lot of what looks like two separate fields turns out to be one field photographed from two sides.

Most people who hear about the Curry-Howard correspondence file it as a curiosity. It is the reason a modern theorem prover is structurally the same shape as a small functional compiler. A tiny trusted core. A handful of axioms. A type checker doing arithmetic on propositions. Everything else is sugar on top.

The series builds the idea four ways:

1. **Propositions are types.** What Curry-Howard actually says, and why it changes how you read both programs and proofs.
2. **A tiny prover in Python.** A term language, a checker, and a trusted kernel, written explicitly so the architecture is impossible to hide.
3. **A mini-Lean in Julia.** Guillermo Angeris fits a working prover into 61 lines of Julia by leaning on the type system. Six axioms, and the compiler does the rest.
4. **Writing proofs in Lean.** The same three theorems from the Python prover, now in Lean 4. The version you actually use.

Curry and Howard noticed the pattern. Martin-Löf built a logic out of it. Lean is where it lives now. Start at the top if you want the idea first; start at episode two if you would rather watch the construction and let the idea fall out of it.
