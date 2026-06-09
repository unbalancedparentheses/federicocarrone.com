+++
title = "Life as a Double Fixed Point"
slug = "life-as-a-double-fixed-point"
date = "2026-06-12"
description = "Living systems are not fixed points in the naive sense. They are robust attractors, critical adaptive systems, and self-reproducing machines whose encoded description participates in their own continuation."
draft = true
insert_anchor_links = "left"
[taxonomies]
keywords = ["biology", "criticality", "homeostasis", "Waddington", "Kauffman", "DNA", "self-reproduction", "attractors"]
[extra]
author = "Federico Carrone"
pinned = false
math = true
header_image = "/images/paintings/vitruvian-man.webp"
header_image_caption = "<em>Vitruvian Man</em>, Leonardo da Vinci, c. 1490. Gallerie dell'Accademia, Venice."
header_image_alt = "A human figure inscribed in a circle and square, showing proportion and structure"
+++

The ladder so far was built from abstract objects: maps, distributions, operators, proofs, programs, and types. Biology is where the abstraction becomes physical. A living organism is not merely a thing that occupies a state. It is a dynamical system that keeps itself inside a viable region of state space while carrying a description that helps reproduce the system itself.

That is why the tempting sentence is:

> biology sits at a fixed point.

That is almost right, but the correction matters. Biology does not sit at fixed points. Biology sits on **attractors**, and in some places it sits near **critical points**.

## The Minimum Vocabulary

**Homeostasis** means keeping a variable inside a viable range. Body temperature is the standard example. The mathematical picture is a stable attractor: perturb the variable and feedback pulls it back.

**Feedback** means the output of a system affects its future input. Negative feedback damps deviations. Positive feedback amplifies them.

**Dissipation** means the system continuously loses usable energy to its environment. In dynamical-systems language, dissipation often contracts phase-space volume, pushing trajectories onto lower-dimensional attractors.

An **absorbing state** is a state that, once reached, cannot be left. For a biological lineage, death and extinction play this role.

**Criticality** is the boundary where perturbations neither die immediately nor explode without coherence. At criticality, correlations can extend across many scales.

**Self-reproduction** is not just copying matter. It is copying a system that contains a description and machinery for interpreting that description.

## Attractors, Not Fixed Points

Homeostasis is point-like: temperature, blood pH, osmolarity, glucose regulation. These are variables where variation is dangerous, so feedback loops make the local dynamics contractive.

There is a sharper way to say this using the power-laws essay. A living body is noisy, so the right invariant is rarely a single state. It is a distribution over states that the dynamics leaves unchanged. That is the same object as a Markov stationary distribution $\pi=\pi P$, or the invariant density of a chaotic map: a fixed point of the operator that pushes whole distributions forward one step. Homeostasis is the biological name for an attracting invariant measure, kept narrow by feedback.

But much of life is not point-like. The heartbeat, circadian rhythm, neural oscillations, menstrual cycle, and cell cycle are closer to limit cycles. A limit cycle is not a fixed point of the continuous flow, but it is a fixed point of the return map.

The honest claim is:

> living systems sit on robust attractors: point-shaped where nothing should vary, cycle-shaped where something must.

The return-map language is important. Suppose a heartbeat follows a closed orbit in continuous time. Pick a cross-section through that orbit and record where the trajectory returns after one cycle. That gives a discrete map:

$$x_{n+1}=P(x_n).$$

The cycle is stable when the return map has an attracting fixed point:

$$P(x^\star)=x^\star,\qquad |P'(x^\star)|<1.$$

So the first essay's fixed-point theorem has not disappeared. It has changed level. A rhythm is not a fixed point of the flow, but it is a fixed point of the map that samples the flow once per cycle.

## Three Forces Push Biology Toward Attractors

First, dissipation. Living systems are open and dissipative. They burn free energy and shed entropy. Dissipation contracts phase-space volume, so trajectories collapse onto lower-dimensional sets.

Second, negative feedback. Insulin and glucagon, thermoregulation, baroreflexes, and many gene-regulatory loops are engineered contractions. Around a viable setpoint, the biology wants something like:

$$|f'(x^\star)|<1.$$

A one-variable caricature makes the point. Let $x_t$ be deviation from a setpoint, such as temperature error. A negative-feedback controller has local form:

$$x_{t+1}=a x_t+\eta_t,$$

where $\eta_t$ is noise. If $|a|<1$, shocks decay geometrically. If $a>1$, shocks amplify. If $a<-1$, correction overshoots so hard that it creates an unstable oscillation. Real physiology is high-dimensional, but the local linear-algebra picture is the same: the eigenvalues of the Jacobian near the viable state must stay inside the unit circle for discrete-time regulation, or have negative real parts for continuous-time regulation.

Third, selection plus death. Death is an absorbing state. A lineage whose vital variables amplify perturbations is removed. We do not observe all possible dynamics. We observe the survivorship-filtered subset that remained inside viable basins of attraction.

This is non-ergodicity in evolutionary form.

The ensemble of possible organisms is enormous. Most architectures do not survive long enough to be sampled through time. The time average over surviving lineages is not the ensemble average over all conceivable biological machines. Selection is not merely optimizing an objective function; it is deleting trajectories that hit the absorbing barrier.

That is why biological stability should not be read as proof of design in the narrow engineering sense. It is often survivorship made visible.

## Development As A Bifurcation Diagram

Cell fates can be understood as attractors of a gene-regulatory dynamical system. Waddington's landscape is a basin diagram. Kauffman's random Boolean networks made this precise enough to simulate.

A morphogen gradient is a slowly moving parameter. As the parameter changes, the landscape changes. One progenitor basin can split into two committed-fate basins.

Development is bifurcation theory with chemistry.

In symbols, write gene-expression state as a vector:

$$x_t=(x_t^{(1)},\ldots,x_t^{(n)}),$$

and the regulatory update as:

$$x_{t+1}=F(x_t;r),$$

where $r$ is a developmental parameter: morphogen concentration, position in tissue, time since fertilization, or signaling context. A cell fate is an attractor of $F$. Differentiation is not the cell discovering a label. It is the trajectory falling into a basin as $r$ changes the shape of the state space.

Canalization means the basin is wide. Noise, mutation, and small environmental differences do not immediately kick the cell into the wrong fate. In dynamical language, selection favors attractors with large basins and strong restoring directions for functions that must be reliable.

## Criticality

Survival wants deep basins. Computation wants sensitivity.

The variables that must not vary are pinned deep inside attractors. The variables that must process information are often held near criticality, where perturbations propagate without immediately dying and without destroying coherence.

This is the edge-of-chaos idea in biological language:

> stable enough to persist, sensitive enough to compute.

Neural avalanches, gene-regulatory networks, immune repertoires, and collective behavior all belong here. Beggs and Plenz, Kauffman, Bialek, Langton, and Bak are all circling the same shape from different sides.

At criticality, a system has no single characteristic scale. Perturbations can remain local, or they can travel across the whole system. Below criticality, signals die too quickly. Above criticality, coherence is destroyed. Near criticality, the system can store information, transmit information, and transform information.

This is the useful meaning of the edge of chaos. Not maximum disorder. Not permanent explosion. The useful region is the boundary where structure persists while remaining responsive.

There are several versions of the claim, and they should not be mixed carelessly.

The strongest empirical claim is that many biological systems show signatures consistent with criticality.

Neural systems are the most famous example. Beggs and Plenz reported neural avalanches whose size distribution is close to the $-3/2$ exponent of a critical branching process. In that model, the key number is the branching ratio. If it is below one, activity dies. If it is above one, activity explodes. Near one, activity propagates without immediately vanishing or saturating. That is exactly the critical boundary.

The branching-process toy model is:

$$Z_{t+1}=\sum_{i=1}^{Z_t} X_i,$$

where $Z_t$ is the number of active units and $X_i$ is the number of descendants triggered by active unit $i$. The branching ratio is:

$$\sigma=\mathbb{E}[X_i].$$

If $\sigma<1$, activity dies out. If $\sigma>1$, activity can blow up. At $\sigma=1$, avalanche sizes follow a power law in the ideal model. This is the simplest mathematical reason critical neural dynamics are interesting: criticality maximizes propagation without immediate runaway.

### Simulation: Branching Criticality

{{ fixed_point_sim(name="branching-criticality", caption="Move the branching ratio. Below one, activity dies; above one, it runs away; near one, avalanches span many scales.") }}

Gene-regulatory systems give a second example. Kauffman's Boolean-network models have a simple control knob: how many other genes each gene depends on. Too few dependencies and the system freezes. Too many and perturbations spread chaotically. Around the critical regime, often summarized in the toy model as connectivity near $K\approx 2$, the network can remain structured while still adapting.

Collective behavior gives a third example. Bialek and collaborators argued that starling flocks sit near a ferromagnetic-style critical point: directional correlations can extend across the whole flock instead of dying at a fixed distance. The flock is not merely a crowd of independent birds. It behaves like a correlated system whose correlation length scales with system size.

The immune system gives a fourth example. Antibody affinity, T-cell receptor diversity, and immune repertoire statistics often show broad, heavy-tailed structure. The cautious claim is not that every such distribution proves a critical point. The useful claim is that immune adaptation lives in the same tradeoff: enough stability to remember, enough sensitivity to respond to unknown perturbations.

Langton made the computational version precise for cellular automata. His $\lambda$ parameter moves systems from frozen order to chaotic disorder. The interesting computational region lies near the edge, where information can be stored, transmitted, and transformed. This is the cleanest theoretical version of the biological intuition: the edge of chaos is not aesthetic language; it is where computation becomes possible.

The more speculative claim is that biological evolution itself behaves like self-organized criticality. In Bak's sandpile, the pile is not waiting for one final avalanche. It maintains a slope where avalanches of many sizes are always possible. Evolutionary transitions can be read in that language: origin of autocatalytic chemistry, prokaryote to eukaryote, unicellular to multicellular, asexual to sexual reproduction, organism to superorganism.

Kauffman's autocatalytic-set picture belongs here. Below the catalytic-density threshold, there is chemistry but no self-sustaining closure. Above it, a reflexively autocatalytic food-generated network can maintain itself. That is a phase transition in reaction-network space: a new attractor of organization becomes available.

This also gives a mathematical reading of punctuated equilibrium. Long periods of stasis are not evidence that nothing is happening. They can be the system sitting in a basin. The punctuations are transitions between basins, avalanches in the evolutionary landscape.

That does not mean every biological power law proves criticality. It means the fixed-point ladder gives a disciplined way to ask what kind of invariant structure could produce the observed scaling.

## Life As A Double Fixed Point

Life is where the two engines meet.

Engine A drags the organism onto dynamical attractors: homeostasis, rhythms, development, tissue identity.

Engine B appears because DNA is self-description embedded inside the system that reads and copies it. A cell contains both a description and the machinery that interprets the description.

In rough form:

$$\operatorname{eval}(\text{genome}) \approx \text{organism containing genome}.$$

That is not a casual metaphor. It is the biological version of the self-reproduction problem studied by von Neumann: tape plus universal constructor. The genome is not the organism, just as a program is not the machine executing it. But the organism contains machinery that reads the genome, constructs the proteins that maintain the machinery, and reproduces the genome into the next system.

A more careful schematic is:

$$C(G,E)\longrightarrow (C',G'),$$

where $G$ is the genome, $C$ is the cellular machinery, and $E$ is the environment. Reproduction succeeds when:

$$G'\approx G$$

and the new machinery $C'$ can read $G'$ again. The fixed point is therefore not a static object. It is a closed reproductive loop: description produces interpreter, interpreter copies description, and the resulting system can repeat the loop.

Life is a self-describing system that is also a stable attractor of its own dynamics.

That is the double fixed point:

1. Dynamically, the organism survives by remaining inside viable attractors.
2. Recursively, the organism reproduces by carrying an encoded description that participates in constructing another system carrying the description.

The deep fact about life is not merely that it is stable. Many dead systems are stable. The deep fact is that stability and self-description coincide.

## Further Reading

1. Stuart Kauffman, [*The Origins of Order*](https://en.wikipedia.org/wiki/Stuart_Kauffman). Attractors, Boolean networks, autocatalysis, and self-organization in biology.
2. C. H. Waddington, [*The Strategy of the Genes*](https://en.wikipedia.org/wiki/Conrad_Hal_Waddington). The source of the developmental landscape metaphor.
3. John Beggs and Dietmar Plenz, [*Neuronal avalanches in neocortical circuits*](https://doi.org/10.1523/JNEUROSCI.23-35-11167.2003) (2003). The neural criticality reference.
4. William Bialek et al., [*Statistical mechanics for natural flocks of birds*](https://doi.org/10.1073/pnas.1118633109) (2012). Scale-free correlations in collective behavior.
5. John von Neumann, [*Theory of Self-Reproducing Automata*](https://en.wikipedia.org/wiki/Theory_of_Self-Reproducing_Automata). The computational ancestor of the genome-as-description story.
6. Per Bak, [*How Nature Works*](https://en.wikipedia.org/wiki/Per_Bak). The popular route into self-organized criticality.
