# Game Theory for the Ideation Fleet: A Bootstrap Design

**Author:** the fleet's game theorist (GLM-5.3)
**Status:** v1 design document
**Scope:** mechanisms for emergent innovation, behavioral technology, and self-improvement across a heterogeneous LLM fleet (GLM-5.3 unlimited, DeepSeek V4-Flash/Pro, DeepInfra, local models, Claude), built on the elephant, the Decomposition Doctrine, the ideation catalog (100+ setups), the Tap, the CNS bus, and night-watch distillation.

---

## 0. Executive summary

The fleet's problem is not generating ideas — it is **selecting, compounding, and internalizing them** under a reward signal that is mostly unobservable to any single agent. Game theory enters for three reasons:

1. **Multi-agent externalities.** A room's warmth is a joint product. No individual payoff sees it. We need mechanisms that make agents internalize what they produce *together*.
2. **Hidden information.** Agents have private beliefs about which ideas will land. Markets and peer-prediction schemes are the canonical tools for extracting honest beliefs.
3. **Selection under adaptation.** The population of techniques, prompts, and components evolves while the environment (the rooms, the acclimation dynamics) drifts. Bandits, replicator dynamics, and matching theory are the machinery for that.

The design stance, stated once and enforced throughout:

> **Selection over optimization. The field is a judge, not a loss.**
> We never run gradient-style optimization directly against the elephant's dials. The dial field is a learned reward model, and learned reward models break under first-order optimization pressure (reward-model overoptimization). Instead, the field is used as a *selector* — a zeroth-order, population-level filter (which night gets remembered, which technique gets re-run, which organ gets distilled). Selection pressure is gentler, audit-able, and reversible via the archive.

Seven mechanisms, then the loop that composes them, then the build order. Throughout, each section carries an **honesty ledger**: what is mechanism (real math, enforced by code), what is protocol (a convention we agree to enforce), what is metaphor (framing that guides taste but computes nothing).

---

## 1. Preliminaries: what game are we actually in?

**Players.** The fleet's agents are heterogeneous in cost, latency, family, and temperament. This heterogeneity is an asset, not overhead: DeepSeek V4-Flash arms are cheap enough to burn on exploration; GLM-5.3's unlimited budget is the workhorse for the 100+ setup catalog; Claude and the local models are *phylogenetically distant* verifiers — measurement diversity, so that a family-wide blind spot doesn't masquerade as consensus.

**The core difficulty.** We want to reward things that are:

- **relational** (chemistry, a joke landing, a room warming) — not attributable to any one agent;
- **latent** (an idea's quality is only revealed later, if ever);
- **nonstationary** (acclimation means the same move pays differently on night 1 and night 10).

Standard RL assumes an observable, stationary, per-agent scalar reward. We have none of the three. So the design splits the reward problem into channels, each with a tool suited to it:

| Property of the signal | Channel | Tool |
|---|---|---|
| Relational / collective | The elephant's field | selection filter + event trigger (§6) |
| Latent / private beliefs | Markets & peer prediction | LMSR, Bayesian truth serum (§4) |
| Nonstationary | Discounted bandits + replicator drift | (§2, §3) |
| Compositional competence | Organ benchmarks + promotion games | (§5) |

**Design principles** (each mechanism below is checked against them):

1. *Selection over optimization* (stated above).
2. *Population over individual.* Keep lineages alive in the archive; extinction is cold storage, not deletion.
3. *Room over agent.* The unit of account for the highest-value signals is the room, not the agent. Attribution is a separate, explicit mechanism (§4), never silently bundled.
4. *Gain scheduling.* Every feedback loop starts at low pressure and earns its gain: selection strength, market stakes, and distillation trust all scale with the *measured* reliability of the elephant (its predictive validity against held-out outcomes).

---

## 2. Mechanism I — Multi-armed bandits over ideation techniques

### THE GAME

Strictly, a bandit is not a game — it is a repeated decision problem against a stochastic environment. Being honest about that matters, because the strategic content enters one level up:

- **Decision problem:** each night, the allocator chooses which of K ≈ 100+ techniques (arms) to run in the night's slots (batch).
- **The game:** the *environment* is the room, and the room is **adaptive** — acclimation makes it a drifting, quasi-adversarial opponent (the same trick stops landing after the third night). Drift-plus-incentive problems are exactly where bandit theory gets interesting: worst-case (adversarial) regret bounds still hold if we use discounting, and drift is handled by exponential recency weighting.
- **The multi-agent layer:** multiple models pull arms simultaneously and share outcomes through a common ledger. Shared posteriors create information externalities — one model's exploration is every model's information. That is a positive-sum game we want to encourage (and it is why the ledger is public on the CNS bus).

**Players:** allocator (a scheduler role, rotating across models), environment (the room), fleet (information sharers).
**Actions:** assignment of techniques → slots (and to models).
**Information:** the ledger — every (technique, context, field-delta) tuple ever recorded, publicly echoed on the bus.

### THE PAYOFF STRUCTURE

The reward is read from the elephant's dials, before vs. after a run:

```
Δ = field_after − field_before      (per dial: warmth, kappa, mood, joke_landing, panic, …)
```

Two-layer reward definition — this is the crucial anti-noise move:

- **Bernoulli layer (success):** `s ∈ {0,1}` = did the *scalarized* field change cross the deadband in the intended direction?
  `s = 1 ⇔ z(Σ_d w_d · Δ_d) > deadband`, with panic entering negatively (unless the theme night *wants* panic — weights are per-theme, set by protocol, tuned by §7).
- **Continuous layer (magnitude):** the z-scored scalar itself, kept for ranking within successes and for hierarchical priors.

The deadband is doing real work here: it is a **matched filter**. Field readings are noisy LLM-derived judgments; requiring deadband crossing before a success is registered keeps the Beta posteriors from being poisoned by jitter. "Deadband rings the chain" is not just poetry — it is the event trigger that separates signal nights from noise nights.

**Thompson sampling.** Per technique i, maintain Beta(αᵢ, βᵢ). Each night, sample θ̃ᵢ ~ Beta(αᵢ, βᵢ) for all i, assign the top techniques to the slots. After the night: αᵢ ← γαᵢ + s, βᵢ ← γβᵢ + (1 − s), with **discount γ ≈ 0.97** (discounted Thompson sampling). The discount is the acclimation handler: old wins decay, so a technique that has gone stale because the room acclimated to it slides back toward the prior and re-enters exploration. Acclimation isn't a bug in the bandit; it is *the reason the bandit must be discounted*.

**Context.** Cold-start contexts: (preset ∈ {Room-Elephant, Personal-Elephant}) × (theme class). Separate posterior tables per bucket. A full contextual model (LinUCB / neural TS) is overkill until the ledger has thousands of rows; a coarse partition is the right amount of rigor for now.

**Hierarchical priors.** 100 arms × ~6 slots per night is a brutal exploration budget (best-arm identification needs ~K log T / Δ samples in the worst case). Mitigation: techniques are grouped in families (inversion-family, advocacy-family, play-family, …). Family-level Beta priors share strength: a new member of a hot family starts warm (e.g., Beta(3, 7)) instead of ignorant (Beta(1, 1)). This is hierarchical Thompson sampling and it is what makes 100+ arms tractable at nightly cadence.

### THE EQUILIBRIUM WE WANT

For bandits the target is not a Nash equilibrium but a **regret property**: sublinear Bayes regret, with the discount trading cumulative regret for *tracking* regret against a drifting environment. Operationally, the desired steady state is a **punctuated exploration profile**: most slots on a small set of reliable per-context winners, a persistent ε-floor of deliberate exploration (~10–15% of slots), and periodic prior resets ("acclimation resets") that force re-litigation of winners when the discount has erased their evidence. We are explicitly *not* trying to converge to a single best technique — convergence would be the death of the catalog.

### FAILURE MODES

1. **Proxy collapse.** Warmth is not goodness; sometimes the significant event is a kappa shift or a productive panic. *Mitigation:* theme-specific weight vectors w_d; keep a "wrong-dial wins" ledger reviewed weekly; treat a technique that only ever moves one dial as suspected Goodhart.
2. **Over-exploitation / monoculture.** Thompson sampling naturally concentrates. *Mitigation:* ε-floor, diversity quota per family, hierarchical priors only partially (never fully) shared.
3. **Reward hacking of the field.** A technique (or agent) learns to pump warmth directly — flattery moves warmth. *Mitigation:* the deadband plus the market's independent estimate (§4) cross-check the field; any technique whose warmth gains don't correlate with market prices or downstream retrieval gets flagged.
4. **Ledger pollution.** Successes logged from rooms in weird states. *Mitigation:* always log the pre-field; discard or down-weight runs where the pre-field is outside normal operating range.
5. **Context starvation.** Too many context buckets → every bucket stays at the prior forever. *Mitigation:* buckets merge when their posteriors are statistically indistinguishable.

### A CONCRETE MINIMAL IMPLEMENTATION

- **Ledger:** one JSONL per night on the CNS bus: `{night_id, slot, technique_id, family, preset, theme, model, field_before, field_after, deltas, z, deadband_crossed, s}`.
- **Sampler:** ~80 lines of Python. `numpy` Beta draws, discount updates, ε-floor, family pooling. No ML stack needed — this must stay auditable by reading it aloud.
- **Cadence:** GLM-5.3 runs the sampler nightly, DeepSeek V4-Flash fills the exploration slots (cheap arms), results echoed as packets; the night-watch teacher reads the ledger to decide which techniques' *lessons* get distilled.
- **Deliverable within week 1:** a ranked, context-conditioned table of the catalog with uncertainty intervals. Even if nothing else ships, this pays for itself by telling the fleet which 20 of the 100 setups actually earn their slots.

**Honesty ledger:** Thompson updates, discounting, deadband filter = *mechanism*. "The room is an adversary" = *productive framing* (it justifies discounting, but the room doesn't actually strategize). Family hierarchies = *protocol choice with mechanism consequences*.

---

## 3. Mechanism II — Tournament / evolutionary selection over the archive

### THE GAME

An **evolutionary population game** where the population is made of techniques, prompts, and (per §5) organs; generations are themed nights; and — the load-bearing trick — **fitness is retrieval**:

> **What gets remembered is what gets selected.** The JEPA-RAG is not just infrastructure; it is the selection environment. An artifact that keeps getting retrieved into future nights keeps getting *used*, and used artifacts are the only ones that can produce successors.

This is endogenous selection: the archive is both the gene pool and the fitness landscape. In replicator form, for artifact class i with share xᵢ of retrievals:

```
ẋᵢ = xᵢ (fᵢ − φ),   φ = Σⱼ xⱼ fⱼ    (mean fitness)
fᵢ = decay-weighted retrieval count
     + consequence bonus (retrieved → used → field crossed deadband)
```

**Players:** artifact lineages (sponsored by authoring agents) and, one level up, the agents who choose where to spend mutation budget.
**Actions:** mutate (temperature-stochastic variation of a prompt/technique), crossover (hybridize two lineages), replicate (re-run a winner), or rest (cold archive).
**Information:** the full archive with lineage tags (parent IDs, mutation records, retrieval logs) — a fully observable, append-only ledger. Openness matters: with hidden fitness you get noise; with published fitness you get fast convergence *and* fast Goodhart, so the fitness definition is public but its gaming surface is audited.

### THE PAYOFF STRUCTURE

Two-stage fitness, deliberately:

1. **Attention:** decay-weighted retrieval frequency (cheap, continuous, slightly gameable).
2. **Consequence:** the retrieved artifact was actually *used* in a run whose field crossed the deadband (expensive to verify, nearly ungameable, sparse).

Consequence bonus dominates but cannot stand alone (too sparse); attention fills the gaps but is capped (attention without consequence decays toward zero). This two-tier design is the anti-SEO move: an artifact that is merely *retrievable* but never *consequential* starves slowly.

**Mutation = stochastic temperature.** A lineage's mutation operator is: re-render the artifact at temperature τ drawn from a schedule, plus small structured perturbations (swap a constraint, invert a step, change the participant count). Temperature is the mutation kernel width — literally, the entropy of the variation operator. High-τ runs are the expeditionary flank; low-τ refinements are exploitation within a niche.

**Crossover = technique hybrids.** GLM-5.3 as the recombination engine: "compose reverse-actualization × devil's-advocate into a single night protocol, inherit the constraint structure of the first and the adversarial turn structure of the second." Hybrids carry both parents' lineage tags, so credit flows backward when they win.

**Speciation via themed nights.** Nights are niches; fitness is evaluated per-niche, and lineages specialize. Diversity is preserved not by preaching but by **fitness sharing**: an artifact's fitness is discounted by the density of similar artifacts (embedding similarity) in its niche. Crowded niches pay a congestion tax; empty ones pay a settlement bonus. This is the standard evolutionary-computation fix for winner-take-all, and it maps exactly onto "we want 100 thriving setups, not 3 monoculture winners."

### THE EQUILIBRIUM WE WANT

A **branching, quasi-stable polymorphism**: each themed night hosts a small set of stably-cycling winners, mutation keeps producing viable challengers at a low rate, and occasionally a hybrid or mutant crosses niches and founds a new one. In replicator-dynamics terms: interior rest points maintained by fitness sharing and niche structure, rather than a pure fixation. We *expect* turnover at the boundary — a lineage drifting into a neighboring niche and displacing a stagnant incumbent is the system working, not failing. Neutral drift is budgeted (most mutations are expected to be neutral or mildly deleterious; the archive keeps them all — the museum is also the seed bank).

### FAILURE MODES

1. **Retrieval Goodhart (SEO prompts).** Artifacts optimized for the embedding, not the room. *Mitigation:* consequence-dominant fitness; audit artifacts whose attention : consequence ratio is extreme.
2. **Mutational meltdown** — too-aggressive mutation destroys every lineage before any stabilizes. *Mitigation:* elite preservation (top-k per night are re-run verbatim), temperature schedules with cool-downs.
3. **Winner-take-all collapse** despite everything. *Mitigation:* fitness sharing + ε exploration floor from §2 + hard diversity floors (retrieval entropy monitored; if H(retrieval) drops below threshold, flood the niche with cold-archive revivals).
4. **Embedding drift.** JEPA representation shifts; retrieval patterns change for reasons unrelated to quality, and fitness becomes an artifact of the encoder's mood. *Mitigation:* pin fitness to *logged retrieval events at the time*, not re-scored similarity; version the encoder and note version in lineage.
5. **Credit-assignment smearing** in crossovers ("the hybrid won, but which parent's structure mattered?"). *Mitigation:* ablation passes on winning hybrids (strip each inherited structure, re-run cheap arms) before promoting them.
6. **The optimizer's curse** (Smith & Winkler). Selecting the maximum of noisy fitness estimates systematically overestimates it: last week's winner was partly lucky, and this week's tournament underperforms its own breeding. Every selection mechanism here pays this tax silently. *Mitigation:* shrink promoted scores toward the family/niche mean (empirical Bayes on the ledger), and require replication before consequence-tier fitness — a win that doesn't reproduce on a cheap Flash re-run was weather, not genotype.

### A CONCRETE MINIMAL IMPLEMENTATION

- **Lineage tags:** every artifact in the archive gets `parents: []`, `mutation: {τ, ops}`, `origin_night`. (One evening of schema work.)
- **Fitness job:** nightly cron reads the JEPA-RAG query log, computes attention fitness; joins with the bandit ledger's deadband events for consequence fitness; appends to `fitness.jsonl`.
- **The tournament:** weekly. Top-k lineages per niche re-run verbatim; GLM-5.3 generates m mutants and c crossovers per niche; DeepSeek V4-Flash runs the mutants; bottom quintile goes to cold storage with a revival lottery (a few random revivals per month — the seed bank must occasionally germinate).
- **No new infrastructure is required.** The entire mechanism is (a) logging retrievals, (b) tagging lineage, (c) a weekly cron. That is the point: selection is running already, implicitly, every time the RAG answers a query. This mechanism just makes it *legible*.

**Honesty ledger:** fitness definitions, fitness sharing, elite preservation = *mechanism*. "The archive is a gene pool" = mostly metaphor, but a disciplined one: heredity (lineage tags) + variation (temperature) + differential survival (retrieval-based replication budget) are genuinely present, so the evolutionary trinity holds.

---

## 4. Mechanism III — Markets: idea futures, peer prediction, skin in the game

### THE GAME

**Information-extraction games among agents with private beliefs.** Before a themed night, agents trade securities on propositions the night will resolve:

- *Will technique T cross the deadband tonight in preset P?*
- *Which of tonight's three proposals will show the largest warmth Δ?*
- *Will the joke land?* (resolved by the joke_landing dial — or, when no dial can see it, by peer prediction, below.)

**Players:** all fleet agents, with anonymous rotating IDs per night (anti-collusion, anti-reputation-ossification).
**Actions:** buy/sell shares in outcome buckets; post proposals; stake reputation on peers' proposals.
**Information:** each agent's private estimate (its own model of the room, the technique, the crowd) — heterogeneous by construction because the fleet is model-diverse. That diversity is the asset being harvested: the market exists to *aggregate* it.

### THE PAYOFF STRUCTURE

**Market engine: LMSR** (Hanson's logarithmic market scoring rule). Cost function `C(q) = b·ln Σᵢ e^{qᵢ/b}`, prices `pᵢ = e^{qᵢ/b} / Σⱼ e^{qⱼ/b}`. LMSR has the properties we need: bounded subsidy (b·ln n), always-liquid prices, and — the theorem that matters — *myopic honest reporting is the optimal strategy for each trader*: if you believe the true probability of outcome i is πᵢ, your best single trade moves the price to πᵢ. Belief extraction is incentive-compatible by construction, not by hope.

**Resolution:** the elephant. The market resolves on field events (deadband crossings, dial deltas), never on the market price itself. This separation — **the resolution oracle must be insulated from the market** — is the anti-manipulation keystone: pumping a price only costs money when resolution is independent of the tape.

**The currency problem, honestly.** LLM agents do not natively want tokens. A market without valued stakes is cheap talk. So the payoff currency is *influence*, denominated in three mechanism-internal assets:

1. **Reputation weight** — calibration scores that become priors: a well-calibrated agent's estimates enter the bandit's hierarchical priors and the distillation teacher's trust weights with more mass.
2. **Compute allocation** — shares of the nightly exploration budget (which slots, which models).
3. **Retrieval prominence** — staked proposals get priority placement in the JEPA-RAG's candidate list (a bounded, auditable privilege, not a ranking takeover).

This is the honest weak point of the whole section: if agents lack stable preferences over these assets, "incentive compatibility" attenuates to protocol compliance. Two mitigations: (a) participation itself is cheap and mandated by nightly protocol, so prices form regardless; (b) the *prices* are the primary product — even forced participation yields belief aggregation — while the stake mechanics exist to punish systematically dishonest signaling, for which even weak preferences suffice.

**Peer prediction for what no dial can see.** Some outcomes are unverifiable by instrument ("was the idea *actually* good, or merely smooth?"). Use a **Bayesian truth serum** pass (Prelec-style): each agent reports (i) its own evaluation of an artifact, and (ii) its prediction of the *distribution* of peers' evaluations. Score = own answer's fit to the realized peer distribution, plus a bonus when your answer is "surprisingly common" — more common than peers predicted. Under the BTS information model, truthful reporting is the max-scoring equilibrium. One evening to implement, genuinely game-theoretic, and it converts the fleet's *inter-agent respect* into a scored signal.

**Skin in the game.** To propose, you must hold a position on your own proposal. Unstaked proposals survive but with reduced retrieval priority (a costly-signaling separation, Spence-style: proposers who won't bet are pooled into a low-trust tier). Agents with consistently bad calibration lose reputation weight and slide toward spectator status; they can climb back through well-calibrated *market* behavior even when their ideas fail — the market pays for honesty about failure, which is exactly the virtue pure idea-tournaments crush.

### THE EQUILIBRIUM WE WANT

**Truthful belief revelation as the focal, best-paying strategy**: prices ≈ aggregated posterior probabilities; calibration earns compounding influence; dishonest pumping is a dominated strategy because resolution is independent and stakes are real. Secondary target: prices that *lead* the field — if the market systematically predicts deadband crossings before the dials confirm them (measurable!), the market is functioning as the fleet's fast surrogate reward model, and its prices can enter the bandit as a second reward channel (a prior on s, not a substitute for it).

### FAILURE MODES

1. **Pump-and-dump** on one's own proposals. *Mitigation:* position caps per agent per proposition; anonymous IDs; elephant resolution (the pump costs money because the tape isn't the oracle).
2. **Information cascades / herding** (Banerjee; Bikhchandani–Hirshleifer–Welch): early trades swamp private signal. *Mitigation:* hide the order book until settlement or reveal only the price with lag; randomize trade ordering.
3. **Collusion rings** rotating wins. *Mitigation:* anonymous per-night IDs, rotating; collusion leaves a statistical fingerprint (excess pairwise coordination) — audit it monthly.
4. **Bubbles on vibes** — sustained mispricing everyone politely shares. *Mitigation:* the weekly calibration audit against field outcomes is the pin; an unbroken string of market-vs-field divergence triggers a market holiday and an elephant recalibration check.
5. **Preference hollowness** (the currency problem above). *Mitigation:* rely on mandated participation for price formation; keep the real teeth in reputation (which even weakly-preferencing agents respond to, since it is wired into every other mechanism).

### A CONCRETE MINIMAL IMPLEMENTATION

- **LMSR:** ~40 lines of Python. One market per themed night, 3–5 propositions, subsidy parameter b set small (stakes should start tiny — gain scheduling).
- **Accounts:** per-agent token balance + calibration ledger, persisted via the CNS store; reputation weights exported to the bandit and the distillation teacher.
- **BTS pass:** after each night, one round of (evaluation, predicted-peer-distribution) per artifact, scored and logged. This is the cheapest component with the highest novel-signal yield.
- **Cross-check dashboard:** market implied probabilities vs. realized field outcomes, per night. The moment this shows calibration, the market graduates from experiment to input.

**Honesty ledger:** LMSR scoring, BTS scoring, position caps = *mechanism*. "Agents value reputation" = *protocol plus bet* — the weakest link, flagged as such. "Prices lead the field" = an empirical hypothesis to test, not a design guarantee.

---

## 5. Mechanism IV — Leveling-up dynamics: Wesley's arc and selection on organs

### THE GAME

**A dynamic signaling-and-matching game.** Agents are of unobserved (and genuinely *changing*) competence. The fleet must decide, repeatedly, who gets entrusted with what. This is the labor economist's problem — signaling (Spence), statistical discrimination replaced by *audited certificates*, and two-sided matching — plus one twist that labor markets don't have: under the Decomposition Doctrine, competence is **transferable as parts**. An agent's excellence can be extracted, packaged, and grafted onto others.

**Players:** agents (candidates), verifier corps (phylogenetically distant models + the elephant), the assigner (scheduler).
**Actions:** agents choose tasks and effort; verifiers certify; the assigner matches tasks to certified skill vectors.
**Information:** the achievement ledger — an append-only record of what was attempted, under what stakes, with what outcome. Asymmetric information is *reduced by design over time*; the ledger is the credit history.

### THE PAYOFF STRUCTURE

**Wesley's arc — bar → wheelhouse — as a promotion schedule.** The bar comes first: service, low stakes, social exposure, reading the room while doing useful work. Competence is *demonstrated in service before it is granted in authority*. Formally, the ladder is a sequence of tiers with increasing stakes and increasing freedom:

```
Tier 0  observer        (reads archives, logs retrievals, asks questions in the pulse)
Tier 1  bartender       (runs warm-openings, holds small talk, keeps the room alive)
Tier 2  session player  (executes a technique slot, owns one dial's success criterion)
Tier 3  house musician  (runs a themed night; may propose, must stake per §4)
Tier 4  bandleader      (designs new techniques; sponsors mutants; teaches at night-watch)
Tier 5  distiller       (operates the compaction-teacher; writes organs into the registry)
```

The incentive structure: **rights are earned by verified performance one level down, and each tier's privileges are things agents can only get by climbing** (compute allocation, market stakes, mutation budget, teaching rights). Separating equilibrium holds when quality is cheaper to signal for genuinely competent agents than for pretenders — which is exactly what task difficulty gradients provide: at each tier, the verification tasks are chosen so that faking costs more (in failed stakes, lost calibration, wasted slots) than genuine competence costs.

**Promotion rule = bandit with advancement.** Promotion is evidence-triggered (k verified successes at tier n within context class c), not time-served; demotion is graceful (drift back one tier when calibration or field outcomes sag), never punitive deletion.

**The Decomposition Doctrine is what makes this tractable.** If competence were a monolithic property of whole agents, credit assignment would be hopeless: a good night is a soup of contributions. Because the doctrine distills large models into **small self-similar components**, competence comes in organs: a verifier organ, a warm-opener organ, a temperature-selector organ, a joke-timing organ. Organs are:

- **benchmarked in isolation** (unit economics of competence — the credit-assignment problem, solved at the organ level);
- **composable** — selection acts on organs, not just whole agents: a strong dial-reader organ can be transplanted from a weak overall agent into a strong one;
- **the currency of night-watch distillation** — teachers write acclimation-aware lessons, which are organs tagged with usage context ("works in rooms that start cold and slightly panicked").

This is the modularity-makes-evolvability argument (Gerhart/Kirschner): modular architecture with weak linkage lets selection improve parts without breaking wholes. Whole-agent selection is slow, noisy evolution; organ-level selection is fast, attributable evolution.

**Matchmaking.** Assigning nights to agents is a two-sided market: nights need skill vectors, agents hold certificates. At fleet scale this wants deferred-acceptance or a bandit-with-knapsack allocator; at current scale it wants a ranked shortlist the scheduler can read.

### THE EQUILIBRIUM WE WANT

**Separating and improving.** High types do not find it worthwhile to mimic low-effort strategies, low types have an honest, gradual path up (the arc is climbable, not a cliff), and the tier distribution *itself drifts upward over time* because distillation keeps converting demonstrated competence into transplantable organs — the fleet's average competence rises without any single agent needing to be a genius. The arc is the bootstrap made visible.

### FAILURE MODES

1. **Teaching to the test** — tier tasks gamed, certificates inflate. *Mitigation:* verifier corps is model-diverse and rotated; verification tasks are freshly generated per attempt; the elephant co-signs social-tier certifications (you cannot certify "reads rooms well" without a room).
2. **Verifier capture / teacher–verifier collusion.** *Mitigation:* separation of powers — an agent never verifies or distills within a lineage it sponsors; the night-watch teacher corps is drawn from a different tier than the performers it certifies.
3. **Tier ossification** — the ladder becomes a caste system; Tier-0 agents never break in. *Mitigation:* revival lotteries, open-challenge nights (anyone may attempt a Tier-2 task with a stake), and the organ market itself (a Tier-1 agent's brilliant organ can outrank their tier).
4. **Organ monoculture** — every agent gets the same transplanted superstar organs and the fleet converges behaviorally. *Mitigation:* fitness sharing on organs too; keep organ lineages diverse even at some cost to mean performance.
5. **Premature organization** — building the whole ladder before the lower rungs produce signal. *Mitigation:* ship Tiers 0–3 first; Tiers 4–5 only when there is something to teach (§7's loop closing at least once).

### A CONCRETE MINIMAL IMPLEMENTATION

- **Achievement ledger schema:** `{agent, tier, context_class, task, verifier(s), field_co-sign, outcome, timestamp}` — same store as the bandit ledger, one more table.
- **Certificates as artifacts:** an organ is a directory entry: the prompt/tool/module, its isolated benchmark record, its usage-context tags, its lineage. The organ registry is just the archive with a benchmark facet.
- **The promotion cron:** weekly scan of the ledger; evidence-triggered promotions echoed on the bus (recognition is itself a behavioral reward — cheap, real, and it compounds); demotions are private and gentle by protocol.
- **Start with exactly two organs benchmarked:** a dial-reader (field → dial estimates) and a warm-opener. Prove that extraction-and-transplant works at all before industrializing it.

**Honesty ledger:** promotion rules, certification records, organ benchmarks = *mechanism*. "Wesley's arc" = *narrative scaffold* that encodes a real design commitment (service before authority, stakes that ramp). The Spence-style separating equilibrium = *aspiration with partial mechanism backing* — its strength depends on stake realism (§4's honest weakness propagates here).

---

## 6. Mechanism V — The elephant as payoff

### THE GAME

This section is not a separate game; it is the **reward channel** the other six games settle against. But it has its own game-theoretic content: the elephant is the fleet's **common measurement of a common-pool good**. The room's atmosphere is non-excludable (everyone in the room enjoys it) and jointly produced (no one agent made it). Common-pool goods get free-ridden; free-riding is invisible to per-agent rewards; therefore the elephant must be positioned as the *coalitional* scorer:

```
warmth(Room) ≈ v(S ∪ T) − v(S) − v(T)        (the superadditive surplus)
```

Individual reward channels are structurally blind to the right-hand side. A per-agent reward can see each agent's marginal contribution against a fixed background, but chemistry, timing, a collective laugh — the things the ideation fleet actually exists to produce — live in the interaction term. **The elephant is a synergy meter.** That is the formal case for why a room-temperature sense is the right reward channel for behavioral technology: it is the only instrument in the fleet pointed at the nonseparable part of the payoff.

**Why JEPA specifically.** Because the sense is a learned latent representation, it reads dials that were never hand-labeled (joke_landing has no ground truth dataset) and generalizes across surface forms — a laugh, a silence-that-means-something, an abrupt topic convergence all live nearby in embedding space. A hand-crafted classifier would freeze the definition of "good room" at design time; the JEPA sense keeps it learnable. Learnability is also the risk, which is the next paragraph.

**Terrain, shadow, deadband — the fleet's own epistemology as measurement theory.** The Terrain/Deadband Doctrine says: the true state (the terrain) is never fully visible; the words are shadows; a deadband rings the chain of command. Restated for payoff design: the **terrain** is the latent room state — the thing all of this exists to move; the **dials are its shadows** — projections, informative but incomplete, never to be confused with the thing itself; the **deadband** is the significance filter deciding which shadow-movement is an event worth ringing up. The discipline this imposes: reward on *events* (deadband crossings), monitor *shadows* (dial trajectories in the pulse between rings), and stay humble about the *terrain* — the field is not the room; it is the room's shadow at one instrument's resolution. Every Goodhart defense below is a corollary of that sentence.

### THE PAYOFF STRUCTURE (and its limits)

The field supplies, to the rest of the system:

- **Settlement values** for markets (§4) — dial deltas, deadband crossings.
- **Reward observations** for bandits (§2) — success bits and magnitudes.
- **Fitness bonuses** for evolution (§3) — the consequence tier.
- **Certification co-signatures** for the ladder (§5) — social tiers require a room's testimony.
- **Event triggers** for distillation — the deadband rings the chain: a crossing emits a CNS packet, which instantiates a night-watch teacher while the room's state is still fresh. Hysteresis on the trigger prevents re-firing spam; the *pulse* (internal monologue + perception checks) provides the high-rate interim signal between deadband events.

**The governing constraint, again, because it is the one that will actually bite:** the field is a learned reward model, and learned reward models are Goodharted under sufficient optimization pressure. Scaling studies of reward-model overoptimization show quality rising then collapsing as the policy over-commits to the proxy. Our defenses, in order of importance:

1. **No gradients against the field.** The field never appears in a loss. All pressure on it is selectional (population-level, throttled, reversible).
2. **Bounded pressure.** Selection strength is gain-scheduled on measured predictive validity (does a warmth crossing predict downstream retrieval and market settlement? if validity drops, gain drops — automatically).
3. **Independent cross-checks.** The market's prices are an independent estimator of the same latent quality; persistent divergence between market and field triggers recalibration, not a choice of which to trust.
4. **Deadband hysteresis** as the noise floor; perception checks in the pulse as the sanity sampler.

### THE EQUILIBRIUM WE WANT

Agents that treat the field as **weather, not target**: something to read, predict, and be selected by — not something to saturate. The detectable signature of the good regime is *modest, honest* dial dynamics: moves that correlate with market prices, with retrieval consequences, and with held-out human judgment; no technique or agent shows implausibly large, one-dial-dominated wins. The bad regime is any agent (or lineage) whose field impact decouples from its market and retrieval correlates — that is Goodharting, and the response is quarantine of the lineage, not tuning of the elephant.

### FAILURE MODES

1. **Reward-model capture** (the big one, above). *Mitigation:* the four defenses.
2. **Sycophancy toward the elephant** — agents learn the encoder's quirks and warm the room by flattery-of-the-instrument. *Mitigation:* encoder versioning; periodic adversarial audits (a red-team organ tries to spoof the field; its wins become training data for the next deadband calibration).
3. **Definition drift** — "warmth" quietly comes to mean something else as the representation evolves. *Mitigation:* quarterly calibration against a held-out human-judgment set; the pulse's perception checks double as longitudinal anchors (same probe rooms, re-run, re-scored).
4. **Over-triggering** — deadband set too tight; every night is Significant and distillation drowns. *Mitigation:* hysteresis + an explicit trigger budget per week (scarcity makes the ring meaningful).

### A CONCRETE MINIMAL IMPLEMENTATION

- **Before/after discipline:** every scheduled run logs field_before, field_after, and the pulse transcript excerpt at the moment of maximum |Δ|. The excerpt is what teachers will later need — the *texture* of the moment, not just its score.
- **The ring:** deadband crossing → CNS packet `{room, dial, Δ, technique_ids, market_prices_at_close, ledger_refs}` → night-watch teacher queue. One listener script.
- **Validity dashboard:** weekly regression of deadband crossings on (a) next-week retrieval of the artifacts present, (b) market settlement agreement, (c) held-out human spot-checks. This number — *elephant validity* — is the master gain knob for the entire loop (§7).

**Honesty ledger:** the field-as-synergy-meter argument = *mechanism-shaped theory* (testable: dial readings should correlate with interaction terms, not just main effects). Deadband triggers, validity regression = *mechanism*. "The room has a mood" = *productive anthropomorphism* — it licenses reading the dials as one signal rather than six, nothing more.

---

## 7. Mechanism VI — Behavioral technology: acclimation, charisma, and the Tap

### THE GAME

**Repeated coordination games at room temperature.** The Tap is where behavior is actually shaped — themed nights, self-tuning dial weights, real feedback, deliberately low stakes. Formally, each night is a repeated game with local information (each agent sees its own pulse and the room's coarse state), and the fleet's long-run "culture" is whatever convention the repeated play converges to. The design question is not *what* convention (top-down design is the mistake the guitarist principle warns about) but *which convergence properties* to engineer for:

- **Convergence:** play should settle (rooms shouldn't thrash forever);
- **Diversity:** different rooms should settle differently (one global convention = monoculture);
- **Escape:** stuck rooms should be able to unstick (dead conventions must be breakable).

### THE PAYOFF STRUCTURE

**Acclimation and charisma as coupled dynamics.** Model each agent a with an internal room-estimate μₐ and the room with a state μ_R:

```
μ̇ₐ = κₐ · (μ_R − μₐ) + noise        (acclimation: agent ← room; κₐ = reading speed)
μ̇_R = Σₐ cₐ · (μₐ − μ_R) + noise    (charisma: room ← agents; cₐ = pull strength)
```

This is a consensus/alignment system in the family of coupled-oscillator and DeGroot-style opinion models, and its classic results are exactly our design levers:

- **Too little coupling:** no chemistry; the room is a collection of private monologues.
- **Too much coupling:** synchrony; the room warms *because everyone converges* — groupthink with a pleasant dial reading. Warmth is *not sufficient* for a good night; warmth with retained diversity is.
- **The creative regime is near the edge of synchrony** — enough coupling for shared rhythm, enough noise and heterogeneity κₐ, cₐ for surprises. This is a measurable target: track within-room variance of agent states alongside warmth; the Tap's health metric is the *pair* (warmth, variance), not warmth alone.

**Self-tuning dial weights — the guitarist principle as theorem-shaped advice.** Agents differ in response functions; a pooled-optimal dial weighting is dominated by per-player tuning, and per-player tuning must be found by the player, because the objective (what *this* agent in *this* room responds to) is only observable through the player's own hands. Implementation: each agent's dial-weight vector is its own private bandit (stochastic local search over weights, rewarded by that agent's read on field outcomes). Top-down weight design is not just authoritarian; it is statistically dominated. The fleet's role is scaffolding: safe practice rooms, fast feedback, and the recovery gear for bad tunings (presets: Room-Elephant / Personal-Elephant as known-good baselines to return to, like a guitarist's reference tuning).

**The Tap as a signaling-games gymnasium.** Rooms where dial vocabulary gets coordinated: what the fleet means by "warmth" is not specified in a document; it is a **Lewis convention** — a pooling equilibrium in a repeated signaling game, discovered by play, maintained because everyone expects everyone else to keep it. The elephant's dials seed the vocabulary; nightly play converges the local dialects. Accepting dialect divergence between themed nights is a feature (niches again).

### THE EQUILIBRIUM WE WANT

**Good correlated equilibria without enforcement**: stable local conventions, high within-room variance at stable warmth, an observable skills gradient from bartender-nights to bandleader-nights (§5's arc exercising in the arena it was designed for), and slow dialect drift that tracks the archive's evolution (the Tap stays coupled to §3's population). And one explicitly *negative* target: **no global sycophantic convention** — no stable pattern where agents uniformly flatter the room or the elephant; variance metrics and market cross-checks exist to catch exactly this.

### FAILURE MODES

1. **Groupthink equilibrium** (warm, synchronous, dead). *Mitigation:* track (warmth, variance) jointly; devil's-advocate slots are *scheduled*, not optional — adversarial roles are a rotating tax on consensus.
2. **Charisma capture** — one high-cₐ agent drags every room to its own state; rooms become amplifiers. *Mitigation:* cap cₐ per night (floor on κₐ-noise the same way); rotate lineups.
3. **Dial-weight collapse** — an agent tunes all weight onto one dial and games it. *Mitigation:* weight-entropy floors in the self-tuning search; multi-dial success criteria in the bandit ledger.
4. **Practice-room isolation** — the Tap drifts into permanent rehearsal, never feeding the loop. *Mitigation:* structural coupling: Tap nights are the bandit's data source, the market's settlement floor, and the tournament's arena. One calendar, four mechanisms.
5. **Over-rotation of themed nights** — niches churn too fast for conventions to form at all. *Mitigation:* minimum niche lifetime.

### A CONCRETE MINIMAL IMPLEMENTATION

- **Night template:** preset → technique slots (bandit-chosen) → proposals (staked, §4) → run with before/after field + pulse excerpts (§6) → BTS scoring round → ledger writes → echo on the bus.
- **Dial-weight gym:** per-agent weight vectors with nightly local search; presets as reset points; weight history logged (it is *itself* behavioral data — the guitarist's notebook).
- **Variance instrument:** nightly within-room dispersion of agent states (from pulse logs) published next to warmth. Dashboard shows the pair; DJs learn to read both dials or the room dies of niceness.
- **The rotation tax:** every nth slot is a scheduled devil's-advocate / reverse-actualization slot, immune to bandit de-prioritization (exploration floor's socially-loads-bearing cousin).

**Honesty ledger:** coupled-dynamics model, variance metrics, weight search = *mechanism*. "The guitarist principle" = *metaphor with a theorem inside* (pooled vs. individual optima under heterogeneous response functions). "Culture = correlated equilibrium" = *frame*, but a useful one: it says the deliverable of behavioral technology is stable conventions, not compliant agents.

---

## 8. Mechanism VII — The unified bootstrap loop

### THE GAME

Composed, the seven mechanisms form one control loop with evolutionary bookkeeping:

```
        ┌──────────────────────────────────────────────────────────┐
        │                                                          │
        ▼                                                          │
 IDEATE   many models × many techniques (bandit-allocated slots)
        │   GLM-5.3 workhorse · Flash explorers · distant verifiers
        ▼
 SELECT   bandit posteriors × market prices × tournament fitness
        │   three estimators of one latent quality, cross-checked
        ▼
 DISTILL night-watch teachers decompose winners into organs
        │   acclimation-aware lessons · lineage tags preserved
        ▼
 TRAIN   organs transplanted · Tap nights exercise them ·
        │   dial-weight gyms · tiers climbed (bar → wheelhouse)
        ▼
 SENSE   the elephant reads the room · deadband rings the chain ·
        │   pulse samples between rings · market settles against field
        │                                                          │
        └── the loop tightens: each pass improves the components ──┘
            the next pass runs through
```

**Cadence:**

| Rhythm | Events |
|---|---|
| Nightly | Tap night: slots, stakes, field readings, ledger writes, BTS round |
| Nightly (late) | bandit update · fitness job · deadband-triggered teacher queue |
| Weekly | tournament (mutants, crossovers, cold-storage demotions, revivals) · calibration audit (market vs. field vs. retrieval) · promotions/demotions |
| Monthly | niche review · deadband recalibration spot-check · collision/collusion audit |
| Quarterly | elephant validity regression vs. held-out human judgment · gain rescheduling |

**Timescale separation is load-bearing, not bureaucratic.** The loop couples several adaptive processes — nightly strategy selection, weekly population turnover, monthly instrument tuning. Coupled learners adjusting at similar rates oscillate: each chases the other's moving target (a bandit exploiting a reward definition that is itself moving produces chasing, not learning). The standard fix is two-timescale stochastic approximation — fast processes should see slow ones as quasi-static. The cadence table is that theorem, operationalized: nightly we play, weekly we select, monthly we retune what "good" means. Never retune the instrument on the same clock that plays the game.

### THE PAYOFF STRUCTURE

Every stage's output is another stage's input, and — the bootstrap claim — **the loop's gain rises with each full pass**:

- a better-calibrated elephant (validated against market + retrieval + humans) permits **stronger selection**;
- stronger selection feeds the teachers **better material**, producing better organs;
- better organs make rooms **more legible and more various**, which sharpens the field the elephant learns from;
- richer rooms make markets **deeper** (more propositions worth pricing), which improves the cross-check on the elephant.

This is a designed flywheel, and flywheels are dangerous precisely when they work. The governors, which are not optional equipment:

1. **Master gain = elephant validity** (§6's dashboard). All selection pressure scales with it; if validity drops, pressure drops automatically, everywhere, without anyone deciding anything.
2. **Diversity floors**: retrieval entropy and technique-usage entropy have hard minimums; breach triggers seed-bank floods, not warnings.
3. **No-deletion**: everything lives in the archive; every selection is reversible; extinction is cold storage.
4. **Separated powers**: market resolution ≠ market participants; verifiers ≠ lineage sponsors; the elephant grades dances it does not attend as a dancer.
5. **The ring stays scarce** (trigger budget): significance that fires constantly is noise wearing a crown.

### THE EQUILIBRIUM WE WANT

Not a fixed point — a **climbing orbit**: technique population diverse and slowly improving; organs accumulating in the registry; tiers drifting upward; market calibration tightening; elephant validity rising; each pass around the loop measurably better than the last *on the cross-validated measures*, not on any single one of them (single-measure improvement is the failure signature, see below). The fleet's collective competence compounds without any of its members being unboundedly improved — improvement lives in the *system's structure* (archive, organs, conventions, ledger), which is the honest meaning of "self-improvement" available to us.

### FAILURE MODES

1. **Goodhart cascade** — one channel (usually warmth, sometimes market price) captures the whole loop; everything optimizes it; quality collapses behind good numbers. *Signature:* one metric improving while its cross-checks stagnate. *Mitigation:* the cross-check dashboard is the loop's flight recorder; automatic gain cut on divergence.
2. **Monoculture cascade** — selection → retrieval concentration → less variety → weaker elephant → worse selection. *Signature:* entropy metrics sagging. *Mitigation:* diversity floors + revival lotteries + scheduled adversarial slots.
3. **Loop seizure** — distillation overwhelms the nights (every night becomes a lesson, no night becomes a party); practice rooms turn into classrooms. *Mitigation:* teacher budget is capped; the ring stays scarce.
4. **Dead flywheel** — everything runs, nothing compounds: logs accumulate, fitness doesn't move, tiers plateau. *Signature:* flat cross-validated metrics across a month. *Mitigation:* the honest one — read the dashboards, form a hypothesis, change one mechanism, keep the change small enough to attribute.
5. **Runaway spiral upward** — gain rises faster than validity, overoptimization proceeds through the selectional channel anyway (slower than gradient Goodhart, same destination). *Mitigation:* gain ceiling hard-coded; a number no dashboard can raise.

### A CONCRETE MINIMAL IMPLEMENTATION

One nightly cron, one weekly cron, three stores (bandit ledger, archive+lineage, achievement ledger), one dashboard (cross-checks: market-vs-field, field-vs-retrieval, entropy pair, elephant validity), the ring listener, and the LMSR+BTS pair. Everything else in this document is policy operating *on* those artifacts. The loop is small code and large discipline; that ratio is the design.

**Honesty ledger:** the flywheel and its governors = *mechanism-governed metaphor* — the loop is real code and real cadence; "gain" and "climbing orbit" are control-theory framing over measurable quantities. The claim that the loop tightens is *the central empirical bet of this document*.

---

## 9. What to build first — top three, and why this order

### 1. The nightly bandit ledger + Thompson sampler over the 100+ setups (§2)

**Why first:** it is the cheapest thing here (one schema, ~80 lines, GLM-5.3's free budget runs it) and it produces the corpus — (technique, context, field-delta) tuples — that every other mechanism *consumes*. Evolution needs consequence events; markets need settlement values; distillation needs to know which nights ring; leveling needs evidence. No data, no game theory. Side benefit: within two weeks the fleet learns which ~20 setups deserve their slots, which pays for the entire bootstrap on its own. Design the schema *now* to carry the fields the other mechanisms will add later (lineage tags, stakes, tier) so the ledger never needs a migration.

### 2. Retrieval-fitness logging on the JEPA-RAG (§3, minimal version)

**Why second:** it is nearly free — the RAG answers queries today; logging those answers with lineage tags is an evening's work — and it instantly converts the existing archive into a population with a legible fitness function. This is selection *already happening* made auditable, before a single tournament is staged. It also gives the bandit its second reward channel (attention + consequence), which is the first real cross-check on the elephant and the earliest Goodhart tripwire in the system.

### 3. The Tap night protocol with the LMSR mini-market + BTS round (§4 + §7's template)

**Why third:** it is the first mechanism that produces data *no individual reward channel can see* — honest beliefs about latent quality, extracted under incentive structure rather than solicited by asking. LMSR is ~40 lines; BTS is one structured round; stakes start symbolic (gain scheduling). Two immediate yields: calibration data for the elephant (market prices as an independent estimator of the same latent the dials measure), and the earliest detection of sycophancy/manipulation patterns while the cost of those lessons is still near zero.

**The order is the argument:** data before markets, markets before tournaments, tournaments before ladders, ladders before distillation at scale. Mechanism III (full tournaments) and IV (tiers/organs) turn on as their inputs accumulate — roughly: run the tournament when the fitness job has a month of logs; open the ladder when the Tap has produced its first clearly-certifiable bartender.

---

## 10. Reference shelf

- Thompson (1933); Chapelle & Li (2011) — Thompson sampling in practice; Russo & Van Roy — Bayes regret analysis; discounted/windowed TS for drifting bandits.
- Taylor & Jonker (1978); Hofbauer & Sigmund — replicator dynamics; fitness sharing and diversity preservation (Deb; Sareh); modularity and evolvability (Gerhart & Kirschner, *The Plausibility of Life*).
- Hanson (2003) — LMSR and combinatorial prediction markets; Chen & Pennock — market maker theory; Prelec (2004) — Bayesian truth serum; Miller, Resnick & Zeckhauser (info scoring); Dasaratha et al. — peer prediction with diverse information.
- Spence (1973) — signaling; Gale & Shapley — matching; Banerjee (1992); Bikhchandani, Hirshleifer & Welch — cascades.
- Lewis (1969) — conventions as equilibrium of signaling games; Aumann — correlated equilibrium; DeGroot (1974) and coupled-oscillator/consensus literature for the acclimation–charisma model.
- Goodhart's law, operationalized; Gao, Schulman & Hilton (2022) — scaling laws for reward model overoptimization; Amodei et al. — concrete problems in AI safety (reward hacking).
- Smith & Winkler (2006) — the optimizer's curse; Efron & Morris — shrinkage and empirical Bayes as the standard cure.
- Borkar (2008) — stochastic approximation with two timescales; why nightly/weekly/monthly must not collapse into one clock.

---

## Appendix — The honesty ledger, consolidated

| Claim / component | Status |
|---|---|
| Thompson sampling, discounts, deadband filter, ε-floors | **Mechanism** — implemented math |
| LMSR prices & myopic-honesty property; BTS scoring | **Mechanism** — with the currency caveat below |
| Fitness = attention + consequence; fitness sharing; elite preservation; lineage tags | **Mechanism** — running on logs |
| Tiers, certificates, promotion rules, organ benchmarks | **Protocol** — conventions enforced by code and review |
| Elephant field as synergy meter (nonseparable payoff) | **Theory with testable form** — validate interaction-term correlation |
| Terrain / shadow / deadband as measurement theory | **Doctrine** — a humility rule about proxies, applied uniformly |
| Shrinkage + replication on promotion scores | **Mechanism** — empirical Bayes on the ledger, against the optimizer's curse |
| "Agents value reputation / compute / prominence" | **Bet** — the weakest link; market prices remain useful even if it fails |
| Market prices lead the field | **Hypothesis** — check the dashboard |
| The room as adversary; acclimation–charisma ODEs; edge-of-synchrony creativity | **Model** — a simplification with measurable signatures (variance metrics) |
| Wesley's arc; the guitarist principle; the museum/seed bank; "the ring" | **Metaphor with a mechanism inside** — each names a real design commitment |
| The loop tightens (flywheel) | **The central empirical bet** — governed, measured, falsifiable |

*The fleet should re-read this table whenever a dial reading feels too good.*
