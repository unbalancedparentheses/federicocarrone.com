+++
title = "The Unreasonable Effectiveness of Data, and Its Limits"
slug = "the-unreasonable-effectiveness-of-data-and-its-limits"
date = 2026-12-07
draft = true
description = "In 1960 Wigner wondered at the unreasonable effectiveness of mathematics. In 2009 Google answered with the unreasonable effectiveness of data, and AI has spent fifteen years proving Google right. Symmetry, conservation laws and composition, from Klein and Noether to category theory, point to a different path: AI that finds the rules of the world the way science does."
[taxonomies]
keywords = ["ai", "llm", "category theory", "symmetry", "physics", "philosophy"]
[extra]
meta_description = "Wigner's mathematics versus Google's data. Why symmetry, conservation laws and category theory point to AI that finds rules instead of fitting them."
author = "Federico Carrone"
pinned = false
math = true
header_image = "/images/photos/santucci-armillary-sphere.webp"
header_image_caption = "Antonio Santucci's armillary sphere, Florence, 1588 to 1593, Museo Galileo. Photo: Sailko, CC BY-SA 3.0, via Wikimedia Commons."
header_image_note = "A gilded machine of rings within rings built to show the heavens as Ptolemy described them, with the Earth at the centre. It is beautiful, it predicted the sky well enough, and it was wrong about how the sky works."
header_image_alt = "A large gilded armillary sphere of nested rings on a carved golden stand, in a dark museum room with smaller globes in lit display cases behind it"
header_image_position = "center 40%"
+++

In 1960 the physicist Eugene Wigner published an essay with a title that became famous: [*The Unreasonable Effectiveness of Mathematics in the Natural Sciences*](https://doi.org/10.1002/cpa.3160130102). His point was simple and strange. Mathematicians invent structures for their own reasons, and decades later those same structures turn out to describe electrons, planets and light with absurd precision. Nobody knows why the world can be compressed into a few equations. Wigner called it "a wonderful gift which we neither understand nor deserve."

In 2009 three researchers at Google, Alon Halevy, Peter Norvig and Fernando Pereira, answered him with a paper whose title was a deliberate echo: [*The Unreasonable Effectiveness of Data*](https://doi.org/10.1109/MIS.2009.36). Their argument was that for problems like language, we should stop looking for elegant theories. Simple models trained on enormous amounts of data beat clever ones. Follow the data.

<!-- more -->

For the last fifteen years, artificial intelligence has been one long proof that Google was right. Large language models are the most spectacular result of that bet. I use them every day, I build companies on top of them, and I think they are changing civilization faster than our institutions can absorb.

And still, I think Wigner was asking the deeper question. Science did not advance by fitting more data. It advanced by finding the rules underneath the data: symmetries, conservation laws, and laws that compose with each other. The mathematics of that search, which goes from Felix Klein and Emmy Noether to category theory, is now showing up inside machine learning. This essay is about why I think that matters, what the evidence says, and how we could test it.

## Epicycles

For about fourteen centuries, astronomers predicted the motion of the planets with Ptolemy's model. Each planet moved on a small circle, the epicycle, whose centre moved on a larger circle around the Earth. When the predictions drifted, you added more circles. With enough of them the model could fit almost any orbit. In modern language, a sum of circles on circles is a Fourier series, and a Fourier series can approximate essentially any periodic motion. Ptolemy had a universal approximator.

The model worked. Sailors navigated with it and calendars were built on it. It got better every time someone added parameters. What it did not do was explain anything. It could not tell you why the planets moved the way they did, and it could not predict anything it had not been tuned on.

Kepler and then Newton replaced it with something small enough to write on a napkin: an inverse square law of gravitation. That law was not fitted to Mars. It explained Mars, and also the Moon, the tides, falling apples and comets nobody had seen yet. In the nineteenth century, irregularities in the orbit of Uranus let astronomers calculate where an unseen planet had to be, and Neptune was found there.

![Neptune seen by Voyager 2 in 1989, a deep blue disc with a dark oval storm and bright white clouds.](/images/photos/neptune-voyager-2.webp)

*Neptune photographed by Voyager 2, 1989. It was first found in 1846 with pen and paper, from the way Uranus misbehaved. NASA/JPL, public domain.*

The difference between fitting and understanding is invisible inside the data you fitted. It shows up outside it.

## The data side has won every round

The debate between laws and data is older than deep learning. In the 1980s Frederick Jelinek, who led speech recognition research at IBM, is reported to have said "every time I fire a linguist, the performance of the speech recognizer goes up." Statistical models were beating hand-written grammars.

In 2001 Michele Banko and Eric Brill showed in [*Scaling to Very Very Large Corpora for Natural Language Disambiguation*](https://aclanthology.org/P01-1005/) that simple learning algorithms given a thousand times more data overtook the sophisticated ones. That result became a slogan in the industry: more data beats better algorithms. The same year the statistician Leo Breiman described [*two cultures*](https://doi.org/10.1214/ss/1009213726) of statistical modeling, one that tries to understand the mechanism that produces the data and one that only tries to predict it. He argued the second culture was winning, and that it deserved to.

In 2008 Chris Anderson, then editor of Wired, went further in [*The End of Theory: The Data Deluge Makes the Scientific Method Obsolete*](https://www.wired.com/2008/06/pb-theory/). With enough data, he wrote, correlation is enough, and we no longer need models. The next year came the Google paper. In 2011, at a symposium for MIT's 150th anniversary, Noam Chomsky said that statistical models of language could mimic data without explaining anything, the way a weather forecast built from past weather does not tell you what weather is. Norvig answered in an essay, [*On Chomsky and the Two Cultures of Statistical Learning*](https://norvig.com/chomsky.html), and most of the field agreed with Norvig.

In 2019 Rich Sutton wrote [*The Bitter Lesson*](http://www.incompleteideas.net/IncIdeas/BitterLesson.html), the most cited version of the argument for the deep learning era. Over seventy years of AI research, he observed, methods that use general computation and learning have always ended up beating methods built on human knowledge of the domain. It happened in chess, in Go, in speech and in vision. Researchers keep trying to build in what they know, and every time scale wins.

Then came scaling laws and large language models, the strongest form of the data argument ever built.

The data side has won every engineering round for forty years. But Wigner's question was never about engineering. It was about why the world can be compressed at all, and what it means to have found the compression.

## Scaling as the modern epicycle

A large language model is trained to predict the next token of human text. It does not learn the world directly. It learns the statistics of how people describe the world, and it has to learn all of it: facts, but also phrasing, style, typos, formatting and every quirk of every writer. Scaling laws describe how its loss falls as you add parameters, data and compute, and they are power laws. Each further improvement costs roughly ten times more than the previous one.

These models learn far more structure than their critics expected. I will come back to that, because it is important. But whatever structure they learn is distributed across billions of parameters. We cannot read it, it degrades outside the training distribution, and, as we will see, the models often fail to combine what they know. That is what a fitted model looks like.

![Two black cabinets of the Frontier supercomputer at Oak Ridge with a long aisle of server racks between them under bright ceiling lights and yellow cable trays.](/images/photos/frontier-supercomputer.webp)

*The Frontier supercomputer at Oak Ridge National Laboratory. Photo: OLCF at ORNL, CC BY 2.0, via Wikimedia Commons.*

I do not think this makes LLMs useless or fake. Epicycles were not useless either. They were the best available technology for centuries. My claim is narrower. Scale has bought accuracy mostly by adding circles.

## The architecture zoo is smaller than it looks

One sign that something deeper is going on comes from the architectures themselves. The field has produced hundreds of designs: convolutional networks, recurrent networks, graph networks, transformers, state space models. They look very different. Increasingly, they turn out not to be.

Some of the equivalences are exact. [Katharopoulos and colleagues](https://arxiv.org/abs/2006.16236) showed in 2020 that a transformer with linear attention can be written as a recurrent network. In 2024 [Tri Dao and Albert Gu](https://arxiv.org/abs/2405.21060) showed that attention and state space models like Mamba are two views of the same mathematical object, which they called structured state space duality.

Other evidence is empirical. Different networks trained on the same data learn representations that can be measured as similar ([Kornblith et al., 2019](https://arxiv.org/abs/1905.00414)). You can take the first half of one trained network, glue it to the second half of another with a simple layer, and it works ([Bansal, Nakkiran and Barak, 2021](https://arxiv.org/abs/2106.07682)). In 2024 [Huh, Cheung, Wang and Isola](https://arxiv.org/abs/2405.07987) proposed the Platonic Representation Hypothesis: as models get larger, their representations converge, across architectures and even across modalities, toward a shared statistical model of reality. In 2025 [Jha and colleagues](https://arxiv.org/abs/2505.12540) translated between the embedding spaces of unrelated text models without any paired data, which only works if those spaces share a common geometry.

And the details of the design matter less than one would think. [Kaplan et al.](https://arxiv.org/abs/2001.08361) found that, at a fixed number of parameters, language model performance depends only weakly on the shape of the network. [Khatri and colleagues](https://arxiv.org/abs/2407.02423) used a diagrammatic language to generate fourteen variants of attention and trained them on a small language modelling task. The gap between the best and the worst was smaller than the variation they saw while tuning any single one of them.

I read this as a quiet point for Wigner. If very different machines trained on the same world keep converging to the same internal structure, the structure is probably in the world and not in the machines. Much of what we call architectural innovation looks like moving between equivalent points of a single space.

## Klein: structure is what stays the same

In 1872 Felix Klein proposed what became known as the Erlangen Program. His idea was that a geometry is defined by its symmetries. Euclidean geometry is the study of the properties that do not change when you rotate, translate or reflect a figure. Change the group of allowed transformations and you get a different geometry. Distances matter in one, only angles in another, only incidence in a third.

![A wall of glazed Nasrid tiles in blue, green, black and ochre, repeating star-shaped pieces locked into a regular pattern.](/images/photos/nasrid-tilework-granada.webp)

*Nasrid tilework, Convento de San Francisco, Granada. The craftsmen of Al-Andalus explored the symmetries of the plane centuries before mathematicians proved there are exactly seventeen ways to repeat a pattern across it. Photo: José Luis Filpo Cabana, CC BY 4.0, via Wikimedia Commons.*

In 2021 Michael Bronstein, Joan Bruna, Taco Cohen and Petar Veličković published [*Geometric Deep Learning: Grids, Groups, Graphs, Geodesics, and Gauges*](https://arxiv.org/abs/2104.13478), explicitly presented as an Erlangen Program for machine learning. Their argument is that the successful architectures of deep learning were not arbitrary inventions. They follow from the symmetries of the data. A cat is still a cat when it moves a few pixels to the right, so image networks should be translation equivariant, and that gives you convolutions. A graph is still the same graph when you renumber its nodes, so graph networks should be permutation equivariant. A transformer treats its input as a set, with order added on top through positional encodings.

The lesson is that good architectures can be derived instead of discovered by trial and error. You start by asking what transformations leave the meaning of your data unchanged, and the shape of the network follows.

## Noether: symmetry gives conservation

In 1918 Emmy Noether proved what is probably the most beautiful theorem in physics. Every continuous symmetry of a physical system corresponds to a conserved quantity. If the laws do not change over time, energy is conserved. If they do not change from place to place, momentum is conserved. If they do not change under rotation, angular momentum is conserved. Conservation laws, which physicists had discovered one by one through experiment, turned out to be consequences of symmetry.

The geometric deep learning book invokes Noether as an example of how far symmetry can take a science. What is less known is that her theorem applies literally to the training of neural networks.

A neural network has symmetries in its parameters: ways of changing the weights that do not change the function the network computes. If a ReLU neuron's incoming weights are multiplied by a constant and its outgoing weights divided by the same constant, the output is identical. If two hidden neurons are swapped together with their connections, the output is identical. When training is modelled as gradient flow, the continuous limit of gradient descent, each continuous symmetry of this kind produces a conserved quantity. [Kunin and colleagues](https://arxiv.org/abs/2012.04728) worked this out in *Neural Mechanics* in 2021 and showed that practical details like finite learning rates, momentum and weight decay break these conservation laws in ways that can be calculated, which explains real effects in how weight norms evolve during training.

Transformers have a particularly large symmetry of this kind. An attention head uses its query and key matrices only through the product $W_Q W_K^\top$. If you replace $W_Q$ by $W_Q A$ and $W_K$ by $W_K A^{-\top}$ for any invertible matrix $A$, nothing changes. That is a continuous symmetry for every head. By the same argument [Du, Hu and Lee](https://arxiv.org/abs/1806.00900) used for products of layers, gradient flow should conserve

$$W_Q^\top W_Q - W_K^\top W_K,$$

and the same holds for the value and output matrices. This is my own derivation of a known result applied to attention, not something I have seen measured. The discrete permutation symmetry of neurons, meanwhile, explains why separately trained networks can often be aligned and merged once their neurons are reordered ([Ainsworth, Hayase and Srinivasa, 2023](https://arxiv.org/abs/2209.04836)).

Klein tells us what to build into a model. Noether tells us what training preserves.

![Black and white photograph of technicians assembling the Gargamelle bubble chamber at CERN, a huge cylindrical body inside a ring of white magnet coils.](/images/photos/gargamelle-bubble-chamber.webp)

*The Gargamelle bubble chamber being assembled at CERN, 1970. In 1973 it found weak neutral currents, one of the first confirmations of the electroweak theory, a theory built from a symmetry principle. Photo: CERN, CC BY 4.0, via Wikimedia Commons.*

## Inside the models, knowledge has shape

Here I want to be fair to the data side. Large models trained without any of this mathematics still discover a surprising amount of geometry.

Many concepts are represented as directions in a model's internal space, the [linear representation hypothesis](https://arxiv.org/abs/2311.03658) formalized by Park, Choe and Veitch. Hierarchy shows up as orthogonality: what separates mammal from bird is orthogonal to what separates animal from plant. Categories of concepts form polytopes, simple geometric solids ([Park et al., 2025](https://arxiv.org/abs/2406.01506)). Some features are not lines at all. Days of the week and months of the year are arranged on circles ([Engels et al., 2025](https://arxiv.org/abs/2405.14860)). Language models contain linear maps of space and time, where the coordinates of cities and the dates of events can be read off their activations ([Gurnee and Tegmark, 2024](https://arxiv.org/abs/2310.02207)). A transformer trained only on sequences of legal moves of the board game Othello builds an internal representation of the board it never sees ([Li et al., 2023](https://arxiv.org/abs/2210.13382)).

So scale does find structure. Norvig is partly right. The question is what kind of structure, and whether it behaves like the structure science finds.

## Category theory: from shape to composition

Category theory was created in 1945 by Samuel Eilenberg and Saunders Mac Lane. Mac Lane had studied in Göttingen in the early 1930s, when Noether was there, and category theory grew out of the abstract, structural style of algebra that her school had made central. Where Klein asked what stays the same under transformation, category theory asks a more general question: how do things compose, and which maps between structures preserve that composition.

One of its central results, the Yoneda lemma, says that an object is completely determined by its relationships to all other objects. You do not need to look inside it. If you know every way it relates to everything else, you know what it is. Linguists had a version of this long before: "you shall know a word by the company it keeps." That distributional idea is what language models exploit. [Tai-Danae Bradley, John Terilla and Yiannis Vlassopoulos](https://arxiv.org/abs/2106.07890) made the connection precise, modelling language as a category where the meaning of an expression is the structure of all the ways it can be continued. [Moschella and colleagues](https://arxiv.org/abs/2209.15430) turned a related idea into an engineering tool: if each point is represented by its similarities to a fixed set of anchors instead of by its raw coordinates, different models' spaces line up.

In 2024 [Bruno Gavranović, Petar Veličković and colleagues](https://arxiv.org/abs/2402.15332) proposed Categorical Deep Learning, which generalizes geometric deep learning. Symmetry becomes one special case of algebraic structure. Architectures are described as algebras of monads, a construction that covers recurrent and recursive networks that symmetry alone does not explain. It is an attempt at something like a periodic table of architectures.

If geometry tells us what shape knowledge takes inside a model, category theory tells us whether the pieces fit together.

## Reusable parts that do not compose

This is where I think the most interesting open problem is.

Language models clearly learn reusable parts. For a subset of relations, such as "is the capital of" or "plays the instrument", the model decodes the answer with an approximately linear map that works across many subjects ([Hernandez et al., 2024](https://arxiv.org/abs/2308.09124)). For many other relations it does not. Tasks shown in a prompt get compressed into function vectors that can be transplanted into other contexts ([Todd et al., 2024](https://arxiv.org/abs/2310.15213)). Induction heads, a small circuit that copies patterns, appear in every transformer and are reused for all kinds of in-context learning ([Olsson et al., 2022](https://arxiv.org/abs/2209.11895)).

But models often fail to combine those parts. A model can know that the Eiffel Tower is in Paris and that Paris is in France, and still struggle to use both facts internally, in a single pass, to conclude that the Eiffel Tower is in France. Studies of latent multi-hop reasoning find that models perform the first step reliably and the second one much less so ([Yang et al., 2024](https://arxiv.org/abs/2402.16837)), often because the second step happens too late in the network ([Biran et al., 2024](https://arxiv.org/abs/2406.12775)). Models trained on "A is B" do not automatically learn "B is A", the [reversal curse](https://arxiv.org/abs/2309.12288). Composition of tasks shows a persistent gap between what models can do step by step and what they can do in one go ([Press et al., 2023](https://arxiv.org/abs/2210.03350); [Dziri et al., 2023](https://arxiv.org/abs/2305.18654)).

There may be a mathematical reason. [Chang, Mucsányi and Oh](https://arxiv.org/abs/2601.21601) studied whether learning a fact propagates to its logical consequences. Under their assumptions, composition reduces to conjunction, any conjunction well defined on linear features has to be bilinear, and bilinearity is incompatible with negation. Their result is about a specific local regime, so it does not prove that linear representations cannot compose. It does suggest that linear structure on its own runs into a wall, and that chaining facts may need something more.

This is Chomsky's 2011 complaint, made measurable. A student who memorized that the Eiffel Tower is in France has learned an answer. A student who can derive it has learned a rule. Large language models are partly both, and we do not know where the boundary is.

## Methods that look for rules

There is a family of methods in AI that is built around finding rules instead of fitting surfaces. Two of them illustrate what I mean.

The first is JEPA, the Joint Embedding Predictive Architecture that Yann LeCun proposed in 2022 in [*A Path Towards Autonomous Machine Intelligence*](https://openreview.net/forum?id=BZ5a1r-kVsf). A language model predicts raw data: the next token, or in images the next pixel. JEPA predicts in an abstract representation space. That design choice matters more than it seems. Much of reality is unpredictable detail, like the exact position of every leaf on a tree or the exact wording of a sentence. A model that has to predict raw data spends capacity on that noise. A model that predicts representations can ignore it and model only what is predictable. That is what a physicist does when she ignores the colour of a ball and writes down its equation of motion. Meta has built image and video versions, [I-JEPA](https://arxiv.org/abs/2301.08243) and [V-JEPA](https://arxiv.org/abs/2404.08471), and [V-JEPA 2](https://arxiv.org/abs/2506.09985) has been used as a world model to plan the actions of a robot arm in environments it was not trained in.

The second is scientific machine learning, and in particular the ecosystem built in Julia around [SciML](https://sciml.ai/), with libraries such as DifferentialEquations.jl, ModelingToolkit.jl and DataDrivenDiffEq.jl. Its central idea is to put the neural network inside the science instead of replacing the science with a neural network. In [*Universal Differential Equations for Scientific Machine Learning*](https://arxiv.org/abs/2001.04385), Christopher Rackauckas and colleagues write down the part of a system's physics that is already known as a differential equation and let a small neural network learn only the part that is missing. Then they use sparse regression, the [SINDy](https://doi.org/10.1073/pnas.1517384113) method of Brunton, Proctor and Kutz, to turn what the network learned back into a symbolic equation. In their predator and prey example, a network trained on a short stretch of data learns the missing interaction terms, sparse regression recovers them as equations, and the recovered model extrapolates far beyond the window it was trained on, where a pure neural network fails.

Others have followed the same pattern. [Cranmer and colleagues](https://arxiv.org/abs/2006.11287) trained graph networks with strong inductive biases, then extracted symbolic expressions from them, recovering known force laws and discovering a new formula that predicts the concentration of dark matter in a cosmological simulation. [AI Feynman](https://doi.org/10.1126/sciadv.aay2631) by Silviu-Marian Udrescu and Max Tegmark rediscovered all one hundred equations it was tested on from the Feynman Lectures on Physics.

![Composite image of the Bullet Cluster: galaxies over black space, with hot gas shown in pink in the middle and the mass measured by gravitational lensing shown in blue on both sides.](/images/photos/bullet-cluster.webp)

*The Bullet Cluster, two clusters of galaxies that collided. The pink is hot gas seen in X-rays. The blue is where gravitational lensing says the mass is, most of it dark matter that passed straight through. X-ray: NASA/CXC/M. Markevitch et al. Optical: NASA/STScI, Magellan/U. Arizona/D. Clowe et al. Lensing map: NASA/STScI, ESO WFI, Magellan/U. Arizona/D. Clowe et al. Public domain.*

The pattern is to learn flexibly and then compress into a law. That is the scientific method turned into software.

## What it means to have found a rule

Putting all of this together, I think there is a fairly concrete way to tell whether a system has found a rule or only fitted data. A rule has five properties.

The first is compression. A law has a handful of terms, not billions of parameters. The second is extrapolation. It keeps working outside the data it came from, the way gravitation kept working for Neptune. The third is invariance. It respects the symmetries of the problem and conserves what should be conserved, which is Klein and Noether. The fourth is composition. Pieces can be combined into larger systems that still work, which is what category theory studies. The fifth is data efficiency. Because the structure does part of the work, it can be learned from little data.

Scientific machine learning scores well on all five within the domains where it applies. JEPA is aimed at the first three. Large language models are extraordinary at breadth, but on this scorecard they mostly score low, and the most visible failures of current AI, from hallucination to brittle reasoning, sit precisely in the gaps.

## Too much theory, too few experiments

I should be honest about the state of the field I am arguing for. In 2025 and 2026 there has been a wave of papers applying category theory to large language models: topos theory, homotopy theory, Kan extensions, operads, loss functions that penalize non-functorial attention. I find many of them interesting. Most of them define things and few test them. The empirical results that exist are at the scale of GPT-2 or of small benchmarks like SCAN, and I have not found independent replications. Some evidence even cuts against the idea that structure helps, like the finding that the structure of attention barely affects performance.

Historically, the structure side lost the argument partly because it stayed on paper while the data side shipped. If category theory and geometry are going to matter for AI, they have to make predictions that could turn out to be wrong.

## Experiments that could prove this wrong

Here are three that I would like to see, and as far as I can tell none has been run directly on large language models.

The first tests composition. Fit the linear maps a model uses for individual relations, like "is located in" or "is the capital of", the way Hernandez and colleagues did. Then check whether applying two of them in sequence reproduces the map for the composite relation. In categorical language this asks whether the model's representation of relations is functorial. Measure it layer by layer, across relation types and model sizes. If composition holds, there is real categorical structure inside these models. If it fails, we get a precise map of where reasoning breaks.

The second adds geometry. Before testing composition, determine what shape each relation has. Some are plausibly linear, some circular, some hierarchical. Hierarchies embed naturally in hyperbolic space, which grows exponentially like a tree ([Nickel and Kiela, 2017](https://arxiv.org/abs/1705.08039)), and they fit badly in flat space. My prediction is that relations that are hierarchical but forced into flat linear representations will break composition in specific, predictable places. That prediction can fail.

The third tests conservation. Measure how real language model training, with the Adam optimizer and weight decay, drifts away from the quantities that Noether's theorem predicts should be conserved, like the difference between the query and key Gram matrices above. The way the conservation laws break could tell us something useful about optimization and stability.

Each of these is worth doing whichever way the result comes out.

## The strongest objection

The strongest objection to everything I have written is the history of the field. Norvig, Anderson and Sutton have the evidence on their side. From Jelinek to GPT, every time structure competed with data at scale, data won. Speech recognition, translation, chess, Go, vision and language all went the same way. Researchers who built their knowledge into systems kept being overtaken by researchers who built bigger systems.

There are other objections. As the Othello example shows, large models are not just lookup tables, and scale does discover structure. Scientific machine learning works best where we already know much of the form of the law, as in physics, chemistry and biology, and it is not clear that language or common sense have compact laws at all. JEPA is promising, but it has not beaten scaled generative models on broad benchmarks.

## A third option

Here is my answer.

Chomsky was right about the question and wrong about the method. Statistical models do not explain, and that matters. But his alternative was to write the rules by hand, and that lost.

Norvig was right about the method and wrong about the goal. Learning from data does beat hand coding. But prediction is not the end of science, and a model that predicts without explaining stops working exactly where we need it most, outside what we have already seen.

The Bitter Lesson is a lesson about hand-coded knowledge, like chess heuristics written by grandmasters. JEPA and scientific machine learning do not hard-code answers. What they build in is the search for structure: symmetry, conservation, composition and abstraction. There is a third option that neither side had in 2009, which is to use learning to discover the structure instead of to replace it.

Newton did not beat Ptolemy by adding more epicycles. He changed the space of hypotheses so that a simple law could be found. I think the future of AI will look less like one side winning and more like a division of labour. Scale proposes and structure disposes. Large models generate hypotheses, representations and candidate programs, and methods that look for rules compress them into laws that we can verify, compose and trust.

If mathematics really is unreasonably effective at describing the world, then the best AI should end up finding that mathematics, not routing around it.

## What would change my mind

I would take three things as evidence against this view. The first would be structure-first methods consistently failing to beat well-tuned standard models at scale over the next few years. The second would be composition failures disappearing with scale alone, without any change in architecture or training. The third would be the convergence between models turning out to be an artifact of shared training data rather than of shared structure in the world.

In 2009 the answer was more data, and for fifteen years that answer was right. But physics learned to find its laws by asking what stays the same. Klein tells us what to build in, Noether tells us what learning preserves, and category theory tells us what composes. The unreasonable effectiveness of data took us to Ptolemy. Getting to Newton will take Wigner's kind of effectiveness.
