+++
title = "The Unreasonable Effectiveness of Data, and Its Limits"
slug = "the-unreasonable-effectiveness-of-data-and-its-limits"
date = 2026-12-07
description = "In 1960 Wigner wondered at the unreasonable effectiveness of mathematics. In 2009 Google answered with the unreasonable effectiveness of data, and AI has spent the years since proving Google right. Symmetry, conservation laws and composition, from Klein and Noether to category theory, point to AI that looks for the rules of the world the way science does."
[taxonomies]
keywords = ["ai", "llm", "category theory", "symmetry", "physics", "philosophy"]
[extra]
meta_description = "Wigner's mathematics versus Google's data. What symmetry, conservation laws and category theory say about AI that finds rules instead of fitting them."
author = "Federico Carrone"
pinned = false
math = true
header_image = "/images/photos/santucci-armillary-sphere.webp"
header_image_caption = "Antonio Santucci's armillary sphere, Florence, 1588 to 1593, Museo Galileo. Photo: Sailko, CC BY-SA 3.0, via Wikimedia Commons."
header_image_note = "Rings within rings showing the heavens as Ptolemy described them, with the Earth at the center. The model behind it predicted the sky well for centuries and was wrong about how the sky works."
header_image_alt = "A large gilded armillary sphere of nested rings on a carved golden stand, in a dark museum room with smaller globes in lit display cases behind it"
header_image_position = "center 40%"
+++

In 1960 the physicist Eugene Wigner published an essay called [*The Unreasonable Effectiveness of Mathematics in the Natural Sciences*](https://doi.org/10.1002/cpa.3160130102). Mathematicians invent structures for their own reasons, and decades later those same structures turn out to describe electrons, planets and light with absurd precision. Nobody knows why the world can be compressed into a few equations. Wigner called it "a wonderful gift which we neither understand nor deserve."

In 2009 three researchers at Google, Alon Halevy, Peter Norvig and Fernando Pereira, answered him with a paper whose title was a deliberate echo, [*The Unreasonable Effectiveness of Data*](https://doi.org/10.1109/MIS.2009.36). They argued that for problems like language we should stop trying to write elegant theories. In their words, "simple models and a lot of data trump more elaborate models based on less data."

<!-- more -->

Since then, artificial intelligence has been one long proof that Google was right. I use language models every day, I build companies on top of them, and a year ago one of them changed the way I work. I'm not writing this as a skeptic.

Still, I think Wigner was asking the deeper question. Data was always necessary, but science advanced when someone found the rule underneath it, and the rules that lasted had a few things in common. They respected symmetries, they implied conservation laws, and they could be combined with other rules. The mathematics of that search, which goes from Felix Klein and Emmy Noether to category theory, is now showing up inside machine learning. I want to go through what it shows and where the evidence is weak. I also think the machine-checked proofs I wrote about last month already give part of the answer.

## Epicycles

For about fourteen centuries, astronomers predicted the motion of the planets with Ptolemy's model. Each planet moved on a small circle, the epicycle, whose center moved on a larger circle around the Earth. Ptolemy added an offset center and a point called the equant to make the speeds come out right. The tables built from this model predicted planetary positions and eclipses well enough for calendars, astrology and navigation.

Copernicus didn't fix this. Thomas Kuhn argued in *The Copernican Revolution* that putting the Sun at the center didn't make the predictions better, and Copernicus still needed circles riding on circles to match the sky. The people who switched did it because the new system hung together better, not because the data forced them to.

In modern terms, circles riding on circles are terms of a Fourier series. With enough of them you can approximate almost any periodic path. Ptolemy didn't use more than a few per planet, but the family of models he was working in could fit nearly anything. It could not tell you why the planets moved the way they did.

Kepler spent years trying to fit Tycho Brahe's observations of Mars with circles and failed by eight minutes of arc. He tried an ellipse and it worked. Newton then showed why the orbits had to be ellipses, with a law small enough to write on a napkin. That law explained Mars, the Moon, the tides, falling apples and the orbits of comets. In the nineteenth century, irregularities in the orbit of Uranus let astronomers calculate where an unseen planet had to be, and Neptune was found almost exactly there.

![Neptune seen by Voyager 2 in 1989, a deep blue disc with a dark oval storm and bright white clouds.](/images/photos/neptune-voyager-2.webp)

*Neptune photographed by Voyager 2, 1989. It was first found in 1846 with pen and paper, from the way Uranus misbehaved. NASA/JPL, public domain.*

On the data you already have, a good fit and a real law look the same. You only see the difference when you leave that data.

## Forty years of data winning

The argument between laws and data is older than deep learning. In the 1980s Frederick Jelinek, who led speech recognition research at IBM, is reported to have joked that every time a linguist left his group, the recognizer got better. Years later he [wrote](https://doi.org/10.1007/s10579-005-2693-4) that he had hoped the line was apocryphal, until two witnesses convinced him he had said it. Statistical models were beating hand-written grammars.

In 2001 Michele Banko and Eric Brill trained simple learning algorithms on up to a billion words in [*Scaling to Very Very Large Corpora for Natural Language Disambiguation*](https://aclanthology.org/P01-1005/). Accuracy kept climbing as the data grew, and the ranking between the algorithms shifted along the way. They suggested the field reconsider how much time it spent improving algorithms instead of collecting data. The industry turned that into a slogan, more data beats better algorithms.

The same year the statistician Leo Breiman described [*two cultures*](https://doi.org/10.1214/ss/1009213726) of statistical modeling. One assumes a model of how nature produces the data and estimates its parameters. The other treats nature as a black box and judges an algorithm only by how well it predicts. Breiman estimated that almost all academic statisticians belonged to the first culture, and he argued they should move toward the second.

In 2008 Chris Anderson, then editor of Wired, went further in [*The End of Theory: The Data Deluge Makes the Scientific Method Obsolete*](https://www.wired.com/2008/06/pb-theory/). With enough data, he wrote, correlation is enough. The next year came the Google paper. In 2011, at a symposium for MIT's 150th anniversary, Noam Chomsky criticized statistical models of language for approximating data without explaining anything. "That's a notion of success that's very novel," he said. "I don't know of anything like it in the history of science." Norvig answered in [*On Chomsky and the Two Cultures of Statistical Learning*](https://norvig.com/chomsky.html). His reply is worth reading because it isn't anti-science. Norvig cares about explanation too. He argues that probabilistic models are often the best explanation we have of something as messy as language.

In 2013 Nassim Taleb [pointed out the cost](https://www.wired.com/2013/02/big-data-means-big-errors-people/). More data usually means more variables, and the number of spurious correlations grows much faster than the number of real ones.

In 2019 Rich Sutton wrote [*The Bitter Lesson*](http://www.incompleteideas.net/IncIdeas/BitterLesson.html). Over seventy years of AI research, he observed, general methods that scale with computation, search and learning, have ended up beating methods built on human knowledge of the domain. It happened in chess, in Go, in speech and in vision. Then came scaling laws and large language models, the strongest form of the data argument anyone has built.

For forty years data has won every engineering argument. Wigner was asking something else. He wanted to know why the world compresses at all, and how we can tell when we've found the real compression.

## Scaling as the modern epicycle

A large language model is trained to predict the next token of human text. It doesn't learn the world directly. It learns the statistics of how people describe the world, and it has to learn all of it, the facts along with the phrasing, the formatting, the typos and the habits of every writer. Scaling laws say that loss falls as a power law in parameters, data and compute. In practice that means every further fixed drop in loss needs a multiplicative increase in compute.

These models learn far more structure than their critics expected, and I'll come back to that. But whatever structure they learn is spread across billions of parameters. We can't read it, it degrades outside the training distribution, and the models often fail to combine what they know.

Scaling laws also measure the wrong thing for the failures we care about. Loss is an average. The errors that matter, a confident wrong answer or reasoning that breaks when a question is rephrased, are rare and large, and an average says little about them. A loss curve can keep falling while the tail stays where it was.

![Two black cabinets of the Frontier supercomputer at Oak Ridge with a long aisle of server racks between them under bright ceiling lights and yellow cable trays.](/images/photos/frontier-supercomputer.webp)

*The Frontier supercomputer at Oak Ridge National Laboratory. Photo: OLCF at ORNL, CC BY 2.0, via Wikimedia Commons.*

That doesn't make language models useless or fake. Ptolemy's tables weren't useless either. They were the best technology available for centuries. I think scale has mostly bought accuracy the way Ptolemy did, with a flexible family of models and a lot of fitting.

## The architecture zoo is smaller than it looks

The field has produced hundreds of designs, from convolutional and recurrent networks to graph networks, transformers and state space models. They look very different on paper, and more and more of them turn out to be variations on the same thing.

Some of the equivalences are exact. [Katharopoulos and colleagues](https://arxiv.org/abs/2006.16236) showed in 2020 that a transformer with linear attention can be run one token at a time with a running state, exactly like a recurrent network. In 2024 [Tri Dao and Albert Gu](https://arxiv.org/abs/2405.21060) showed that a broad class of attention variants and state space models like Mamba are two views of the same mathematical object.

Other evidence is empirical. Different networks trained on the same data learn representations that can be measured as similar ([Kornblith et al., 2019](https://arxiv.org/abs/1905.00414)). You can take the first half of one trained network, glue it to the second half of another with a simple layer, and it still works ([Bansal, Nakkiran and Barak, 2021](https://arxiv.org/abs/2106.07682)). In 2024 [Huh, Cheung, Wang and Isola](https://arxiv.org/abs/2405.07987) proposed the Platonic Representation Hypothesis. As models get larger, the way they measure distance between data points becomes more alike, across architectures and even between vision and language. In 2025 [Jha and colleagues](https://arxiv.org/abs/2505.12540) translated between the embedding spaces of unrelated text models without any paired data, which only works if those spaces share a common geometry.

There's an obvious alternative explanation. Models trained on the same internet might converge because they saw the same data, not because the world has one structure. I can't rule that out. But when different architectures trained on different slices of data, and even on different modalities, keep landing on similar internal geometry, I think they're picking up something about the world, not about the training set. That's a point for Wigner.

## Klein: structure is what stays the same

In 1872 Felix Klein proposed what became known as the Erlangen Program. A geometry, he said, is defined by its symmetries. Euclidean geometry studies the properties that don't change when you rotate, translate or reflect a figure. Change the group of allowed transformations and you get a different geometry, where distances matter in one, only angles in another and only incidence in a third.

![A wall of glazed Nasrid tiles in blue, green, black and ochre, repeating star-shaped pieces locked into a regular pattern.](/images/photos/nasrid-tilework-granada.webp)

*Nasrid tilework, Convento de San Francisco, Granada. The craftsmen of Al-Andalus explored the symmetries of the plane centuries before mathematicians proved there are exactly seventeen ways to repeat a pattern across it. Photo: José Luis Filpo Cabana, CC BY 4.0, via Wikimedia Commons.*

In 2021 Michael Bronstein, Joan Bruna, Taco Cohen and Petar Veličković published [*Geometric Deep Learning: Grids, Groups, Graphs, Geodesics, and Gauges*](https://arxiv.org/abs/2104.13478), which they describe as an attempt to bring the Erlangen Program's mindset to deep learning. Their argument is that the architectures that work were not arbitrary inventions. Much of their shape follows from the symmetries of the data. A cat is still a cat when it moves a few pixels to the right, so the label should be invariant to shifts and the feature maps that locate its ears should shift along with it. Building that in gives you convolutions. A graph is still the same graph when you renumber its nodes, so graph networks should be indifferent to the numbering. Attention on its own treats its input as a set, and position encodings and causal masks are how we add order back.

Symmetry doesn't pick the whole architecture for you. It rules out a lot of bad choices and tells you where to start. You ask which transformations leave the meaning of your data unchanged, and a large part of the network follows.

## Noether: symmetry gives conservation

In 1918 Emmy Noether proved what many physicists consider the most beautiful theorem in physics. Every continuous symmetry of a physical system's action corresponds to a conserved quantity. If the laws don't change over time, energy is conserved. If they don't change from place to place, momentum is conserved. If they don't change under rotation, angular momentum is conserved. Conservation laws that physicists had found one by one through experiment turned out to be consequences of symmetry.

The geometric deep learning book cites Noether as an example of how far symmetry can take a science. Less known is that a close analogue of her theorem shows up in the training of neural networks.

A network has symmetries in its parameters, ways of changing the weights that don't change the function it computes. Multiply a ReLU neuron's incoming weights by a positive constant and divide its outgoing weights by the same constant, and the output is identical. Swap two hidden neurons together with their connections, and the output is identical. If you model training as gradient flow, the continuous limit of gradient descent, many continuous symmetries of this kind give you a quantity that stays fixed during training. [Kunin and colleagues](https://arxiv.org/abs/2012.04728) worked this out in *Neural Mechanics* in 2021. They also showed that finite learning rates, momentum and weight decay break these laws in ways you can calculate, which explains how weight norms actually evolve during training.

Attention has a large symmetry of this kind. A head uses its query and key matrices only through the product $W_Q W_K^\top$. If you replace $W_Q$ by $W_Q A$ and $W_K$ by $W_K A^{-\top}$ for any invertible matrix $A$, the head computes the same thing. Under gradient flow, the same argument [Du, Hu and Lee](https://arxiv.org/abs/1806.00900) used for products of layers says that

$$W_Q^\top W_Q - W_K^\top W_K$$

stays constant, and something similar holds for the value and output matrices. [Marcotte, Gribonval and Peyré](https://arxiv.org/abs/2506.06194) worked out the full set of conservation laws for attention and residual networks in 2025 and measured how discrete training departs from them. Real language models complicate the picture. Rotary position embeddings sit between the query and the key and break part of this symmetry, and optimizers like Adam are not gradient flow. The discrete symmetry of swapping neurons, meanwhile, explains why separately trained networks can often be merged once their neurons are put in the same order ([Ainsworth, Hayase and Srinivasa, 2023](https://arxiv.org/abs/2209.04836)).

So symmetry shows up twice, in the architecture we choose before training and in what training leaves untouched.

![Black and white photograph of technicians assembling the Gargamelle bubble chamber at CERN, a huge cylindrical body inside a ring of white magnet coils.](/images/photos/gargamelle-bubble-chamber.webp)

*The Gargamelle bubble chamber being assembled at CERN, 1970. In 1973 it found weak neutral currents, one of the first confirmations of the electroweak theory, a theory built from a symmetry principle. Photo: CERN, CC BY 4.0, via Wikimedia Commons.*

## Inside the models, knowledge has shape

To give the data side its due, large models find a lot of geometry on their own, without any of this built in.

Many concepts are represented as directions in a model's internal space, the [linear representation hypothesis](https://arxiv.org/abs/2311.03658) formalized by Park, Choe and Veitch. In a follow-up, [Park and colleagues](https://arxiv.org/abs/2406.01506) found that hierarchy is encoded as orthogonality. What separates mammal from bird is orthogonal to what separates animal from plant. Categories of concepts form polytopes, simple geometric solids. Some features aren't lines at all. Days of the week and months of the year sit on circles ([Engels et al., 2025](https://arxiv.org/abs/2405.14860)). Language models contain linear maps of space and time, where the coordinates of cities and the dates of events can be read off their activations ([Gurnee and Tegmark, 2024](https://arxiv.org/abs/2310.02207)). A transformer trained only on sequences of legal moves in the board game Othello builds an internal representation of a board it never sees ([Li et al., 2023](https://arxiv.org/abs/2210.13382)).

So scale does find structure, and Norvig is partly right. What I want to know is whether that structure behaves like the structure science finds.

## Category theory: from shape to composition

Category theory was created in 1945 by Samuel Eilenberg and Saunders Mac Lane. Mac Lane had done his doctorate in Göttingen in the early 1930s, and Noether's axiomatic way of doing algebra, where you study structures through the maps between them, influenced him greatly. Klein asked what stays the same under transformation. Category theory asks a more general question, how things compose and which maps between structures respect that composition.

One of its central results, the Yoneda lemma, says that an object is determined, up to isomorphism, by its relationships to all other objects. You don't need to look inside it. If you know every way it relates to everything else, you know what it is. In 1957 the linguist J. R. Firth said something close about language, "you shall know a word by the company it keeps." That distributional idea is what language models run on. [Tai-Danae Bradley, John Terilla and Yiannis Vlassopoulos](https://arxiv.org/abs/2106.07890) made the connection precise, modeling language as a category where the meaning of an expression is the structure of all the ways it can be continued.

In 2024 [Bruno Gavranović, Petar Veličković and colleagues](https://arxiv.org/abs/2402.15332) proposed Categorical Deep Learning, which generalizes geometric deep learning. Symmetry becomes one special case of algebraic structure, described with monads, and the same language covers recurrent and recursive networks that symmetry alone doesn't explain. It's an attempt at something like a periodic table of architectures.

I'm using the word structure for three related things. Symmetries of the data shape the architecture, symmetries of the parameters shape training, and composition shapes how knowledge combines. They come from the same mathematical tradition, but they're separate questions, and the third one is where I think the most interesting open problem is. Geometry describes the shape of what a model stores. Category theory asks whether those pieces compose.

## Reusable parts that don't compose

Language models clearly learn reusable parts. For a subset of relations, like "is the capital of" or "plays the instrument", a model decodes the answer with an approximately linear map that works across many subjects ([Hernandez et al., 2024](https://arxiv.org/abs/2308.09124)). For many other relations it doesn't. Tasks shown in a prompt get compressed into function vectors that can be moved into other contexts, and some of them can even be added together ([Todd et al., 2024](https://arxiv.org/abs/2310.15213)). Induction heads, a small circuit that copies patterns, show up across transformers of many sizes and seem to drive much of in-context learning ([Olsson et al., 2022](https://arxiv.org/abs/2209.11895)).

But models often fail to combine those parts. A model can know that the Eiffel Tower is in Paris and that Paris is in France and still struggle to use both facts, inside a single forward pass, to conclude that the Eiffel Tower is in France. Studies of latent multi-hop reasoning find that models perform the first step reliably and the second much less so ([Yang et al., 2024](https://arxiv.org/abs/2402.16837)), often because the second step starts too late in the network to finish ([Biran et al., 2024](https://arxiv.org/abs/2406.12775)). [Khandelwal and Pavlick](https://arxiv.org/abs/2510.01685) measured how often a model gets each of two steps right and still fails the combination. For a 3 billion parameter Llama 3 it happened in 20 to 100 percent of cases depending on the task. Bigger models did better, but the gap stopped shrinking between 70 and 405 billion parameters. Models trained on "A is B" don't automatically learn "B is A", which became known as the [reversal curse](https://arxiv.org/abs/2309.12288).

There may be a mathematical reason. [Chang, Mucsányi and Oh](https://arxiv.org/abs/2601.21601) studied whether learning a fact propagates to its logical consequences. Under their assumptions, composition reduces to conjunction, any conjunction well defined on linear features has to be bilinear, and bilinearity is incompatible with negation. The result holds in a specific local regime, so it doesn't prove that linear representations can't compose. It does suggest that linear structure on its own runs into a wall.

The obvious answer is chain of thought. Reasoning models write the intermediate step down, "the Eiffel Tower is in Paris, Paris is in France", and then they get it right. A model that composes by writing each step out is doing what a student does on paper, and it works. But then composition lives in the text the model produces rather than in its weights, and every step costs tokens and can go wrong. Memorizing that the Eiffel Tower is in France isn't the same as being able to derive it from two facts you already know. I'll come back to this, because writing the steps down turns out to be where the most interesting answer starts.

## Methods that look for rules

Some methods in AI are built around finding rules instead of fitting surfaces.

The first is JEPA, the Joint Embedding Predictive Architecture that Yann LeCun proposed in 2022 in [*A Path Towards Autonomous Machine Intelligence*](https://openreview.net/forum?id=BZ5a1r-kVsf). A language model predicts raw data, the next token, and an image generator predicts pixels. JEPA predicts in an abstract representation space instead. Much of reality is unpredictable detail, like the exact position of every leaf on a tree or the exact wording of a sentence. A model that has to predict raw data spends capacity on that noise. A model that predicts representations can ignore it and spend its capacity on what can be predicted, which is what a physicist does when she ignores the color of a ball and writes down its equation of motion. Meta built image and video versions, [I-JEPA](https://arxiv.org/abs/2301.08243) and [V-JEPA](https://arxiv.org/abs/2404.08471), and an action-conditioned version of [V-JEPA 2](https://arxiv.org/abs/2506.09985), trained on less than 62 hours of robot video, was used to plan the movements of robot arms in labs it had never seen. JEPA is still a large neural network and doesn't hand you an equation. What it changes is the objective, which pushes the model toward the predictable part of the world.

The second goes further. Scientific machine learning, and in particular the ecosystem built in Julia around [SciML](https://sciml.ai/) with libraries like DifferentialEquations.jl, ModelingToolkit.jl and DataDrivenDiffEq.jl, puts the neural network inside the science instead of replacing the science with a neural network. In [*Universal Differential Equations for Scientific Machine Learning*](https://arxiv.org/abs/2001.04385), Christopher Rackauckas and colleagues write the part of a system's physics they already know as a differential equation and let a small neural network learn only the part that's missing. Then they use sparse regression, the [SINDy](https://doi.org/10.1073/pnas.1517384113) method of Brunton, Proctor and Kutz, to turn what the network learned back into a symbolic equation.

Their predator and prey example shows the whole cycle. They give the model the parts of the Lotka-Volterra equations that describe how rabbits breed and foxes die, and leave out the terms for how they interact. A small network learns those missing terms from a short stretch of noisy data. Sparse regression turns the network into two terms with the right form and coefficients close to the true ones. Then they run the recovered equations past the last observation, and the prediction keeps tracking the true system well beyond the training window. Sparse regression on its own, without the network, failed to recover the equations from the same data.

Others have followed the same path. [Cranmer and colleagues](https://arxiv.org/abs/2006.11287) trained graph networks with strong inductive biases and then extracted symbolic expressions from them, recovering known force laws and finding a new formula that predicts the concentration of dark matter in a cosmological simulation. [AI Feynman](https://doi.org/10.1126/sciadv.aay2631) by Silviu-Marian Udrescu and Max Tegmark rediscovered all one hundred equations it was tested on from the Feynman Lectures on Physics, although from clean data where the relevant variables were already chosen, which is often the hardest part of real science.

![Composite image of the Bullet Cluster: galaxies over black space, with hot gas shown in pink in the middle and the mass measured by gravitational lensing shown in blue on both sides.](/images/photos/bullet-cluster.webp)

*The Bullet Cluster, two clusters of galaxies that collided. The pink is hot gas seen in X-rays. The blue is where gravitational lensing says the mass is, most of it dark matter that passed straight through. X-ray: NASA/CXC/M. Markevitch et al. Optical: NASA/STScI, Magellan/U. Arizona/D. Clowe et al. Lensing map: NASA/STScI, ESO WFI, Magellan/U. Arizona/D. Clowe et al. Public domain.*

You let a neural network fit the messy part first, then try to distill what it found into an equation that you can check.

## What it means to have found a rule

The predator and prey example gives a way to tell whether a system found a rule or only fitted data.

The recovered model is small, two terms instead of thousands of weights. It keeps working past the data it came from, the way gravitation kept working for Neptune. It respects the structure of the problem, because the known physics was built in and the learned part had to fit inside it. It composes, since you can drop those equations into a bigger model of an ecosystem and they still mean the same thing. And it was learned from a short, noisy series, because the structure did part of the work.

Large language models are extraordinary at breadth, but they're weak on most of those properties, and the most visible failures of current AI, from confident nonsense to reasoning that breaks when you rephrase a question, sit in those gaps.

I'm not claiming these properties make a rule true. Kuhn would object, and he'd be right to, since Newton's law had all of them and still couldn't account for a small drift in Mercury's orbit. In 1977 he listed what scientists actually use to choose between theories: accuracy, consistency, scope, simplicity and fruitfulness. The list above is close to his. A fitted model already has accuracy, so the claim is smaller than it sounds. Science has always preferred theories with the other four, and a system that looks for them is doing what scientists do.

## The weak spot of the structure side

The structure camp has a credibility problem. For decades it published definitions while the data camp shipped working systems, and that's still partly true. In 2025 and 2026 there has been a wave of papers applying category theory to language models. Sridhar Mahadevan has proposed [Kan extension transformers](https://arxiv.org/abs/2605.27259) that unify attention and diffusion in one categorical language, and another group added a [loss that penalizes attention when it breaks categorical structure](https://doi.org/10.1007/978-3-032-18162-6_3) and reported gains on small compositional benchmarks. I find many of these papers interesting. Most define things and few test them. The experiments that exist are at the scale of GPT-2 or small benchmarks like SCAN, and I haven't found independent replications.

Kuhn would say this is how paradigms behave. Anomalies like the reversal curse don't bring one down. They get worked around, and chain of thought is a very good workaround. A paradigm gets replaced when a rival looks like it can solve the problems the old one can't, and the structure side hasn't convinced many people of that yet.

There's also a harder objection. Physics has low-dimensional laws. Language and history are full of contingent facts that don't fit on a napkin, like who won an election or what a word happens to mean in Buenos Aires. Maybe there's no compact law of language to find, and a huge fitted model is the right tool for it.

I think that's partly true. But a lot of what we want from AI isn't trivia. It's science, engineering, mathematics and planning, and those domains do have compact laws. Even inside language, the parts we care about most, like logic, arithmetic and cause and effect, are the parts where composition matters. A model can memorize which word means what in Buenos Aires. It shouldn't have to memorize that if the tower is in Paris and Paris is in France, the tower is in France.

## It's already happening

Chomsky had a point that prediction isn't explanation, even though writing grammars by hand failed. Norvig was right that learning beats hand-written rules, but a system that only predicts breaks where we leave the training data, and that's often where we need it most.

The Bitter Lesson is about hand-coded knowledge, like chess heuristics written by grandmasters. Methods like SciML don't hard-code answers. What they build in is the search for structure, through symmetry, conservation, composition and abstraction. Neither side in 2009 had a third option, using learning to discover the structure instead of replacing it.

Last month I [wrote](@/articles/2026-11-26-the-month-history-sped-up/index.md) about the week machines produced proofs of problems mathematicians had been chasing for more than a century. Levent Alpöge, working with Claude, published a proof of the Riemann hypothesis written as about 17 million lines of Lean. The next day the Lean FRO and the Mathlib Initiative confirmed they had verified it with independently developed checkers, and that the theorem matched the statement of the hypothesis that already lived in Mathlib. In September Claude had formalized Fermat's Last Theorem the same way.

When I started writing this essay I treated chain of thought as an objection I had to answer. I now think it's the best evidence for the argument. Look at how those proofs were made. A language model, the most Ptolemaic machine anyone has built, generated millions of candidate steps through the kind of flexible pattern fitting I've been describing. Every step was written down, and every step was checked by Lean's kernel, a small program that knows a handful of rules of logic and nothing else. The model didn't have to compose facts inside its weights, because the composition happened in the proof, where it could be checked.

The kernel has most of the properties from the predator and prey list. It's tiny. It doesn't care what data the model was trained on. It applies the same rules to every step, and a theorem proven once can be used inside every later proof. Mathlib is composition turned into infrastructure, a library where every result can be plugged into any other.

So the third option is already producing results, and it looks like Ptolemy and Newton working together. The model proposes at a scale no person can match, and a small system of rules decides what survives. Last month I put it as generating got cheap and verifying didn't. It's the same division of labor seen from the other side.

Taleb would call this a barbell. On one side there's a huge, cheap generator that's wrong often. On the other there's a tiny checker that only knows how to say no, following rules simple enough to write on a few pages. You don't have to trust the generator, only the checker, and the checker is small enough to audit.

Taleb would also say that technology comes from tinkering, and theory shows up later to take the credit. I think he's mostly right, and the Lean proofs are tinkering at enormous scale, inside rules that decide what counts.

It also changes where people are still needed. In [A Proof Is Only as Good as Its Spec](@/articles/2026-06-06-formal-verification-moves-trust/index.md) I argued that formal verification doesn't remove risk. It moves it into the specification. The same thing happens here. Lean can confirm that 17 million lines prove a statement. It can't tell you whether the statement is the one you meant. That's why matching the Mathlib formulation of the Riemann hypothesis mattered, and why the machine-made proofs of VP ≠ VNP are still waiting for someone to confirm they prove Valiant's conjecture and not something close to it. Choosing the right statement is the Newton part of the job, and so far people still do it.

There's one more thing these proofs don't give us, and it's what Wigner cared about. A proof spread across 17 million lines establishes that something is true without helping anyone understand why. Computers verified the Riemann proof before mathematicians had time to read it. We got a law without the understanding that came with Newton's. Extracting the ideas from those proofs is now a research problem of its own, and it's exactly the kind of problem the methods in this essay are for.

![Kepler's woodcut of the path of Mars as seen from the Earth, a tangle of looping curves inside a circle marked with zodiac signs, with the labels Initium 1580 and Finis 1596.](/images/photos/kepler-mars-astronomia-nova.webp)

*The path of Mars as seen from the Earth, 1580 to 1596, from Kepler's* Astronomia Nova *(1609). These are the loops Ptolemy's circles had to reproduce. Seen from the Sun, the same motion is one ellipse. Public domain, via Wikimedia Commons.*

## Experiments that could prove this wrong

If category theory and geometry are going to matter for AI, they have to make predictions that could turn out to be wrong. Here are two I'd like to see. As far as I can tell, neither has been run on large language models in this form.

The first tests composition. Hernandez and colleagues fit a map from the representation of a subject in the middle of the network to the representation of the answer near the end. Those maps can't simply be multiplied, because the output of one lives at a different layer and position than the input of the next. The test has to go through the model. Take the answer to the first relation, patch it back in as the subject at the right layer, apply the second relation, and compare the result with the map fitted directly for the composite relation. Control it with shuffled relations and held-out chains, and check that the identity relation behaves like an identity. In categorical terms this asks whether the model's handling of relations is functorial. If it is, there's real categorical structure inside these models. If it isn't, we get a precise map of where reasoning breaks, and the measurement itself tells us whether the problem is the model or the probe.

The second adds geometry. Before testing composition, find out what shape each relation has. Some are plausibly linear, some circular, some hierarchical. Hierarchies fit naturally in hyperbolic space, which grows exponentially like a tree ([Nickel and Kiela, 2017](https://arxiv.org/abs/1705.08039)), and fit badly in flat space. My prediction is that hierarchical relations forced into flat linear representations will break composition in specific places you can name in advance.

## What would change my mind

Three things would change my mind. If structure-first methods keep failing to beat well-tuned standard models at scale over the next few years, I'm wrong about how much they matter. If a larger model, with no changes in architecture or training, reliably chains two facts it learned separately without writing the intermediate step down, I'm wrong about how much structure we need to build in. And if the convergence between models turns out to come from shared training data rather than shared structure in the world, I'm wrong about Wigner.

Newton didn't beat Ptolemy by adding more circles. He changed the space of hypotheses so that a simple law could be found. In 2009 the right bet was more data, and it paid off for seventeen years. It gave us an extraordinary version of Ptolemy's machine. Last month we saw what happens when that machine works under rules it has to obey. The part still missing is Wigner's, understanding why the laws it finds work.
