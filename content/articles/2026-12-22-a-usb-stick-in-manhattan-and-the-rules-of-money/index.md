+++
title = "A USB Stick in Manhattan and the Rules of Money"
slug = "a-usb-stick-in-manhattan-and-the-rules-of-money"
date = 2026-12-29
draft = false
description = "Bitcoin was built so that nobody could change the rules of money at will. What happens when those rules have to change in an emergency? A response to Sebastián Katz on verifiability, the hierarchy of money, shared infrastructure, zero-knowledge proofs, and governance."
[taxonomies]
# keywords = ["bitcoin", "ethereum", "cryptography", "institutions", "finance", "zkp", "argentina"]
keywords = []
[extra]
unlisted = true
meta_description = "A response to Sebastián Katz on Bitcoin, Ethereum, verifiability, zero-knowledge proofs, PropAMMs, and the institutional trilemma of changing the rules of money."
author = "Federico Carrone"
pinned = false
header_image = "/images/photos/treasury-bond-vault-1914.webp"
header_image_caption = "Bond vault of the Office of the Comptroller of the Currency, U.S. Treasury Department, holding $900 million in bonds securing government deposits and the postal savings fund, Washington, D.C., 1914. National Photo Company Collection, Library of Congress, public domain."
header_image_note = "In 1914, checking the reserves behind public deposits meant opening a vault and counting paper bonds. Today the question is still who can verify the rules and at what cost."
header_image_alt = "Black-and-white photograph of a U.S. Treasury bond vault in 1914: two clerks in suits inspect shelves of ledgers and certificates through an open wrought-iron gate, flanked by walls of numbered steel compartments"
header_image_position = "center 45%"
+++

*This essay is a response to [¿Sepultado bajo el peso de un nuevo trilemma? Bitcoin y las amenazas criptográficas](https://www.alquimiaseconomicas.com/p/sepultado-bajo-el-peso-de-un-nuevo), published by Sebastián Katz in Alquimias Económicas on December 21, 2026.*

On Thursday, November 9, 2023, a courier walked across Manhattan with a USB stick in his pocket. Inside were the instructions to settle trades in U.S. Treasury bonds.

He worked for the U.S. arm of the Industrial and Commercial Bank of China (ICBC), the world's largest bank by assets. Ransomware, a virus that locks computers until someone pays up, had knocked all of its systems offline, and other banks cut their links right away so the infection wouldn't spread ([Bloomberg](https://news.bloomberglaw.com/banking-law/worlds-biggest-bank-forced-to-trade-via-usb-stick-after-hack)). It could have been the briefcase from *Pulp Fiction* crossing town, except instead of glowing when you open it, it held files for settling Treasuries.

<!-- more -->

![Screenshot of Bloomberg's November 10, 2023 exclusive headline, "World's Biggest Bank Has to Trade Via USB Stick After Hack," with a Bloomberg Surveillance video player covering the ICBC cyberattack.](/images/photos/icbc-bloomberg-usb-2023.webp)

*Bloomberg's exclusive headline after the ICBC ransomware attack, November 2023.*

Because ICBC stopped sending electronic instructions to Bank of New York Mellon (the central settlement bank where these trades close), agreed deals got stuck. According to Reuters, that clog left the unit temporarily owing BNY Mellon $9 billion, far above its own capital. Beijing had to wire emergency cash while both banks worked through the backlog by hand. In December 2024, the [SEC formally censured ICBC Financial Services](https://www.sec.gov/files/litigation/admin/2024/34-101794.pdf), without a fine, for nearly four months of incomplete books and missing confirmations.

One intermediary going offline produced a $9 billion debt in hours and months of broken bookkeeping. That happens because in traditional finance every bank keeps its own closed ledger. When one piece breaks, nobody knows right away who owes what to whom until separate firms compare books by hand.

## The Eurodollar system

That opacity explains how the dollar actually works across the world. The story starts in 1944 at Bretton Woods, where Britain proposed a neutral supranational currency, the *bancor*, so no single country would dominate world trade. It lost to the United States, which installed the dollar convertible into gold. The snag showed up right away: rebuilding Europe and Japan needed far more dollars than the official U.S. system could supply without running out of gold, while Washington capped what American banks could pay on deposits at home.

The workaround arrived with a Cold War irony. In the 1950s, the Soviet Union needed dollars to sell oil and grain, but feared Washington would freeze its accounts if it kept them in New York. So it moved them to European banks (one of them, in Paris, operated under the telex address EUROBANK). Around the same time, in 1957 Britain restricted the use of sterling to finance trade between third countries. Not wanting to lose that business, banks in London, and later Zurich, Tokyo, and Singapore, began taking dollar deposits and writing dollar loans on their own books, outside U.S. jurisdiction. That's how **Eurodollars** were born, decades before the euro existed and with no connection to the European currency.

Here's how it works in practice. Think of a Japanese company buying machinery from a Swedish factory. Nobody in Stockholm wants yen and nobody in Tokyo keeps Swedish kronor around, so they pay in dollars. Not a single bill leaves Washington and the Federal Reserve never touches the trade: a bank in Tokyo transfers a dollar accounting entry to the exporter's bank in London, and when a London bank grants a new dollar loan to an Asian firm, it creates those dollars on its own ledger without asking anyone for permission. A Eurodollar is a private promise to pay dollars written outside the United States.

To scale that to trillions of dollars a day without auditing every firm on Earth, banks shifted to standardized collateral: **repos** (very short-term wholesale loans backed by bonds) and **FX swaps** (dollar loans backed by another currency: I lend you dollars today, you hand me yen or euros, and at maturity we swap them back). Today that whole network rests on roughly twenty-five global dealer banks stitching together thousands of private ledgers (the top five hold about a third of currency-swap positions and the top twenty-five over 80%). Around $4 trillion a day clears through CLS, the private clearinghouse where big banks settle foreign exchange. In December 2022, the [Bank for International Settlements (BIS)](https://www.bis.org/publications/qr-202212/dollar-debt-fx-swaps-and-forwards-huge-missing-and-growing) found more than $80 trillion in off-balance-sheet dollar payment obligations tucked inside these contracts (real debt visible at best in footnotes), larger than all U.S. Treasury bills, repo, and commercial paper combined. We already live on a distributed ledger of digital dollars, except it's private, closed, and almost invisible.

The underlying flaw is that the same desks allocating credit create the ledger dollars they lend, and the entire circuit depends on collateral that never stretches far enough. While the cycle rises, nobody asks too many questions and banks accept shakier guarantees. Before 2007 that funded unpayable subprime mortgages and asset bubbles. In August 2007 doubt hit what those guarantees were worth and banks cut back risk on their balance sheets. Since then the world has lived with a chronic dollar shortage: just like in the 1997-98 Asian crisis preview, whenever fear returns (2007-08, 2011, 2013-14, 2018-19, March 2020, and 2022-23), nobody lends against shaky collateral, everyone rushes into U.S. Treasury bills, and global credit freezes.

Because all that bookkeeping runs outside the United States, the Federal Reserve barely sees it. In 2008, while the system was collapsing into the worst downturn since the 1930s, its own *Beige Book* used the word "recession" only five times all year. According to the BIS itself, when a liquidity squeeze hits, central banks end up "setting policy in a fog."

## What Katz argues and what verification solves

In Manhattan, there was a legitimate order the system couldn't process because its books were closed. Sebastián Katz, director of the undergraduate Economics program at the University of Buenos Aires (UBA), knows his monetary history, avoids standard crypto clichés, and flips the question around: what happens when an open ledger smoothly processes a valid order that the owner of the money never authorized?

His essay makes two separate arguments. The first goes after Bitcoin as money and technology, and there the data shows something else. The second, in the last third, challenges Bitcoin as a property-rights system under technological shocks, raising an excellent question much of the industry dodged for fifteen years:

1. **Monetary rigidity:** money has value because it cuts transaction costs, not because it's scarce. The 21 million cap blocks elasticity, and Bitcoin failed as everyday money.
2. **Stablecoins and DeFi as limits:** stablecoins (tokens pegged one to one to the dollar) prove crypto ended up riding on state money, and decentralized finance (DeFi) slides back toward heavily overcollateralized loans.
3. **"Absurd diseconomy of scale" and low throughput:** with fixed block space, more users push fees up instead of down, and Bitcoin handles roughly 7 transactions per second compared to 1,500 for credit cards.
4. **A "virtually inescapable" technical trilemma:** blockchains can't get scalability, security, and decentralization at the same time.
5. **Incomplete contracts and unmigrated coins:** facing the December 2026 warnings on AI and cryptography, "code is law" breaks down because nobody holds clear authority over what went unwritten. If the network freezes old coins (including Satoshi's million), it expropriates rightful owners. If it does nothing, an attacker can drain them with valid signatures.
6. **The new institutional trilemma:** facing a fast-moving threat, a network like Bitcoin can't keep decentralized governance, property protection, and speed of adaptation all at once.

The classic traits of good money Katz starts from (discipline and elasticity) leave out one key variable: the cost of checking on your own that the rules are being kept. Every trusted intermediary is a spot where something can break or where someone can change the rules on their own. We have to be clear about what that verification solves and what it leaves out:

| What can be verified on-chain | What remains unresolved |
|---|---|
| Monetary issuance | Future purchasing power |
| Execution of a transaction | Legitimacy of whoever authorized it |
| Loan collateral | Overall solvency of the borrower |
| Protocol compliance | Legitimacy of the rules themselves |

My reply doesn't defend Bitcoin with Ethereum's arguments as if they were the same thing. I'll start with December and property rights, where Katz hits hardest, move to the three areas where the data contradicts his view, and end with the core of his essay: how to change the rules without breaking them.

## December 2026: whose coins are they?

On December 2, 2026, the White House, the NSA, and CISA issued a [joint statement](https://www.whitehouse.gov/wp-content/uploads/2026/12/Encryption-Statement.pdf) urging a faster move to post-quantum cryptography, a generation of algorithms built to resist quantum computers and new mathematical attacks. The notice followed findings from frontier models at OpenAI and Anthropic, while making clear there was no immediate or widespread threat. On December 5, [both companies confirmed](https://openai.com/index/joint-statement-recent-advances-cryptography/) classical mathematical weaknesses in conventional systems, said NIST's post-quantum standards remain intact, and moved their own internal switchover up to the first half of 2027.

Neither document names Bitcoin, but its signatures use the conventional public-key cryptography now under review.[^1] It works with two keys: you share the public key to receive money and let anyone check your signature, and you keep the private key secret because it authorizes spending. If someone derives your private key from your public key, they can spend your money with a transaction the network sees as completely valid.

Between December 2 and December 5, Bitcoin fell 26.9%. Of the 43,079 bitcoins (about $2 billion) moved from wallets untouched for seven years or more, only 9.7% went to exchanges and roughly 88% moved to unidentified addresses. As Katz admits, a public chain shows where the money went, not why it moved. What the episode did expose is asymmetric disclosure: OpenAI and Anthropic coordinated with Washington first, held back technical details, and sped up their own migrations while open protocols worked in the dark.

Katz contrasts that drop with the near-total calm in bank stocks over the same days, crediting banks' legal identities and central authorities for responding. Still, bank stocks not moving proves neither technical strength nor speed. As Katz himself acknowledges, it can just be complacency alongside expectations of a state bailout. [Project Leap by the BIS](https://www.bis.org/publications/project-leap-phase-2-quantum-proofing-payment-systems), with European central banks and SWIFT, documented in December 2025 how hard it is to coordinate a post-quantum transition across banks and vendors. The Bank of England repeated the warning in 2026, and retiring the old SHA-1 algorithm took over a decade.

Closed systems that encrypt secrets also face *harvest now, decrypt later* attacks: anything intercepted today stays exposed forever. Bitcoin and Ethereum's base layer don't encrypt secrets, but they carry millions of public keys already visible on-chain. A [May 2025 report by Chaincode Labs](https://chaincode.com/bitcoin-post-quantum.pdf) estimated that 20% to 50% of circulating bitcoins (4 to 10 million) sit in legacy addresses, Taproot outputs, or reused addresses with exposed public keys, just like every ordinary Ethereum account that has ever signed a transaction. Banks' concrete advantage lies elsewhere: they tie accounts to legal identities, make it clear whom to sue, tap state liquidity, and can return losses after the damage.

### Who decides what went unwritten

Katz uses incomplete-contracts theory to make a very good point: no agreement can foresee every future, so what matters is who holds the residual rights of control to decide whatever went unwritten. When an unforeseen shock like 2026 cryptography hits, he argues, "code is law" breaks down because there's no clear authority to update the rules.[^2]

He's right that the caricature of code replacing institutions doesn't hold up for five minutes. On a public network there's no single owner, and nodes (the independent computers checking every block) don't run things alone either. My node can reject a rule I don't like, but it can't make you accept payment in the bitcoins of my chain. In practice power is split among developers, node operators, miners, exchanges, stablecoin issuers, and users. Even BlackRock's IBIT ETF, one of the most successful ways to bring Bitcoin to traditional investors, hands it to a custodian that decides which fork counts as "Bitcoin" for its fund. Bitcoin's monetary policy and security are a social contract built around a verifiable ledger.

The blocksize war, from 2015 to 2017, shows how that veto works. In May 2017, 58 firms claiming over 83% of mining power signed the New York Agreement to double the block size via SegWit2x. Bitcoin Cash split off in August, and SegWit2x collapsed in November after developers and node operators threatened to reject non-compliant blocks, convinced that keeping full nodes cheap on an ordinary computer is the main defense against corporate or state capture. The limit is clear: nodes hold a veto, not sole sovereignty. Ethereum gives the counterexample: in 2016, after The DAO hack, the community approved an extraordinary balance change to return stolen funds. The price was a permanent split, Ethereum Classic, and the end of any promise of absolute immutability.

### What to do with unmigrated coins

Here is Katz's sharpest trap: if the network freezes old coins that fail to migrate in time (including the million attributed to Satoshi) to keep an attacker from stealing them and crashing the price, it expropriates rightful owners who simply haven't touched their keys since 2011. If it does nothing, an attacker breaks the signatures and drains them with valid transactions. He's right to separate ledger integrity from rightful ownership: leaving your bitcoins untouched doesn't make them abandoned money.

Before an attack there are four paths, and each makes different people pay the bill: leave the rules alone and accept a theft that crashes the price, freeze old addresses past a deadline and expropriate anyone who didn't migrate, rate-limit how fast vulnerable addresses can spend to soften the blow, or allow recovery via cryptographic proofs over the original seed phrase (which leaves out 2009 addresses).

If the threat hit tomorrow without a prior protocol, on Bitcoin I'd oppose forcibly freezing third-party coins, including Satoshi's. At most I'd debate rate-limiting how fast vulnerable addresses can spend: adding a delay protects everyone else without taking funds permanently from the rightful owner, even though it accepts some owners would lose their savings. The same goes *after* a theft. If Satoshi's coins move tomorrow with signs of an attack and the attacker sells part on open markets to good-faith buyers, reversing trades punishes buyers who followed every rule and forces you to appoint an off-chain discretionary judge. On Bitcoin my answer is still not to reverse history.

On Ethereum the situation is different. There's already a [post-quantum emergency plan](https://ethresear.ch/t/how-to-hard-fork-to-save-most-users-funds-in-a-quantum-emergency/18901) drafted in March 2024 that freezes exposed ordinary accounts so owners can recover funds with zero-knowledge proofs over their seed phrases. That's more viable on Ethereum given its coordination culture and standard seed phrases, though it reopens extraordinary balance interventions and strands older accounts. Bitcoin and Ethereum answer differently because they sell different guarantees.

On this point I agree with Katz: against the "migrate or lose your coins" dilemma of a network with no central authority, traditional banking separates ownership and inheritance from a technical key. In places like New York, unclaimed bank balances move into public custody where owners or heirs can claim them with no deadline. Matching that protection without reinstalling a central authority remains an open problem for Bitcoin.

## Where the data contradicts Katz

### The 86-cent dollar, rigidity, and public rails

Those limits on inheritance and property are real, but they don't explain why these networks keep growing. To see why, you have to separate the currency from the rail it rides on.

Look at Saturday, March 11, 2023. The day before, Silicon Valley Bank had failed, fourteen days after a clean audit while the Fed sat on thirty-one unresolved supervisory findings. Circle, the company behind USDC, announced that $3.3 billion of its reserves (about 8%) were stuck there and halted weekend redemptions. Ethereum kept running and USDC dropped to 86 cents ([Federal Reserve, December 2025](https://www.federalreserve.gov/econres/notes/feds-notes/in-the-shadow-of-bank-run-lessons-from-the-silicon-valley-bank-failure-and-its-impact-on-stablecoins-20251217.html)). A dollar was still a dollar that Saturday. What traded at 86 cents was a private IOU for a dollar, and parity returned on Monday after the state guaranteed 100% of the bank's deposits. Visibility didn't create SVB's hole: it just kept anyone from hiding it until Monday and let prices absorb the risk without settlement stopping for a second. That's how the hierarchy of money works: what serves as money on one rung is credit to the rung above.

Katz is right that Bitcoin has a rigid base and failed as everyday money, even in El Salvador with state backing, where an NBER study found the median firm made zero sales in bitcoin. He's also right on the toughest macro objection: an entire economy priced in bitcoin would suffer badly in a generalized run. Still, defending Bitcoin doesn't mean putting wages, rents, and mortgages in bitcoin.

Judging it as a broken checking account misses the category. Bitcoin is the first digital bearer asset: direct ownership with zero counterparty risk and scarcity set by verifiable rules outside the state. Unlike Argentina's Convertibility, no Congress can repeal its rule on a Sunday night. It's true that an economy needs flexibility, and that elasticity can be built on top of a rigid base. It doesn't work the other way around: across monetary history, a lack of rigidity has caused far more trouble than a lack of elasticity. On top of that, its consensus is anchored in physical energy rather than capital parked with regulated custodians. You can't print, lobby, or subpoena kilowatt-hours. That physical friction is priceless under authoritarian regimes, and the [BIS itself (Working Paper 1265, 2025)](https://www.bis.org/publications/working-paper-1265-defiying-gravity-empirical-analysis-cross-border-bitcoin-ether-and-stablecoin-flows) finds a statistically significant link between expensive traditional remittances and small Bitcoin transfers.

To Katz, the rise of stablecoins proves crypto failed to replace state money and ended up riding on the dollar. Still, if the dollar rules, an economist should explain why a public infrastructure moving that same dollar outside banks is growing this fast.

Between January and October 2026, Ethereum's base layer alone processed 463 million stablecoin transfers worth $25.8 trillion gross (even stripping out arbitrage with the Visa and Allium method, organic annual growth ran around 50%, per [Ethereum Institutional](https://www.ethereuminstitutional.org/insights/state-of-the-ledger)). According to [RWA.xyz](https://app.rwa.xyz/), by late December 2026 more than $270 billion in stablecoins was circulating on-chain, and distributed, transferable tokenized traditional assets jumped over the year from $25.5 billion to over $41 billion, with more than $15 billion in tokenized U.S. Treasury funds from firms like BlackRock, Franklin Templeton, and Circle used as real-time collateral (and over $455 billion counting permissioned institutional ledgers). On December 18, 2026, [SWIFT itself announced](https://www.swift.com/payments/payment-innovation/blockchain-based-ledger) bank-to-bank pilots on a shared blockchain ledger. And on lending, while DeFi overcollateralization doesn't work for a small business without prior wealth, in wholesale funding between firms that already hold bonds and want quick liquidity, seeing collateral in real time is part of the product.

The BIS estimates two-thirds to three-quarters of dollar stablecoins sit outside the United States. The idea that independent central banks already solved discipline and elasticity holds for a handful of reserve currencies, but leaves out over a hundred currencies facing chronic inflation, capital controls, and financial censorship, Argentina included. Between rival countries the barrier is geopolitical: the 2022 freeze of roughly $300 billion in Russian reserves showed that even sovereign bonds carry counterparty risk. An open base layer works like TCP/IP: it connects participants under different laws without prior treaties and lets regulated banks, Treasury funds, or custodians with legal inheritance build on top. Still, don't romanticize it: Circle can freeze addresses, and in 2022 when Ethereum changed its consensus mechanism (The Merge), it announced it would back only the new chain. When a network forks, whoever holds the bonds in the bank also votes on which chain survives.

### Buying dollars at an exchange booth and competing on Ethereum

Katz's sharpest economic critique is that because block space is fixed, adding users pushes fees up instead of down, turning blockchains into an "absurd diseconomy of scale." Here he mixes network externalities, infrastructure economies of scale, and congestion of a scarce resource. A highway can jam at six in the evening and charge dynamic tolls without any economist concluding highways lack economies of scale. He also leaves out the integration savings of sharing one rail and the risk of getting locked into a closed corporate network like Visa or the DTCC once you've connected.

We saw this firsthand at LambdaClass building infrastructure with Gattaca for Proprietary Automated Market Makers (PropAMMs) on Ethereum. Picture a currency booth in Buenos Aires buying dollars at 1,400 pesos and selling at 1,402. News hits and the market jumps to 1,450 before you update the board: anyone who heard a second earlier buys you out at 1,402 and sticks you with the loss. Early automated markets on Ethereum, like Uniswap, lost money to arbitrageurs for that exact reason. A PropAMM updates its board on every block: market makers run private pricing models while executing and settling publicly on Ethereum.

To build our router from Buenos Aires we didn't have to start an exchange, negotiate with correspondent banks, or ask competitors for permission. On November 16, 2026, 167 days after its first trade, [it crossed $1 billion in volume](https://blog.lambdaclass.com/inside-the-propamm-routers-first-billion-dollars/) across over 82,000 swaps, and the eleven integrated PropAMMs topped $13 billion across all routes. Those eleven providers changed smart contracts several times: we updated our router, while the aggregators sending us 99.3% of flow didn't touch a single line.

On Sunday, November 8, 2026, [Kappa Lab measured](https://kappalab.io/insights/ethereum-prop-amms) the *spread* (the gap between buy and sell prices in basis points, where one point is 0.01%) on $100,000 ETH/USDC trades over one hour, before gas:

| Venue | Median spread (basis points) |
|---|---:|
| Binance (before fees) | 1.4 |
| Metric (PropAMM) | 1.6 |
| FermiSwap (PropAMM) | 4.1 |
| Binance VIP 9 (institutional tier with discount and fees) | 4.8 |
| Uniswap V3 | 30.4 |

One Sunday hour on a single pair doesn't prove permanent dominance, but it shows public non-custodial markets compete on quotes with the institutional tier of one of the world's deepest centralized exchanges, with [router properties formally verified](https://blog.lambdaclass.com/launching-multi-leg-swaps-with-formally-verified-guarantees/). It also exposed real concentration: three block builders (Titan, BuilderNet, and Quasar) processed 92% of our swaps, and from November 9 to 15 fallback to Uniswap ran 6.9% in their blocks versus 59% in everyone else's. That hands Katz a genuine point, since reordering trades costs users money. The difference is the cap on abuse and visibility: they can reorder or delay, not steal funds or change the contract rules, and anyone can audit that 92% in public.

### The technical trilemma has already shifted

When Katz compares Bitcoin's 7 transactions per second to credit cards' 1,500, he mixes layers doing different jobs. A card authorizes messages that settle later and allows chargebacks for months. Final dollar settlement runs on Fedwire, which averaged $4.83 trillion daily across 895,446 gross, irrevocable transfers in the third quarter of 2026. Security models differ too: Bitcoin pays for security with energy (with the open question of what happens once issuance fades and everything relies on fees), while Ethereum left Proof of Work in 2022 with The Merge, cut power use over 99%, and reaches economic finality in roughly thirteen minutes.

Katz's central technical mistake is claiming the trilemma among scalability, security, and decentralization is "virtually inescapable," citing the Coinbase glossary in December 2026.

The old bottleneck came from one engineering assumption, the same one behind the blocksize war: to keep security and decentralization, every node had to replay every transaction in every block. Bigger blocks drove up hardware costs and pushed out independent nodes. Succinct zero-knowledge cryptographic proofs (ZK) snap that link. Two properties matter here: *zero knowledge* hides private data, while **succinctness** makes verification cheap. A prover with heavy hardware runs a huge block and outputs a tiny proof guaranteeing every transaction obeyed the rules. Any node on a regular computer verifies it in milliseconds, almost no matter how many transactions were inside. If the prover cheats, the math fails and the block gets rejected.

On Ethereum that pairs with data availability sampling (**PeerDAS**), live since [Fusaka (December 3, 2025, EIP-7594)](https://ethereum.org/roadmap/fusaka/), verifying data from layer 2s (networks built on top of Ethereum to handle more transactions) is published by downloading only fragments, alongside virtual-machine validity proofs (**ZK-EVM**) still being worked on for optional base-layer use.[^3] The 2026 numbers already show that shift: 60 million gas blocks, over 25 million daily transactions counting layer 2s (over 2 million on layer 1), and a 90% drop in median mainnet fees from 35 cents to 3.5 cents. At LambdaClass we tested real mainnet blocks with [`ethrex-guest` on ZisK](https://blog.lambdaclass.com/ethrex-guest-pushing-the-limits-of-zkevm-performance/) on an NVIDIA RTX 5090: 95 of 99 blocks proved under 12 seconds, median 8.05 seconds, every proof verified.[^4]

Ethereum has to be judged by the same yardstick as Bitcoin. Hard problems remain in state growth, prover and sequencer concentration, and emergency keys on many rollups. PeerDAS also relies on KZG commitments over elliptic curves, the same math family under review since December, so post-quantum migration forces changes to core pieces of Ethereum too. And math stops at the chain's edge: you can verify in milliseconds that a contract obeyed its code, not that a bank holds the reserves it claims off-chain.

## Changing the rules without destroying them

The core of Katz's essay is his institutional trilemma: when an unforeseen shock like a cryptographic break hits, a network like Bitcoin can't keep decentralized governance, property protection, and speed of adaptation all at once. If it wants to move fast to save funds, it needs an authority able to decide. If it preserves decentralization, consensus arrives too late and property is left exposed.

For Bitcoin, today, that trilemma holds. What I contest is that it's a permanent law for every open network, and his setup leaves out two important things.

First: centralization isn't safe either. Property has two enemies, the outside attacker and whoever controls the rules. The same authority that rescues deposits on Sunday can rewrite them by decree on Monday. In February 2002, Argentina's [Decree 214/2002](https://www.argentina.gob.ar/normativa/nacional/decreto-214-2002-72017/actualizacion) converted dollar deposits at 1.40 pesos plus inflation indexing (CER) and bank debts at 1 peso, covering the gap with a Treasury bond. We also lived the other extreme before 2002, when the rigidity of Convertibility made absorbing recession and deficits far more painful. In a few months we tested both ends of the dilemma: a centralized system trades paralysis risk for capture and confiscation risk.

Second: changing rules isn't a single switch. Bitcoin has already weathered real emergencies: in March 2013 an accidental split (BIP-50, including a double-spend) closed in hours when a few mining *pools* coordinated and ate losses, and in September 2018 a critical bug allowing coins to be minted past the cap ([CVE-2018-17144](https://bitcoincore.org/en/2018/09/20/notice/)) was patched under closed disclosure before going public. Bitcoin has a fast lane, and it runs as an informal oligarchy. Post-quantum signatures add another snag by being tens of times larger than current ones, hitting the block-size cap and reviving the 2017 fight. Still, the practical rule is to separate voluntary technical upgrades from loss allocation: when a change takes money from nobody, agreement is far less explosive than deciding who loses their coins.

You can also design two-speed, modular institutions. On Saturday, March 11, 2023, during the Silicon Valley Bank run, MakerDAO (which backed a large share of DAI with USDC) took two hours to pass an emergency vote cutting its mandatory execution wait from 48 hours to 16, though that cut still had to wait out the existing 48-hour governance-attack guard. By Monday the 13th the state had already stepped in. Looking at it that way, Katz wins the point. What mattered happened on March 14: they added a narrow power to drop certain debt ceilings to zero immediately during a run without touching existing funds, and on April 5 they put 48 hours back for general changes. They learned to match speed to the blast radius of each move.

In protocols, modularizing means shrinking how many things the whole network has to vote on. On Bitcoin, signatures sit in global consensus and changing them takes everyone. On Ethereum, account abstraction lets a user's signature logic live in their own contract and migrate without a global fork, though validators and ordinary accounts still need coordination. Post-quantum work is already moving in both ecosystems: Bitcoin has formal proposals (BIP-360 and BIP-361) and prototypes tested in 2026, while Lean Ethereum is building hash-based signatures (free of elliptic curves) and at LambdaClass we tested [`ethlambda`](https://blog.lambdaclass.com/ethlambda-what-we-learned-running-a-1024-validator-devnet/) on a 32-node, 1,024-validator devnet with post-quantum aggregation.[^5]

Katz ends without risking a forecast: sudden death, slow agony, or holding off on the obituary. If we want a serious debate, we have to put something out there that can turn out wrong. Here's my public forecast:

> **By December 31, 2028, Bitcoin will have activated a consensus change on mainnet enabling a new post-quantum authorization scheme, with at least two public wallets from independent teams able to receive and spend funds under it. By that same date, the network will still not have activated a general rule invalidating the spending of old unmigrated coins. If either condition fails, I lose the bet.**

Hitting that would show Bitcoin can separate a voluntary technical upgrade from a fight over who loses their funds. The second half concedes to Katz that the clash over inactive coins will stay open, and he could accept the entire forecast without giving up his trilemma if a real crisis hit before people migrated.

## The missing half

Katz closes by saying Bitcoin tried to solve an institutional problem with technology and must now reinvent its institutions to solve a technical one. That opposition isn't real: every monetary institution runs on a technology of recording and verification, and Bitcoin never lacked governance (it changed its rules in 2012, 2017, and 2021). It chose a rigid constitution.

With his last sentence I agree completely. Money is too complex to leave solely to technologists, just as people said two centuries ago about bankers. Remember where London's banking plumbing came from: the *London Clearing House* started with clerks meeting up to swap checks so they wouldn't have to walk from bank to bank across the city. The exact same job the ICBC courier was doing in Manhattan two and a half centuries later.

The other half is missing. The infrastructure money runs on today is also too complex to leave solely to economists. If you design a protocol without knowing the history of bank runs, you end up repeating crises from a century and a half ago. If you judge these networks without looking at how they work today, you're arguing with a system that has already moved on.

In Argentina we learned what it costs when someone can rewrite the rules of our savings over a weekend. December forces us to think about what it costs when nobody can rewrite them when it matters. The question is deciding, before the next crisis, which rules we want easy to change, which hard, and whom we're willing to trust with that call.

---

[^1]: Bitcoin's digital signature scheme uses the `secp256k1` elliptic curve with ECDSA (and Schnorr since Taproot in 2021).
[^2]: To clear up the misleading label "smart contracts": an Ethereum smart contract doesn't try to foresee every future state of a legal relationship, but expresses one narrow, verifiable part of an operation in software to combine with off-chain legal agreements.
[^3]: Including EIP-8025 for optional execution-proof validation, while the Glamsterdam upgrade has been running on the Hoodi testnet since December 15, 2026 targeting 200 million gas blocks.
[^4]: Measured across 99 real mainnet blocks on an NVIDIA RTX 5090, excluding one-time initialization and downstream verification: 8.05 seconds median, 11.48 seconds at the 90th percentile, and 14.30 seconds maximum.
[^5]: Within Lean Ethereum, researchers are developing hash-based signatures such as `leanXMSS` and proving environments such as `leanVM`.
