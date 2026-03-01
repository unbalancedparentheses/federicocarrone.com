+++
title = "Zero-knowledge proofs and cheap verification"
slug = "zero-knowledge-proofs-and-cheap-verification"
date = "2023-04-13"
description = "The proving-verification asymmetry in zero-knowledge proofs is what makes them economically meaningful: proving is expensive, verification is cheap, and that gap changes what systems can be built without trust."
[taxonomies]
keywords=["cryptography", "coordination", "trust"]
[extra]
author = "Federico Carrone"
pinned = false
header_image = "/images/paintings/wanderer-above-the-sea-of-fog.webp"
header_image_caption = "<em>Wanderer above the Sea of Fog</em>, Caspar David Friedrich, 1818"
header_image_alt = "A man standing on a rocky precipice gazing into a vast fog-covered landscape"
+++

Scientific and engineering fields usually move in long stretches of incremental work. Then, every so often, a new tool changes the constraints and the whole field jumps. Cryptography moves more quietly than aerospace or AI, even when the consequences are just as large. During the COVID years the field made real progress, especially in zero-knowledge proofs and related primitives that make verification cheaper and privacy easier to preserve.

A zero-knowledge proof lets one party show that a computation was done correctly without revealing the underlying data and without forcing everyone else to rerun it. Proving is expensive, but verification is much cheaper. That asymmetry is what makes the technique economically meaningful rather than just mathematically elegant. Zero-knowledge proofs have existed since the 1980s, but for a long time the proving costs were too high for ordinary systems. Over the last few years, engineers pushed them much closer to real-world use. At the beginning it's difficult to grasp, even for engineers, that this technology is possible. The mathematics behind it seemed magical for so long that people called it moon math.

The financial system still depends on intermediaries: auditors, regulators, banks, payment networks. Bitcoin introduced a different model, a permissionless monetary network where users can move value without asking an intermediary for access. In places where inflation, capital controls, or institutional weakness are part of daily life, that difference is not theoretical. But Bitcoin was designed primarily as a monetary asset and settlement network, so expressive computation on top of it has always been limited by design. Ethereum expanded that design space by allowing more complex programs, which is why lending, exchanges, and other financial applications grew there first. Still, blockchains impose severe constraints. Computation is expensive, throughput is limited, and every node must re-execute all transactions to verify them.

Zero-knowledge proofs change this tradeoff. One node can process all the transactions and prove them, while the rest simply verify the proofs. The savings are orders of magnitude. Ethereum evolves from a slow yet secure distributed mainframe into a system that stores and verifies proofs generated externally. The result is a financial system that does not depend on social trust like traditional finance and does not require the full re-execution overhead of early blockchains.

Blockchains are not the only systems that benefit. As AI-generated content begins to overshadow human output on the internet, ZKPs become useful for verifying that content came from a specific model, system, or approved pipeline. Proof of humanity systems are already using them to verify that a human, not a bot, is accessing specific resources. ZKPs can also balance storage and computation: security cameras generate vast amounts of data, and a compact proof that AI models detected nothing critical in the footage lets the system delete it and save storage. More broadly, as software systems face growing pressure to prove they are operating correctly rather than asking users to trust them, ZKPs offer one of the few tools that can deliver that proof efficiently.

Fully Homomorphic Encryption, a related primitive that enables computation on encrypted data, will eventually combine with ZKPs and distributed systems algorithms to build applications that are both trustless and private.

In the past decade, we have launched applications serving tens of millions of users. We are now focused on helping others build startups around these technologies where the technical advantage is real and the use case is concrete.
