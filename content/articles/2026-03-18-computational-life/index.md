+++
title = "Computational Life: Self-Replicating Programs Emerge from Random Noise"
slug = "computational-life"
date = "2026-03-18"
draft = true
description = "A paper by Agüera y Arcas et al. shows that self-replicating programs spontaneously emerge from random soups of code. I reproduced the core result in about 300 lines."
[taxonomies]
keywords=["artificial life", "self-replication", "emergence", "brainfuck", "computational biology"]
[extra]
author = "Federico Carrone"
pinned = false
header_image = "/images/paintings/garden-of-earthly-delights.webp"
header_image_caption = "<em>The Garden of Earthly Delights</em> (detail), Hieronymus Bosch, c. 1490–1510"
header_image_alt = "A fantastical landscape teeming with surreal creatures, plants, and figures in an elaborate paradise scene"
+++

One of the most striking papers I have read recently is ["Computational Life: How Well-formed, Self-replicating Programs Emerge from Simple Interaction"](https://arxiv.org/abs/2406.19108) by Blaise Agüera y Arcas, Jyrki Alakuijala, James Evans, Ben Laurie, Alexander Mordvintsev, Eyvind Niklasson, Ettore Randazzo, and Luca Versari.

The core claim: take a soup of random programs, let them interact, and self-replicating programs will spontaneously emerge. No one designs them. No fitness function selects for them. They just appear, take over the soup, and keep evolving.

I reproduced the main experiment in about 300 lines of code. This post explains the paper and what I saw.

<!-- more -->

## The Setup

The paper uses a language called BFF, an extension of Brainfuck. BFF has 10 instructions and operates on a tape with two heads: one for reading, one for writing. The key addition over standard Brainfuck is that the program itself lives on the tape. Programs are self-modifying. There is no separation between code and data.

The "primordial soup" works like this:

1. Create a pool of programs (the paper uses 2^17 programs, each 64 bytes long), initialized with random bytes
2. Each epoch, randomly pair programs up
3. For each pair, concatenate them into a single tape and execute for a limited number of steps (2^13)
4. After execution, split the tape back into two halves
5. The modified halves replace the original programs
6. Apply a small background mutation rate (random bit flips)
7. Repeat

That is the entire algorithm. There is no selection pressure. There is no reward signal. Programs just run, modify each other's tapes, and get put back.

## What Happens

For the first few thousand epochs, the soup looks like noise. Complexity (measured by high-order entropy, approximated via brotli compression) stays low. Programs modify each other randomly and the distribution of bytes drifts toward a stationary state biased by the instruction set.

Then, suddenly, something changes. The paper calls it a "state transition." Complexity spikes. The number of unique programs in the soup drops sharply. A self-replicator has emerged.

The self-replicator is a program that, when concatenated with any other program, copies itself over the other program's half of the tape. Once one appears, it spreads exponentially. Within a few hundred epochs after the transition, most of the soup is copies of the replicator (or close variants).

The paper traces the exact moment of emergence. In one case study, the first replicator appears at epoch 2355. Before that, there is a "pre-replicator" loop that copies bytes but is not yet complete. Through a specific sequence of interactions with neighboring programs, the loop acquires the right structure to become a full self-replicator.

## It Is Not Just Random Initialization

A natural objection: maybe the self-replicators were already present in the random initial soup and just needed time to take over.

The paper rules this out carefully. They compare four experimental conditions across 1,000 runs each:

- **Short runs** (128 epochs, random init): self-replicators appear only 3 times out of 1,000
- **Long runs** (16k epochs, random init): self-replicators appear about 40% of the time
- **No-noise runs** (16k epochs, zero mutation, fixed shuffle): self-replicators appear about 50% of the time
- **Seeded runs** (128 epochs, one hand-crafted replicator injected): self-replicators take over about 22% of the time

The short vs. long comparison shows that self-replicators are being *created* by the dynamics, not just discovered in the initial noise. The no-noise variant is particularly striking: even with zero background mutation and deterministic pairing, self-replicators still emerge at a similar rate. The main driver is self-modification through program interaction, not random noise.

## The 2D Grid

The paper also runs simulations on a 2D grid (240 x 135 programs) where each program can only interact with neighbors within distance 2. Self-replicators still emerge, but now you can watch them spread spatially. A replicator appears somewhere on the grid and expands outward like a wave, overwriting the random pre-life soup. The visual is remarkable: a sea of random colored pixels gradually overtaken by an organized pattern.

The difference from the 0D soup is propagation speed. In the well-mixed soup, a replicator takes over in O(log n) epochs. On a 2D grid, it takes O(sqrt(n)) epochs because it spreads by contact with neighbors.

## Beyond BFF

The paper does not stop at one language. They test the same primordial soup setup with:

- **Forth variants**: a stack-based language with a restricted instruction set. Self-replicators emerge even faster and more consistently than in BFF. Almost all 1,000 runs show a state transition within 1,000 epochs.
- **Z80 CPU emulation**: a 2D grid of 16-byte programs executed on an emulated Z80. Self-replicators emerge here too, forming ecosystems where different replicator families compete. Early generations use stack-based copy mechanisms; later generations discover the Z80's LDIR/LDDR block-copy instructions and overtake the stack-based variants.
- **Intel 8080**: produces non-looping two-byte replicators in long-tape settings.
- **SUBLEQ** (a single-instruction language): the one counterexample. Despite being Turing-complete, self-replicators never spontaneously emerged in SUBLEQ soups, even after billions of iterations. The authors hypothesize this is because the minimum self-replicator in SUBLEQ is too long (at least 25 bytes in their RSUBLEQ4 variant) to arise by chance interactions.

This last point is important. Not every computational substrate produces life. The paper suggests that the length of the shortest possible self-replicator in a given language is a key factor. Languages where short programs can copy themselves are fertile ground. Languages where self-replication requires long, precise sequences are barren.

## My Reproduction

I reproduced the 2D BFF soup. The setup is a 240 x 135 grid of 64-instruction BFF programs with a maximum of 2^13 execution steps per interaction. Each program is visualized as an 8x8 pixel square, colored by its content.

The reproduction is about 300 lines of code. The BFF interpreter is the bulk of it. The rest is the soup logic (random pairing, execution, splitting, mutation) and visualization.

What you see when you run it: a grid of colored static. For a while, nothing seems to happen. The colors shift slowly as programs modify each other. Then, somewhere on the grid, a patch of uniform color appears. It grows. Within a few hundred more epochs, the entire grid is dominated by one or two colors, with small patches of variation at the boundaries.

That is a self-replicator taking over. No one wrote it. No one selected for it. It assembled itself from random interactions and then outcompeted everything else by the simple fact that it copies itself.

## Why This Matters

The paper is about the origin of life, but in a computational setting rather than a chemical one. The big question in origin-of-life research is how self-replication got started. In chemistry, the answer is unknown. The simplest known self-replicating molecules are already extremely complex.

This paper shows that in computational substrates, self-replication can emerge from nothing. No designer, no selection, no careful initialization. Just random programs interacting by a simple rule.

The analogy to chemistry is not perfect. BFF programs are simpler than molecules, and tape concatenation is simpler than chemical reactions. But the paper demonstrates a principle: in systems where entities can modify each other and the substrate supports short self-replicators, replication will spontaneously arise.

The SUBLEQ counterexample makes the principle sharper. It is not that self-replication emerges in any sufficiently complex system. It emerges in systems where the "distance" from random noise to a functioning replicator is short enough to be crossed by undirected interactions.

## Further Reading

- [The paper](https://arxiv.org/abs/2406.19108) (Agüera y Arcas et al., 2024)
- [Official code repository (cubff)](https://github.com/paradigms-of-intelligence/cubff) with CUDA and CPU implementations
- [Z80 self-replicator explorer](https://github.com/znah/zff) by Alexander Mordvintsev
- [Tom Ray's Tierra](https://en.wikipedia.org/wiki/Tierra_(computer_simulation)) (1991), the classic predecessor: hand-crafted self-replicators evolving in a virtual machine
- [Avida](https://en.wikipedia.org/wiki/Avida) (Ofria and Wilke, 2004), another artificial life platform, also starting from hand-crafted replicators
- The key difference from Tierra and Avida: those systems start with hand-crafted replicators. This paper starts from random noise.
