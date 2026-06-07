+++
title = "Theorem Proving"
sort_by = "date"
template = "series-overview.html"
page_template = "series-episode.html"
generate_feeds = true
weight = 1
insert_anchor_links = "left"
description = "A four-part series on the connection between types and proofs: Curry-Howard, a tiny prover in Python, a mini-Lean in Julia, and writing proofs in Lean."
[extra]
complete = true
+++

A proof is a program. A theorem is a type. Once you see it you cannot unsee it, and a lot of what looks like two separate fields turns out to be one.

Most people who hear about the Curry-Howard correspondence file it as a curiosity. It is not. It is the reason a modern theorem prover is structurally the same shape as a small functional compiler. The trusted core is small. The axioms are few. The rest is the type checker doing arithmetic on propositions.

The series builds the idea four ways:

1. **Propositions are types.** What Curry-Howard actually says, and why it changes how you read both programs and proofs.
2. **A tiny prover in Python.** A term language, a checker, and a trusted kernel, written explicitly so the architecture is impossible to hide.
3. **A mini-Lean in Julia.** Guillermo Angeris fits a working prover into 61 lines of Julia by leaning on the type system. Six axioms and the compiler does the rest.
4. **Writing proofs in Lean.** The same three theorems from the Python prover, now in Lean 4. The thing you actually use.

This is the only series here marked complete. Start at the top if you want the idea first. Start at episode two if you would rather see the construction and let the idea fall out of it.
