+++
title = "A USB Stick in Manhattan and the Rules of Money"
slug = "a-usb-stick-in-manhattan-and-the-rules-of-money"
date = 2026-12-22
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

He didn't work for a small broker. He worked for the U.S. arm of the Industrial and Commercial Bank of China (ICBC), the world's largest bank by assets. Ransomware (malware that locks computers until someone pays) had knocked its systems offline, and other banks had cut their links so the infection wouldn't spread ([Bloomberg](https://news.bloomberglaw.com/banking-law/worlds-biggest-bank-forced-to-trade-via-usb-stick-after-hack)).

It could have been the briefcase from *Pulp Fiction* crossing town, except instead of glowing when you open it, it held files for settling Treasuries.

<!-- more -->

![Screenshot of Bloomberg's November 10, 2023 exclusive headline, "World's Biggest Bank Has to Trade Via USB Stick After Hack," with a Bloomberg Surveillance video player covering the ICBC cyberattack.](/images/photos/icbc-bloomberg-usb-2023.webp)

*Bloomberg's exclusive headline after the ICBC ransomware attack, November 2023.*

In U.S. Treasuries, Bank of New York Mellon (BNY Mellon) acts as the central settlement bank where trades actually close, while ICBC clears for funds and big clients. Once its systems went dark, it couldn't send electronic instructions and agreed trades got stuck. According to Reuters, that clog left the unit temporarily owing BNY Mellon $9 billion, far more than its own capital. Beijing had to wire emergency cash while both banks worked through the backlog by hand. The mess lasted months: in December 2024, the [SEC formally censured ICBC Financial Services](https://www.sec.gov/files/litigation/admin/2024/34-101794.pdf), without a fine, for nearly four months of incomplete books, inaccurate calculations, and missing confirmations.

One intermediary going offline produced a $9 billion debt in hours and months of broken bookkeeping. In traditional finance every institution keeps its own closed ledger. When one piece breaks, nobody knows right away who owes what to whom without comparing books by hand across separate firms.

## The Eurodollar system

That opacity isn't a side flaw of modern money: it's how the dollar actually works across the world. Despite its name, a **Eurodollar** has nothing to do with the European currency. It is simply a dollar created and recorded on the books of a bank outside the United States (in London, Tokyo, Zurich, or Singapore) to finance trade and investment between countries without physical cash or any involvement from the Federal Reserve. When a Japanese company buys furniture from a Swedish supplier and pays in dollars, not a single bill leaves Washington: one bank subtracts a number on its ledger and another adds it on its own. For decades global commerce has run on that network, which has four core features that rarely make it into textbooks:

**1. A private, closed ledger, not central-bank money.** The global dollar is ledger money: bank entries stitched across thousands of private books. Its wholesale plumbing rests on a de facto cartel of roughly twenty-five global dealer banks. Much of that flow moves through FX swaps, which work in practice like dollar loans backed by another currency (I lend you dollars today, you hand me yen or euros as security, and at maturity we swap them back). The top five banks hold about a third of those positions and the top twenty-five over 80%. Roughly $4 trillion a day clears through CLS, the private clearinghouse where big banks net foreign-exchange trades. In December 2022, the [Bank for International Settlements (BIS)](https://www.bis.org/publications/qr-202212/dollar-debt-fx-swaps-and-forwards-huge-missing-and-growing) documented more than $80 trillion in off-balance-sheet dollar payment obligations sitting inside these currency contracts (real debt missing from the main balance sheet and visible at best in footnotes), larger than U.S. Treasury bills, repo, and commercial paper combined. We already live on a distributed ledger, just a closed and opaque one.

**2. It mixes creating money with lending it.** A textbook bank gathers savings and carefully picks which businesses to lend to. Inside the Eurodollar system, the same desks allocating credit also created the ledger dollars they lent out. Before 2007 that combination broke underwriting discipline, fueling unpayable subprime mortgages, risky offshore dollar bonds, and asset bubbles. Since August 2007, once those big banks realized the risk they had piled up and cut back how much they were willing to lend, the pendulum jammed on the other side. Instead of flexible credit tracking the economy, the world got a chronic dollar shortage punctuated by recurring freezes (1997-98, 2007-08, 2011, 2013-14, 2018-19, March 2020, and 2022-23), whenever dealers stop rolling over short-term loans and global credit locks up.

**3. Collateral is its Achilles' heel.** Vetting companies one by one across the planet is too slow to move trillions a day. To scale, banks replaced slow credit analysis with standardized collateral in repos (very short-term wholesale loans backed by bonds) and FX swaps. While the cycle rises, opacity keeps liquidity moving because nobody inspects what sits underneath. The catch is that the global economy needs more safe, easily sold bonds than governments issue, so every boom pulls more fragile collateral into the pool. The moment doubt hits what that collateral is worth, nobody wants to lend dollars against it, everyone rushes into U.S. Treasury bills (the safest short-term government debt), and funding dries up overnight.

**4. The Federal Reserve neither controls it nor sees it.** Because these entries live outside the United States, the Fed has no direct visibility or simple lever over how much offshore desks lend or pull back. In 2008, while the Eurodollar system was collapsing into the worst downturn since the 1930s, the Fed's own *Beige Book* (its periodic survey of real-world economic conditions) used the word "recession" only five times all year. As the BIS itself warns, when a funding squeeze hits, central banks end up "setting policy in a fog."

The real question is how much of that uncertainty we can cut down without giving up elasticity. In his critique of Bitcoin, Sebastián Katz starts from two classic traits of good money (discipline and elasticity) and adds ledger integrity, property protection, and adaptability in his conclusion. What still needs to be put plainly on the table is **the cost of independently verifying** that the rules are being kept. Trusted third parties are security holes: shrinking the places where an intermediary can fail or change the rules changes how institutional power is shared. Worth being exact about what that verification solves and what it leaves out:

| What can be verified on-chain | What remains unresolved |
|---|---|
| Monetary issuance | Future purchasing power |
| Execution of a transaction | Legitimacy of whoever authorized it |
| Loan collateral | Overall solvency of the borrower |
| Protocol compliance | Legitimacy of the rules themselves |

In Manhattan, there was a legitimate instruction the system couldn't process. Sebastián Katz's question is even harder: what happens when the system smoothly processes a completely valid instruction that the owner of the money never authorized?

## What Katz argues

Director of the undergraduate Economics program at the University of Buenos Aires (UBA), Katz knows his monetary history and avoids standard crypto clichés. In the last third of his essay he raises an excellent institutional question that much of the industry dodged for fifteen years. At the same time, on several economic and technical points about Bitcoin and Ethereum, the data tells a different story.

His essay makes two separate arguments.

The first goes after Bitcoin as money and technology. He argues that money has value because it cuts transaction costs rather than because it's scarce. He adds that the 21 million cap blocks elasticity, that the classic trilemma between security, scalability, and decentralization is "virtually inescapable," and that rising fees create an "absurd diseconomy of scale." To him, stablecoins (tokens pegged one to one to the dollar) and decentralized finance (DeFi, financial apps on public code with no bank in the middle) show that crypto either leans on state money or slides back to heavily overcollateralized credit.

The second is far stronger and still stands even if the first falls. It challenges Bitcoin as a property-rights system under technological shocks. Pointing to the December 2026 warnings on AI and cryptography, he notes that a ledger can stay intact while broken digital signatures let someone move another person's money in a valid-looking transaction. That sets up a tension between decentralized governance, property protection, and speed of adaptation, leaving three questions: who decides what went unwritten, what happens to coins that don't migrate (including the million attributed to Satoshi), and whether freezing them before or after a theft would be legitimate.

My reply doesn't defend Bitcoin with Ethereum's arguments as if they were the same thing. It rests on three ideas. **The cost of independently verifying the rules shapes who can abuse a monetary institution and how long it takes to notice. Modern cryptography has moved several technical limits Katz treats as fixed. And on top of an open base you can build intermediaries under different legal systems, while building a global base on top of national institutions only goes as far as countries can agree.** I'll start with December and property rights, move through money, the dollar on open rails, shared infrastructure, and cryptographic verification, and end back at Katz's core problem: how to change the rules without destroying them.

## December 2026: whose coins are they?

On December 2, 2026, the White House, the NSA, and CISA (the U.S. cybersecurity agency) issued a [joint statement](https://www.whitehouse.gov/wp-content/uploads/2026/12/Encryption-Statement.pdf) urging a faster move to post-quantum cryptography, a generation of algorithms designed to resist quantum computers and new mathematical attacks. The notice followed findings from frontier models at OpenAI and Anthropic, while clarifying there was no immediate or widespread threat. On December 5, [both companies confirmed](https://openai.com/index/joint-statement-recent-advances-cryptography/) classical mathematical weaknesses in conventional systems, said NIST's post-quantum standards remain intact, and moved their own internal switchover up to the first half of 2027.

Neither document names Bitcoin, but its signatures use the conventional public-key cryptography now under review.[^1] It works with two keys: you share the public key to receive funds and let anyone check your signature, and you keep the private key secret because it's the only thing that authorizes spending. If someone derives your private key from your public key, they can spend your money with a transaction the network sees as completely valid.

Between December 2 and December 5, Bitcoin fell 26.9%. Of the 43,079 bitcoins (about $2 billion) moved from wallets untouched for seven years or more, only 9.7% went to exchanges and roughly 88% moved to unidentified addresses. As Katz admits, a public chain shows destinations, not intentions.

The episode does expose a serious weakness: asymmetric disclosure. OpenAI and Anthropic went to the U.S. government first, held back technical details, and accelerated their own migrations. When a critical finding stays under state and corporate secrecy, open protocols work in the dark while insiders have already started moving.

Still, the quiet reaction in bank stocks proves neither technical strength nor speed. As Katz himself allows, it may reflect simple complacency alongside expectations of state bailouts and legal recourse. Having a central authority doesn't mean fast migration either. [Project Leap by the BIS](https://www.bis.org/publications/project-leap-phase-2-quantum-proofing-payment-systems), with European central banks and SWIFT, documented in December 2025 how hard it is to coordinate a post-quantum transition across banks and vendors. The Bank of England repeated the warning in 2026, and retiring the old SHA-1 algorithm took over a decade.

Closed systems that encrypt secrets also face *harvest now, decrypt later* attacks: anything intercepted today stays exposed forever. Bitcoin and Ethereum's base layer don't encrypt secrets (privacy networks like Zcash and Monero do), but they carry millions of public keys already visible on-chain. A [May 2025 report by Chaincode Labs](https://chaincode.com/bitcoin-post-quantum.pdf) estimated that 20% to 50% of circulating bitcoins (4 to 10 million) sit in legacy addresses, Taproot outputs, or reused addresses with exposed public keys, just like every ordinary Ethereum account that has ever signed a transaction. Banks' real edge isn't migrating fast. It's tying accounts to legal identities, assigning liability, tapping state liquidity, and compensating victims after the damage.

**Who holds the residual rights of control?** In economics, incomplete-contracts theory starts from a basic fact: no agreement can foresee every future, so what matters is who decides whatever went unwritten. That logic fits Bitcoin and Ethereum squarely, since nobody wrote their rules with 2026 cryptography in mind.[^2]

On a public network there's no single owner, and nodes (the independent computers checking that every block obeys the rules) don't run things alone either. My node can reject a new rule I dislike, but it can't make you accept payment in the bitcoins of my chain. The economic value lives in the coordinated network with its liquidity and gateways. Effective power is divided among six actors:

| Actor | Effective power |
|---|---|
| Developers | Propose changes and maintain the software |
| Node operators | Reject blocks that violate their rules |
| Miners and validators | Produce blocks and sustain the network |
| Exchanges, custodians, and ETF sponsors | Shape liquidity, access, and which chain keeps the ticker |
| Stablecoin issuers | Choose which chain their reserves back |
| Users and holders | Adopt, sell, or exit to another version |

Look at the fourth row. One of the most successful ways to bring an asset designed to avoid custodians to traditional investors, BlackRock's IBIT ETF, hands it to a custodian that decides which fork counts as "Bitcoin" for its fund. None of this matches the caricature that code replaces institutions: Bitcoin's monetary policy and security are a social contract built around a verifiable ledger.

The 2015 to 2017 blocksize war shows that veto in action. On the surface people fought over bigger blocks for more payments, while underneath it was a constitutional fight over who sets the rules. In May 2017, 58 firms claiming over 83% of mining power signed the New York Agreement to double the block size via SegWit2x. Bitcoin Cash split off in August, and SegWit2x collapsed in November after developers and node operators threatened to reject non-compliant blocks, convinced that keeping full nodes cheap to run on an ordinary computer is the main defense against corporate or state capture. The lesson has a clear boundary: verification cost is political power, but nodes hold a veto, not sole sovereignty.

Ethereum gives the essential counterexample. In 2016, after The DAO hack (a collective fund programmed on Ethereum), the community approved an extraordinary balance change that moved stolen funds into a recovery contract. The price was a permanent split, Ethereum Classic, and the end of any promise of absolute immutability.

**What should happen to unmigrated coins, and what happens after a theft?** Katz is right to separate ledger integrity from rightful ownership. Not touching your keys since 2011 doesn't make your bitcoins abandoned property.

Before an attack there are four paths for vulnerable addresses, each putting losses on someone else. Leave the rules alone and accept that an attacker steals those coins and crashes everyone's price. Freeze old addresses past a deadline, expropriating rightful owners who didn't migrate. Rate-limit how fast vulnerable addresses can spend to soften the blow. Or allow later recovery via cryptographic proofs over the original seed phrase (the secret words modern wallets use), which leaves out 2009 addresses and any created before that standard.

If the threat hit tomorrow without a pre-agreed emergency plan, on Bitcoin I'd oppose forcibly freezing third-party coins, including Satoshi's. At most I'd debate rate-limiting how fast vulnerable addresses can spend. The principle separating the two is clean, even if it doesn't erase the distributive fight: rate-limiting adds a delay to protect everyone else without permanently expropriating the rightful owner, whereas freezing does expropriate. That stance comes with an explicit price: in that scenario, some owners would lose their savings.

Katz also asks what happens *after* a theft, once coins have already changed hands. Suppose Satoshi's bitcoins move tomorrow with strong evidence of a cryptographic break. Would you fork the network to freeze or return them? If the attacker already sold part of those coins on exchanges or open markets to good-faith buyers, reversing trades punishes buyers who obeyed every rule. Worse, it requires appointing an arbiter able to tell the real owner from the attacker using off-chain evidence. On Bitcoin that power doesn't exist without bringing back the discretionary judge the network was built to avoid. Even after a theft, my answer on Bitcoin is not to reverse history.

And I owe the matching answer for Ethereum. Ethereum already has a [post-quantum emergency plan](https://ethresear.ch/t/how-to-hard-fork-to-save-most-users-funds-in-a-quantum-emergency/18901) drafted in March 2024 that starts by freezing exposed ordinary accounts so owners can recover funds using zero-knowledge proofs over their seed phrases. On Ethereum that path is more viable than on Bitcoin given its coordination culture and widespread use of standard seed phrases, though it isn't free either: it reopens exceptional balance interventions and strands older non-seed accounts. Bitcoin and Ethereum answering differently isn't a contradiction. They sell different guarantees.

Here I concede Katz's strongest point. In places like New York, unclaimed bank balances move into public custody where owners or heirs can claim them with no deadline. Traditional law establishes ownership and inheritance apart from a technical key. Matching that without reinstalling a central authority remains an open problem for Bitcoin.

## The Saturday a dollar traded for 86 cents

Those limits on inheritance and property are real, but they don't end the discussion. To see why these networks keep growing, you have to separate the currency from the rail it rides on.

Look at Saturday, March 11, 2023. The day before, Silicon Valley Bank had failed, fourteen days after a clean external audit while the Federal Reserve had thirty-one unresolved supervisory findings and unrealized bond losses sat in its balance-sheet footnotes. Circle, issuer of the USDC stablecoin, announced that $3.3 billion of its reserves (about 8%) were trapped in that bank and halted redemptions for the weekend. Ethereum kept running and decentralized markets kept pricing trades. At peak panic, USDC dropped to 86 cents ([Federal Reserve, December 2025](https://www.federalreserve.gov/econres/notes/feds-notes/in-the-shadow-of-bank-run-lessons-from-the-silicon-valley-bank-failure-and-its-impact-on-stablecoins-20251217.html)).

A dollar was still a dollar that Saturday. What traded at 86 cents was a private IOU for a dollar. Parity came back on Monday after U.S. authorities guaranteed 100% of Silicon Valley Bank's deposits on Sunday (above the $250,000 cap) and the Fed opened an emergency lending window. The rescue came from the state.

That episode shows both sides of transparency: visible reserves and continuous trading turned doubt over 8% of backing into a 14-cent drop within hours. Yet visibility didn't create Silicon Valley Bank's hole, it only stopped anyone from hiding it until Monday, letting prices absorb the risk while settlement never stopped for a second.

That is how the hierarchy of money works: what works as money on one rung is credit to the rung above. Issuing promises eventually forces settlement in the higher asset. In calm weather, a deposit, a dollar bill, and a USDC look identical. In a crisis, the pyramid shows through.

Why that pyramid centralized so heavily has a concrete historical cause. When the telegraph made messages instantaneous in the nineteenth century while moving physical gold still took days or weeks by ship or train, the system had to stack paper IOUs on top of big banks and clearinghouses. Much of modern banking responds to that old limit: you couldn't settle the base asset at the speed of light. Once a protocol settles at Internet speed, the line shifts between intermediaries we still need and patches we inherited.

Katz is right that Bitcoin has a rigid base and failed as a unit of account and everyday payment rail, even in El Salvador with state backing, where an NBER study found the median firm made zero sales in bitcoin. And I'll concede the toughest macro point too: an entire economy denominated in bitcoin would suffer badly in a generalized run. Full-reserve or fractional-reserve banks can sit on top of Bitcoin (an idea already discussed on its earliest forums in 2010), restoring credit elasticity while leaving open who supplies base liquidity if everyone cashes out at once. Defending Bitcoin doesn't require arguing that wages, rents, and mortgages should be priced in it.

Judging it as a broken checking account mistakes the category. It's more accurate to treat it as synthetic commodity money: it has no physical non-monetary use like gold, but its scarcity comes from verifiable rules rather than an issuer's discretion. That separates who controls supply from what rule is optimal. And it works as the first digital bearer asset: direct ownership with zero counterparty risk, unlike a deposit or USDC that is always someone else's liability. That design returns to an old monetary-theory debate, fixed rules versus discretion, pushed to the extreme of replacing central-bank judgment with an automated rule and offering currency competition: states respect monetary discipline when citizens have an exit. Unlike Argentina's Convertibility, no Congress can repeal Bitcoin's rule on a Sunday night. It's true that an economy needs flexibility, and that elasticity can be built on top of a rigid base. It doesn't work the other way around: across monetary history, a lack of rigidity has been far more problematic than a lack of elasticity.

Even accepting that money has value only for the services it delivers, Katz's argument comes up short. Self-custody, permissionless cross-border transfers, and independent supply verification are real economic services. The [BIS itself (Working Paper 1265, 2025)](https://www.bis.org/publications/working-paper-1265-defiying-gravity-empirical-analysis-cross-border-bitcoin-ether-and-stablecoin-flows) finds a statistically significant link between expensive traditional remittances and small cross-border Bitcoin transfers.

Measured against what Satoshi Nakamoto wrote between 2008 and 2010, Bitcoin lost on the original whitepaper's everyday micropayments, home-PC mining, and open programmability, which the community shut down to keep full nodes cheap and Ethereum inherited. Yet it won what looked impossible in 2008: for nearly eighteen years it held an issuance schedule no central bank can dilute without a central operator in a hostile environment, creating something as scarce as gold that travels over the Internet without asking permission.

Two other monetary critiques from Katz need tightening. First, nineteenth-century free banking meant competing banks issuing notes convertible into the same base money. Today's match is dollar-backed stablecoins, not thousands of tokens that aren't convertible into each other: launching a new coin doesn't change Bitcoin's supply any more than the bolívar changes the discipline of the dollar. Second, the BIS is right to fault DeFi overcollateralization (around 150% in volatile assets versus roughly 2% haircuts on Treasury repos) when talking about consumer or business loans for borrowers without prior wealth, on top of billions stolen in hacks. Its reach changes in wholesale funding between firms that already hold assets and need quick liquidity, a segment moving trillions daily in classic repo markets as *Stigum's Money Market* shows. There, seeing collateral in real time is part of the product.

In November 2022, after centralized exchange FTX collapsed on November 11, customers waited weeks to find out what happened to their money. That same month, on November 22, anyone could watch live on Aave (an open lending protocol on Ethereum) as a CRV liquidation left $1.6 million in bad debt, risky markets got frozen, and users debated covering the hole on its public forum. Reading shared ledgers enables automated *embedded supervision* in place of late manual filings. DeFi doesn't replace small-business loans, but it competes in settlement, verifiable custody, and collateral transparency.

## The dollar already travels on open rails

If the dollar still rules, an economist should ask why a public rail moving that same dollar outside banks is growing this fast. Where firms spend millions to save fractions of a basis point, growth like that needs an economic explanation.

Between January and October 2026, Ethereum's base layer alone processed 463 million stablecoin transfers worth $25.8 trillion gross (+61% year over year in value and 2.5 times more transfers, per [Ethereum Institutional](https://www.ethereuminstitutional.org/insights/state-of-the-ledger)). Don't overstate the headline: a $55,000 average includes heavy automated arbitrage and the annual pace equals roughly six days of Fedwire. Even stripping out noise with the Visa and Allium method still leaves about 50% organic annual growth. And on December 18, 2026, [SWIFT itself announced](https://www.swift.com/payments/payment-innovation/blockchain-based-ledger) bank-to-bank pilots on a shared blockchain ledger using tokenized deposits (digital representations of bank deposits). Once SWIFT tests that architecture, the debate moves to who governs the ledger and who can connect.

The BIS documents the demand behind that surge. Its 184-country study found stablecoins growing on expensive remittances and transactional demand in emerging markets, bypassing distance and capital controls, and a December 2026 BIS report estimates two-thirds to three-quarters of dollar stablecoins sit outside the United States. The notion that independent central banks already balanced discipline and elasticity describes a handful of reserve currencies, but leaves out over a hundred currencies facing chronic inflation, deficit-financed money printing, capital controls, and authoritarian regimes where financial censorship resistance is a daily necessity, Argentina included. Outside the G7, looking for rails your own government can't dilute is self-defense.

That map explains Washington's turn with the July 2025 [GENIUS Act](https://www.govinfo.gov/content/pkg/PLAW-119publ27/html/PLAW-119publ27.htm), whose banking rules take effect on January 18, 2027. The U.S. Treasury pitched it as an Internet-native rail reinforcing the dollar and debt demand, mandating one-to-one backing in safe liquid assets (cash, Treasury bills, and certain deposits and repos). On geopolitics that makes sense, though on fiscal arithmetic I'm skeptical: if an American sells T-bills to buy USDC and Circle buys those same bills, only the holder changes. What really advances is global dollarization when millions in Argentina, Nigeria, or Turkey swap out of local money as access gets cheaper, opening a real money-laundering and sanctions front no open network solves alone.

Sharing infrastructure inside one country doesn't need decentralization: Brazil reached 67% of adults in just over a year with Pix, and friendly allies run CLS or TARGET smoothly. The limit hits at the border. Brazil's central bank can force Brazilian banks to connect and settle disputes, while between rival powers nobody holds that authority. The 2022 freeze of roughly $300 billion in Russian central-bank reserves proved that even sovereign bonds carry geopolitical counterparty risk. **mBridge** (China, the UAE, Thailand, and Hong Kong), which the BIS left in 2024 amid sanctions worries, shows how quickly a state rail gets caught in geopolitics. What's missing between rivals is credible neutrality: a design where anyone can check that the rules neither favor nor punish a specific player.

Everything Katz wants (supervised banks, legal identity, inheritance, and credit based on vetting borrowers) can be built on top of Bitcoin and Ethereum, as is already happening with regulated stablecoins, tokenized Treasury funds, and custodians handling estate transfers. If institutions still sit on top, open base layers remain indispensable for the same reason TCP/IP does: they link participants under different laws without prior treaties, make on-chain flows auditable, let newcomers compete without permission, and let users choose between self-custody or a regulated layer with inheritance and insurance.

Look at a routine swap on Ethereum today: someone in Nigeria trades a U.S.-issued digital dollar against liquidity from a market maker in Singapore, routed by software written in Buenos Aires, on a network validated across dozens of countries. The rail tries to stay neutral, while the asset isn't. Circle can freeze addresses, and in August 2022 before The Merge (Ethereum's shift to proof of stake, using locked capital instead of electricity), it announced it would back only the new chain. If Ethereum forks, USDC balances double while the T-bills in the bank stay singular, so the issuer picks which chain has value. That exposes the divide between individual exit and collective exit: one user can withdraw bitcoin from a custodian or switch issuers without rebuilding the rail, but ten million people rushing out at once during a crisis run into hard limits of capacity, liquidity, and coordination. When the emergency hits, whoever backs the dollars gets a vote on which chain survives.

## Buying dollars at an exchange booth and competing on Ethereum

That leaves Katz's sharpest economic critique: that rising fees turn blockchains into an "absurd diseconomy of scale." Here he mixes three distinct things: network externalities (a system gets more useful as more people join), infrastructure economies of scale, and congestion of a scarce resource. A highway can jam at six in the evening and charge dynamic tolls without any economist deciding highways lack economies of scale.

Also missing are the economies of scope from sharing one rail for payments, credit, and trading, plus *hold-up* risk (being trapped after sinking costs you can't recover). In closed corporate networks like Visa or the DTCC (the clearinghouse settling nearly all U.S. stock trades), the firm spreads huge costs, but controls the gate and can hike fees or alter terms once you've integrated. There's no reason to romanticize open networks either: open protocols like HTTP still ended up topped by Google, Apple, and Meta, and something similar is happening on Ethereum with wallets, issuers, and block builders (the specialists who assemble and order each block). What an open protocol changes is how many actors can shut you out, and your ability to see where they still hold that power.

We saw this firsthand at LambdaClass building infrastructure with Gattaca for Proprietary Automated Market Makers (PropAMMs) on Ethereum.

Picture a currency booth in Buenos Aires buying dollars at 1,400 pesos and selling at 1,402. News hits and the price jumps to 1,450 before you update the board: anyone who heard a second earlier buys you out at 1,402 and sticks you with the loss. Early automated markets on Ethereum, like Uniswap, bled steadily to arbitrageurs with fresher prices for that exact reason. A PropAMM is a booth that updates its board on every block: market makers run private pricing and inventory models while executing and settling publicly on Ethereum.

To build our router from Buenos Aires we didn't have to start an exchange, sign deals with correspondent banks, or ask competitors for permission. Every hour of engineering went into pricing and execution.

On November 16, 2026, 167 days after its first trade, [the router crossed $1 billion in volume](https://blog.lambdaclass.com/inside-the-propamm-routers-first-billion-dollars/) across over 82,000 swaps, and the eleven integrated PropAMMs topped $13 billion across all routes. For an economist, the key number is the drop in integration costs. Those eleven providers ran nineteen distinct smart contracts, and five swapped contracts at least once. Every change meant updating our router, while the aggregators sending us flow (99.3% of trades) didn't touch a single line. If firms exist partly to save transaction costs, here shared infrastructure saves them.

On Sunday, November 8, 2026, [Kappa Lab measured](https://kappalab.io/insights/ethereum-prop-amms) the *spread* (the gap between buy and sell prices in basis points, where one point is 0.01%) on $100,000 ETH/USDC trades over one hour (12:45 to 13:45 UTC), before gas, the network's compute fee:

| Venue | Median spread (basis points) |
|---|---:|
| Binance (before fees) | 1.4 |
| Metric (PropAMM) | 1.6 |
| FermiSwap (PropAMM) | 4.1 |
| Binance VIP 9 (institutional tier with discount and fees) | 4.8 |
| Uniswap V3 | 30.4 |

One Sunday hour on a single pair, without gas and across venues with different fee setups, proves neither permanent dominance nor economies of scale on its own. It does show that, under those conditions, markets on a public blockchain compete on quotes with the institutional tier of one of the world's deepest centralized exchanges. Users never give up custody, and [specific properties of the router were formally verified](https://blog.lambdaclass.com/launching-multi-leg-swaps-with-formally-verified-guarantees/), meaning proved mathematically under stated assumptions.

The experience also exposed real concentration. Our report showed three block builders (Titan, BuilderNet, and Quasar) processed 92% of the router's swaps, and from November 9 to 15 fallback to Uniswap ran 6.9% in their blocks versus 59% in everyone else's. That affects execution quality and hands Katz a genuine point, since reordering trades can cost users money. The institutional difference lies in the cap on abuse and in visibility: those builders can reorder or delay, not steal funds or rewrite the contract, and anyone can audit that 92% in public, unlike payment for order flow in traditional markets.

## What changed in the trilemma

When Katz stacks Bitcoin's 7 transactions per second against credit cards' 1,500, he compares layers doing different jobs.

A card approves messages that banks net out later and allows fraud or dispute chargebacks for months. Final dollar settlement runs on Fedwire, which averaged $4.83 trillion daily across 895,446 gross, irrevocable transfers in the third quarter of 2026. Above its own base, Bitcoin tries to scale through tools like the Lightning Network, where two parties swap instant off-chain payments and either side can unilaterally close the channel by settling the latest signed state on layer 1. It isn't a custodial bridge, though it demands locked liquidity and channel monitoring. Nor should we blend ledger finality, legal irrevocability, and after-the-fact restitution: a chargeback isn't a block reorg, and Ethereum has had economic finality in roughly thirteen minutes since 2022 because reversing a finalized block destroys a third of staked collateral.

On energy and fees we have to separate both networks and their security models. On Bitcoin, miners order blocks while nodes check rules, and power buys a security budget rather than the marginal cost of each payment. Two hard long-term economic problems stay open: recurring security spending must scale with the value worth attacking, and once block issuance fades, fees have to carry everything. Bitcoin's best reply imagines a high-value-density decentralized Fedwire where batched settlements pay high dollar fees that stay tiny relative to the sum moved. That remains an open hypothesis. Fees track block space rather than transfer size, the model hasn't been tested by long bear markets, and steep base fees can push small holders into custodians, concentrating effective ownership.

Ethereum chose another model. It left Proof of Work in 2022 with The Merge, cut power use over 99%, and funds security by pairing validator issuance with demand across layer 1 and layer 2s, letting it cheer low user fees without starving security. Those are two distinct institutional bets. Ethereum aims to evolve as a programmable financial computer. Bitcoin bets on minimalism and ossification: no foundation, no active founder to lean on, and consensus anchored in physical energy rather than capital parked with regulated custodians. You can't print, lobby, or subpoena kilowatt-hours. That physical friction gives Proof of Work an outside anchor that is especially valuable under authoritarian regimes. That doesn't erase mining-pool concentration (as the New York Agreement and BIP-50 showed), but it makes changing rules via legal or corporate pressure much harder. In a world of chronic fiscal deficits where political anchors bend, that predictability is its product.

Now we hit Katz's central technical mistake: calling that trilemma "virtually inescapable" on the strength of the Coinbase glossary in December 2026.

That trilemma was never a natural law. As early as 2021, researchers separated the limits of simple architectures from more sophisticated designs. The old trade-off came from one engineering assumption (the same one behind the blocksize war): to keep security and decentralization, every node had to replay every transaction in every block. Making blocks bigger drove up hardware costs, pushed out independent nodes, and centralized the chain.

Succinct zero-knowledge cryptographic proofs (ZK) snap that link. Two properties need separating here: *zero knowledge* hides private data, while **succinctness** makes verification cheap. Imagine if auditing a bank required every depositor to redo all of the bank's math for the day. With a succinct proof, one prover with heavy hardware runs a huge block and outputs a tiny proof guaranteeing every transaction followed the rules. Any node on a regular computer checks it in milliseconds, almost no matter how many transactions were inside. If the prover cheats, the math fails and the block gets tossed. Execution can concentrate in a few hands without taking anyone's ability to verify away.

On Ethereum that pairs with data availability sampling (**PeerDAS**), live since [Fusaka (December 3, 2025, EIP-7594)](https://ethereum.org/roadmap/fusaka/), letting nodes verify layer-2 data (*blobs*) was published by downloading only fragments. PeerDAS handles data availability and virtual-machine validity proofs (**ZK-EVM**) handle execution, with proposals still in progress to bring them optionally to the base layer.[^3] Together they power layer 2s and rollups, which execute off the main chain and post data and proofs to Ethereum to inherit its security. On Bitcoin, which keeps its base design by choice, the classic trade-off still holds.

By early 2026, months before Katz's essay, PeerDAS and ZK-EVM gains had already pulled the trilemma out of pure theory, though hardening the base layer with proofs will take years. The 2026 numbers show the frontier moving: 60 million gas blocks, over 25 million daily transactions from January to October counting layer 2s (over 2 million daily on layer 1), and a 90% drop in median mainnet fees from 35 cents to 3.5 cents. At LambdaClass we benchmarked proof generation on real mainnet blocks using [`ethrex-guest` on ZisK](https://blog.lambdaclass.com/ethrex-guest-pushing-the-limits-of-zkevm-performance/) on an NVIDIA RTX 5090: 95 of 99 blocks proved under 12 seconds, median 8.05 seconds, every proof verified.[^4]

Ethereum has to be judged by the same yardstick as Bitcoin: today's results aren't roadmap promises. Tough issues remain in state growth, prover, builder, and sequencer concentration, and emergency keys on many rollups (separate from custodial bridges like Ronin or Wormhole). PeerDAS also relies on KZG commitments over elliptic curves, the very math family December called into question, so post-quantum migration forces changes to core pieces of Ethereum too. And math stops at the chain's edge: you can verify in milliseconds that a contract obeyed its code, not that a bank holds the reserves it claims or that a borrower is solvent off-chain.

## Changing the rules without destroying them

Here is the core of Katz's essay: his institutional trilemma.

Just as succinct proofs shifted the technical frontier by splitting execution from verification, the question for Katz is whether governance design can move a similar frontier. Here Katz writes carefully and conditionally: when consensus takes longer than a threat allows, decentralized governance can hurt property rights. For Bitcoin, today, that trilemma holds. What I contest is that it's a permanent law for every open network, and his setup skips two crucial variables.

First: every rule change creates winners and losers. Property faces two enemies: the outside attacker and whoever controls the rules. The same authority that rescues deposits over a weekend can rewrite them by decree. In February 2002, Argentina's [Decree 214/2002](https://www.argentina.gob.ar/normativa/nacional/decreto-214-2002-72017/actualizacion) converted dollar deposits at 1.40 pesos plus inflation indexing (CER) and bank debts at 1 peso, covering the gap with a Treasury bond. Those decrees rewrote private contracts overnight and picked who paid the bill. Anyone who lived through that knows what hard-to-change rules are worth.

We also know the other extreme. Before 2002, the rigidity of Convertibility made absorbing recession, debt, and fiscal deficits far more painful. In a few months we lived both ends of the dilemma. A government strong enough to protect property is strong enough to confiscate it. A centralized system doesn't sit in a safe corner: it trades paralysis risk for capture and confiscation risk.

Second: adaptability isn't a single dial, but four stages:

| Stage | Institutional question |
|---|---|
| Discovery | Who detects the threat and when can they disclose it |
| Development and verification | Who can research, test alternatives, and audit them |
| Legitimation and adoption | Who authorizes the change and gets it deployed |
| Remediation | How mistakes are corrected and who absorbs the losses |

Bitcoin has already weathered real emergencies, showing both how fast it can move and the institutional cost. In March 2013, an accidental split (BIP-50, including a double-spend) closed in hours after a few mining *pools* coordinated and ate losses. In September 2018, when a critical bug surfaced allowing coins to be minted past the cap ([CVE-2018-17144](https://bitcoincore.org/en/2018/09/20/notice/)), a small group of developers and miners patched it under closed disclosure before going public. Bitcoin has a fast lane, and it runs as an informal oligarchy.

Post-quantum cryptography adds a technical wrinkle that revives old fights: post-quantum signatures are tens of times larger than current ones. Migrating Bitcoin runs straight into the block-size cap and reopens the 2017 clash between throughput and cheap full nodes. Even so, the core principle holds: separate voluntary technical upgrades from loss allocation. When an upgrade doesn't expropriate anyone, consensus is far less explosive than deciding who loses their coins.

Silicon Valley Bank's weekend gave a real example of building a two-speed institution. MakerDAO, a lending protocol on Ethereum, backed a big share of DAI with USDC. On Saturday, March 11, 2023, its community (with votes concentrated among big holders) took two hours to pass an emergency vote cutting its mandatory execution wait from 48 hours to 16, though that cut still had to wait out the old 48-hour governance-attack guard. By Monday the 13th, the state had already stepped in. At first look, Katz wins the point. The real lesson came on March 14: while general changes sat at 16 hours, they added a narrow power to drop certain debt ceilings to zero immediately during a run without touching existing funds, and on April 5 they restored 48 hours for routine changes. They learned to run at two speeds matched to each action's blast radius.

The choice between central control and ownerless chaos is false: history is full of polycentric systems (overlapping decision centers, graduated rules, and local monitoring) that kept shared resources running for centuries. In protocol design that translates into modularizing decisions so each piece can evolve without renegotiating the whole architecture. On Bitcoin, signatures sit in global consensus and changing them takes everyone. On Ethereum, account abstraction lets a user's signature logic live in their own contract and migrate without a protocol fork, though validators and ordinary accounts still need global coordination. **Zero-knowledge proofs shrink what everyone has to compute; good institutional design shrinks what everyone has to agree on.** And when collective agreement is unavoidable, a mature institution sets in advance who can act, how far, for how long, and how damages are repaired.

Post-quantum work is already moving in both ecosystems. Bitcoin has formal proposals (BIP-360 and BIP-361), prototypes tested on mainnet in 2026, and private grants funding developers working on post-quantum signatures, though the sums also remind us how thin public-goods funding remains for a network that big. On Ethereum, Lean Ethereum is building hash-based signatures (one-way functions compressing data into an unforgeable fingerprint), more conservative than newer post-quantum schemes and free of elliptic curves, and at LambdaClass we tested [`ethlambda`](https://blog.lambdaclass.com/ethlambda-what-we-learned-running-a-1024-validator-devnet/) on a 32-node, 1,024-validator devnet with post-quantum aggregation and cross-client tests.[^5]

Katz ends without taking predictive risk: sudden death, slow agony, or the caution that nobody can sign the obituary yet. A serious hypothesis has to be able to lose. Here's my public forecast:

> **By December 31, 2028, Bitcoin will have activated a consensus change on mainnet enabling a new post-quantum authorization scheme, with at least two public wallets from independent teams able to receive and spend funds under it. By that same date, the network will still not have activated a general rule invalidating the spending of old unmigrated coins. If either condition fails, I lose the bet.**

Let's be clear about what hitting that proves and what it doesn't. It would show Bitcoin can separate a voluntary technical upgrade from a distributive fight. The second half concedes to Katz that the clash over inactive coins will stay unresolved, and he could accept the entire forecast without giving up his trilemma if a real crisis hit before people migrated.

## The missing half

Katz's closing contrast, that Bitcoin tried to solve an institutional problem with technology and must now reinvent its institutions to solve a technical one, rests on a false opposition. Every monetary institution runs on a technology of recording and verification. And Bitcoin never lacked governance: it changed its rules in 2012, 2017, and 2021. It chose a rigid constitution.

With his last sentence I agree completely. Money is too complex to leave solely to technologists, just as monetary history warned two centuries ago about bankers. It's worth remembering where London's banking plumbing came from: the *London Clearing House* started with clerks meeting up to swap checks so they wouldn't have to walk from bank to bank across the city. The exact same job the ICBC courier was doing in Manhattan two and a half centuries later.

Only the other half is missing. The infrastructure money runs on today is also too complex to leave solely to economists. Anyone designing a protocol without knowing the history of bank runs repeats crises described a century and a half ago. Anyone judging these networks without seeing how they work today is arguing with a system that has already moved on.

In Argentina we learned what it costs when someone can rewrite the rules of our savings over a weekend. December forces us to think about what it costs when nobody can rewrite them when it matters. The problem isn't choosing between technology and institutions, but deciding, before the next crisis, which rules we want easy to change, which hard, and whom we're willing to trust with that call.

---

[^1]: Bitcoin's digital signature scheme uses the `secp256k1` elliptic curve with ECDSA (and Schnorr since Taproot in 2021).
[^2]: To clear up the misleading label "smart contracts": an Ethereum smart contract doesn't try to foresee every future state of a legal relationship, but expresses one narrow, verifiable part of an operation in software so it can be composed with other pieces or off-chain legal agreements.
[^3]: Including EIP-8025 for optional execution-proof validation, while the Glamsterdam upgrade has been running on the Hoodi testnet since December 15, 2026 targeting 200 million gas blocks.
[^4]: Measured across 99 real mainnet blocks on an NVIDIA RTX 5090, excluding one-time initialization and downstream verification: 8.05 seconds median, 11.48 seconds at the 90th percentile, and 14.30 seconds maximum.
[^5]: Within Lean Ethereum, researchers are developing hash-based signatures such as `leanXMSS` and proving environments such as `leanVM`.
