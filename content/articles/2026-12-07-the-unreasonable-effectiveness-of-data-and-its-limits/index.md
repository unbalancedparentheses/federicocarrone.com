+++
title = "The Unreasonable Effectiveness of Data, and Its Limits"
slug = "the-unreasonable-effectiveness-of-data-and-its-limits"
date = 2026-12-07
description = "For forty years data won. But science advances when it finds the rule, and AI is starting to show the same."
[taxonomies]
keywords = ["ai", "llm", "category theory", "symmetry", "physics", "philosophy"]
[extra]
meta_description = "Data is enough to predict. Understanding needs the rule. Forty years of data in AI, and why Wigner's question is still open."
author = "Federico Carrone"
pinned = false
header_image = "/images/photos/santucci-armillary-sphere.webp"
header_image_caption = "Antonio Santucci's armillary sphere, Florence, 1588 to 1593, Museo Galileo. Photo: Sailko, CC BY-SA 3.0, via Wikimedia Commons."
header_image_note = "Rings within rings showing the heavens as Ptolemy described them, with the Earth at the center. The model behind it predicted the sky well for centuries and was wrong about how the sky works."
header_image_alt = "A large gilded armillary sphere of nested rings on a carved golden stand, in a dark museum room with smaller globes in lit display cases behind it"
header_image_position = "center 40%"
+++

In 1960 the physicist Eugene Wigner published an essay called [*The Unreasonable Effectiveness of Mathematics in the Natural Sciences*](https://doi.org/10.1002/cpa.3160130102). Mathematicians invent structures for their own reasons, and decades later those same structures turn out to describe electrons, planets and light with absurd precision. Nobody knows why the world can be compressed into a few equations. Wigner called it "a wonderful gift which we neither understand nor deserve."

In 2009 three researchers at Google, Alon Halevy, Peter Norvig and Fernando Pereira, answered him with a paper whose title was a deliberate echo, [*The Unreasonable Effectiveness of Data*](https://doi.org/10.1109/MIS.2009.36). They argued that for problems like language we should stop trying to write elegant theories. In their words, "simple models and a lot of data trump more elaborate models based on less data."

<!-- more -->

In engineering, the years since have been one long proof that Google was right. I use language models every day, I build companies on top of them, and in late 2025 one of them changed the way I work. I'm not writing this as a skeptic.

Data is enough to predict. Understanding requires finding the rule.

Wigner was asking the deeper question. Data was always necessary, but science advanced when someone found the rule under the observations. Ptolemy could predict where a planet would be. Newton could say why. The mathematics of finding rules like his, symmetries and conservation and pieces that combine, is now showing up inside machine learning, and the evidence is uneven.

## Epicycles

For about fourteen centuries, astronomers predicted the motion of the planets with Ptolemy's model. Each planet moved on a small circle, the epicycle, whose center moved on a larger circle around the Earth. Ptolemy added an offset center and a point called the equant to make the speeds come out right. The tables built from this model predicted planetary positions and eclipses well enough for calendars, astrology and navigation.

Copernicus didn't fix this. Thomas Kuhn argued in *The Copernican Revolution* that putting the Sun at the center didn't make the predictions better, and Copernicus still needed circles riding on circles to match the sky. The people who switched did it because the new system hung together better, not because the data forced them to.

Circles riding on circles are a flexible way to approximate a repeating path. Stack enough of them and you can match almost any periodic motion. Ptolemy didn't use more than a few per planet, but the family of models he was working in could fit nearly anything. It could not tell you why the planets moved the way they did.

Kepler spent years trying to fit Tycho Brahe's observations of Mars with circles and failed by eight minutes of arc. He tried an ellipse and it worked. Newton then showed why the orbits had to be ellipses, with a law small enough to write on a napkin. That law explained Mars, the Moon, the tides, falling apples and the orbits of comets. In the nineteenth century, irregularities in the orbit of Uranus let astronomers calculate where an unseen planet had to be, and Neptune was found almost exactly there.

![Neptune seen by Voyager 2 in 1989, a deep blue disc with a dark oval storm and bright white clouds.](/images/photos/neptune-voyager-2.webp)

*Neptune photographed by Voyager 2, 1989. It was first found in 1846 with pen and paper, from the way Uranus misbehaved. NASA/JPL, public domain.*

On the data you already have, a good fit and a real law look the same. You only see the difference when you leave that data.

## Forty years of data winning

In the 1980s Frederick Jelinek, who led speech recognition research at IBM, is reported to have joked that every time a linguist left his group, the recognizer got better. Years later he [wrote](https://doi.org/10.1007/s10579-005-2693-4) that he had hoped the line was apocryphal, until two witnesses convinced him he had said it. Statistical models were beating grammars written by hand.

In 2001 Michele Banko and Eric Brill trained simple algorithms on up to a billion words ([*Scaling to Very Very Large Corpora for Natural Language Disambiguation*](https://aclanthology.org/P01-1005/)). Accuracy kept climbing, and which algorithm won changed as the data grew. They suggested spending less time on better algorithms and more on collecting data. More data beats better algorithms.

In 2008 Chris Anderson, then editor of Wired, announced [*The End of Theory*](https://www.wired.com/2008/06/pb-theory/): with enough data, correlation is enough. In 2011, at a symposium for MIT's 150th anniversary, Noam Chomsky criticized statistical models of language for approximating data without explaining anything. "That's a notion of success that's very novel," he said. "I don't know of anything like it in the history of science." Norvig answered in [*On Chomsky and the Two Cultures of Statistical Learning*](https://norvig.com/chomsky.html). A probabilistic model, he argues, can be the explanation.

In 2013 Nassim Taleb [pointed out the cost](https://www.wired.com/2013/02/big-data-means-big-errors-people/). More data usually means more variables, and spurious correlations grow much faster than real ones. In 2019 Rich Sutton wrote [*The Bitter Lesson*](http://www.incompleteideas.net/IncIdeas/BitterLesson.html). Over seventy years of AI research, general methods that scale with computation have beaten methods built on what people already knew about the domain, in chess, in Go, in speech and in vision.

On the problems engineers had to ship, data won for forty years. Wigner was asking how to tell a real compression from a fit.

## Scaling as the modern epicycle

A large language model is trained to predict the next piece of text. It doesn't learn the world directly. It learns how people describe the world, facts and phrasing and typos together. The error falls in a regular way as you add parameters, data and compute, and every further fixed drop in error needs a multiplicative increase in compute.

Whatever structure it learns is spread across billions of parameters. We can't read it, it gets worse away from the data it saw, and it often fails to combine what it knows. Scale tracks an average error. A confident wrong answer, or reasoning that breaks when the question is rephrased, is rare and large, and the average can keep falling while those failures stay put.

That doesn't make the models useless. Ptolemy's tables weren't useless either. Scale has bought accuracy the way he did, with a flexible family of models and a lot of fitting.

The models do learn pieces worth reusing. For a relation like "is the capital of", roughly the same step works across many subjects ([Hernandez et al., 2024](https://arxiv.org/abs/2308.09124)). A small circuit that copies patterns shows up at many sizes and does much of the work of learning from a few examples in the prompt ([Olsson et al., 2022](https://arxiv.org/abs/2209.11895)). Some of what a prompt asks for can be carried into a new context and added to another task ([Todd et al., 2024](https://arxiv.org/abs/2310.15213)).

Combining the pieces is where they fail. A model can know the Eiffel Tower is in Paris and Paris is in France and still fail, in one pass, to conclude that the tower is in France. The first step is reliable and the second much less so, often because it starts too late in the network to finish ([Yang et al., 2024](https://arxiv.org/abs/2402.16837); [Biran et al., 2024](https://arxiv.org/abs/2406.12775)). Trained on "A is B", models don't learn "B is A", the [reversal curse](https://arxiv.org/abs/2309.12288). Under some assumptions, combining these linear pieces can't also handle negation ([Chang, Mucsányi and Oh](https://arxiv.org/abs/2601.21601)).

Writing the middle step down fixes many of the failures. The model writes the two facts and then answers. The combination sits in the text, each extra step costs computation and can go wrong, and remembering the conclusion is not the same as deriving it. The written step gets the answer without putting the rule in the model.

## The structure science looks for

Hundreds of network designs look different on paper, and a growing number of them are one object seen twice. In 2020 [Katharopoulos and colleagues](https://arxiv.org/abs/2006.16236) showed that a transformer with a simpler kind of attention can be run one piece of text at a time, keeping a running state, exactly as an older network reads a sequence step by step. In 2024 [Tri Dao and Albert Gu](https://arxiv.org/abs/2405.21060) showed that a broad family of attention designs, and another family of sequence models that includes Mamba, are two views of the same mathematical object.

The resemblance can be measured. Stitch the first half of one trained network to the second half of another and, with a simple layer in between, it still works ([Bansal, Nakkiran and Barak, 2021](https://arxiv.org/abs/2106.07682)). As models get larger, distances between examples become more alike across designs, and between pictures and text ([Huh, Cheung, Wang and Isola, 2024](https://arxiv.org/abs/2405.07987)). In 2025 [Jha and colleagues](https://arxiv.org/abs/2505.12540) translated between the internal spaces of unrelated text models with no paired examples, which only works if those spaces share a geometry.

Shared training data is the obvious account wherever two models read the same internet, so I don't want to score this as a point for Wigner. Different designs, different slices of data, and an image model beside a text model are harder for that account to explain. Shared data is still in play.

In 1872 Felix Klein proposed the Erlangen Program. A geometry, he said, is whatever stays the same when you rotate, slide or reflect a figure.

In 2021 Bronstein, Bruna, Cohen and Veličković tried to carry that habit into deep learning, in [*Geometric Deep Learning*](https://arxiv.org/abs/2104.13478). A cat is still a cat a few pixels to the right, so the label should stay and the features that find its ears should move with the cat. Build that in and you get the layered pattern-matching used on images. A graph is the same graph under a renumbering of its nodes, so a network for graphs should ignore the numbers. Attention on its own sees an unordered bag, until position markers and a ban on looking ahead put the order back.

In 1918 Emmy Noether proved that a continuous symmetry of a physical law comes with a conserved quantity. Laws that don't change over time conserve energy. Laws that don't change from place to place conserve momentum. Laws that don't change under rotation conserve angular momentum. Symmetry also shows up in a network's weights, and it fixes quantities during training. Swapping two neurons and their connections leaves the output unchanged, which is part of why separately trained networks can be merged once the neurons line up ([Ainsworth, Hayase and Srinivasa, 2023](https://arxiv.org/abs/2209.04836)).

Large models find geometry of their own, with none of this installed. Concepts often lie along directions ([Park, Choe and Veitch](https://arxiv.org/abs/2311.03658)). What separates mammal from bird can sit at right angles to what separates animal from plant ([Park and colleagues](https://arxiv.org/abs/2406.01506)). Days of the week lie on a circle, and cities and dates can be read off the internal activations ([Engels et al., 2025](https://arxiv.org/abs/2405.14860); [Gurnee and Tegmark, 2024](https://arxiv.org/abs/2310.02207)). A transformer that only ever saw legal Othello moves builds a board it was never shown ([Li et al., 2023](https://arxiv.org/abs/2210.13382)). Scale finds structure, as Norvig said.

Category theory, from Samuel Eilenberg and Saunders Mac Lane in 1945, asks how things compose. You can know a thing from its relationships, which is what J. R. Firth said of words in 1957: "you shall know a word by the company it keeps." That is the bet a language model makes, and [Bradley, Terilla and Vlassopoulos](https://arxiv.org/abs/2106.07890) made the bet precise. In 2024 [Gavranović, Veličković and colleagues](https://arxiv.org/abs/2402.15332) treated symmetry as one case of a wider algebraic pattern, covering networks that repeat a step or split a job into parts.

Symmetries of the data shape the design and symmetries of the weights hold quantities fixed in training. Composition, whether the stored pieces can be used together, is the one still open.

## Methods that look for rules

In 2022 Yann LeCun proposed JEPA, in [*A Path Towards Autonomous Machine Intelligence*](https://openreview.net/forum?id=BZ5a1r-kVsf). Where a language model predicts the next piece of text and an image model predicts pixels, JEPA predicts inside a compressed representation and ignores detail that can't be predicted, the position of every leaf, the exact wording of a sentence. A physicist does the same by ignoring the color of a ball and writing the equation of motion. [V-JEPA 2](https://arxiv.org/abs/2506.09985), a video version trained on less than 62 hours of robot footage and told the robot's actions, planned arm movements in labs it had never seen. You still don't get an equation out of it.

A further step puts the network inside a theory. In [*Universal Differential Equations for Scientific Machine Learning*](https://arxiv.org/abs/2001.04385), Christopher Rackauckas and colleagues write the known physics as a differential equation, let a small network learn only the missing piece, and then search for a short equation with a few terms kept and the rest thrown out, the method of Brunton, Proctor and Kutz ([2016](https://doi.org/10.1073/pnas.1517384113)).

Foxes and rabbits are the whole cycle. The model is given the parts of the Lotka-Volterra equations for how rabbits breed and how foxes die, and not the terms for how the two species change each other. A small network learns the missing terms from a short, noisy stretch of data. The search turns the network into two terms of the right form, with coefficients close to the true ones. Run the recovered equations past the last observation and they keep tracking the real system, well beyond the data they came from. The same search with no network failed on that data.

[Cranmer and colleagues](https://arxiv.org/abs/2006.11287) recovered known force laws from graph networks shaped around the problem, and found a new formula for the concentration of dark matter in a simulation. [AI Feynman](https://doi.org/10.1126/sciadv.aay2631), by Udrescu and Tegmark, rediscovered all one hundred equations in its test from the Feynman Lectures, on clean data with the variables already chosen. Choosing the variables is often the hard part.

That is what finding a rule looks like. Two terms instead of thousands of weights, still good past the data, as gravitation was for Neptune, still the same equations inside a larger model, from a short noisy series, because the structure did some of the work.

Language models cover enormous ground and fail that list where people notice, in confident nonsense and in reasoning that breaks when a question is rephrased. The list doesn't make a rule true. Newton's law met it and still missed a drift in Mercury. What Kuhn wrote down in 1977, accuracy plus consistency, scope, simplicity and fruitfulness, is what scientists have used to choose, and a fit only supplies the first.

The structure side earned the doubt by publishing definitions while the other side shipped systems. The category-theory papers of 2025 and 2026 mostly continue that. Mahadevan gives one account of attention and of models that generate images by refining noise ([2026](https://arxiv.org/abs/2605.27259)). Another group penalizes attention that breaks the pattern and [reports gains](https://doi.org/10.1007/978-3-032-18162-6_3) on small tests, near GPT-2 or a small composition benchmark, and I haven't found an independent replication. Writing the steps out routed around the reversal curse. A program gives way when a rival looks able to do what it can't, which has not been shown.

Contingent facts, who won an election or what a word means in Buenos Aires, really do want a huge fitted model, and there may be no compact law of language as a whole. Science, engineering, mathematics and planning have compact laws, and so do logic, arithmetic and cause and effect. A model can memorize a Buenos Aires usage. It shouldn't have to memorize that a tower in Paris is a tower in France.

## It's already happening

On November 20, 2026, Levent Alpöge, working with Claude, released a proof of the Riemann hypothesis written as about 17 million lines of Lean. I wrote about that week in [*November 2026: The Month History Sped Up*](@/articles/2026-11-26-the-month-history-sped-up/index.md). The next day the Lean FRO and the Mathlib Initiative confirmed they had checked the proof with verifiers developed separately, and that the theorem matched the statement of the hypothesis already in Mathlib, the library of mathematics formalized and reviewed by people. In September 2026 Claude [formalized Fermat's Last Theorem](https://www.anthropic.com/research/formalizing-fermats-last-theorem) the same way.

I had treated the written-out steps as the objection. They're the evidence. The model produced millions of candidate steps by flexible fitting, each one written down and checked by a small program at the core of Lean that knows a handful of logical rules and nothing else. The facts got combined in the proof, where a checker could see the combination, not inside the weights.

The checker is small and indifferent to the training data, and a theorem proved once can be reused later. Mathlib is that reuse as a library. Chomsky was right that prediction isn't explanation, and Norvig was right that learning beats hand-written rules, which is also Sutton's bitter lesson, grandmasters' chess advice included. What these methods build in is the search for symmetry, conservation and composition. Neither side was offering that in 2009. The proofs are the search at scale. The model proposes more steps than a person could, a small set of rules decides what stands, and by November 2026 generating was cheap while verifying was not. You don't have to trust the generator, only the checker, and the checker is small enough to audit.

In [*A Proof Is Only as Good as Its Spec*](@/articles/2026-06-06-formal-verification-moves-trust/index.md) I argued that formal verification puts the risk in the statement you asked to have proved. Lean can certify 17 million lines and can't tell you they prove the statement you meant. Matching Mathlib's formulation of the Riemann hypothesis mattered for that reason. Proofs aimed at Valiant's conjecture still need someone to say they are that conjecture and not a neighbor of it.

The length of the proof doesn't answer Wigner. Seventeen million lines can show that a claim is true while the reason stays opaque, and the machines finished before mathematicians had time to read. We got a verified claim without the understanding that came with Newton's law. Pulling the ideas back out is its own research problem, and it's the one these methods are for.

![Kepler's woodcut of the path of Mars as seen from the Earth, a tangle of looping curves inside a circle marked with zodiac signs, with the labels Initium 1580 and Finis 1596.](/images/photos/kepler-mars-astronomia-nova.webp)

*The path of Mars as seen from the Earth, 1580 to 1596, from Kepler's* Astronomia Nova *(1609). Seen from the Sun, the loops are one ellipse. Public domain, via Wikimedia Commons.*

Two checks would let the picture fail, and neither has been run on large language models. Feed one relation's answer back in as the subject of the next and compare it with a relation fitted to the pair. Tree-shaped relations forced into a flat representation should break in places you can name beforehand. I'd give the view up if structure-first methods keep losing at scale, if a larger model chains two separately learned facts without writing the middle step, or if the resemblance between models is only shared training data.

Newton didn't beat Ptolemy by adding more circles. He changed the space of hypotheses so that a simple law could be found. In 2009 the right bet was more data, and it paid off for seventeen years. It gave us an extraordinary version of Ptolemy's machine. In November 2026 we saw what happens when that machine works under rules it has to obey. The part still missing is Wigner's, understanding why the laws it finds work.
