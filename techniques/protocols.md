# Ideation Protocols — Deep

**Reverse-actualization · Devil's advocate · Kids-at-camp**

*2026-08-17 · the fleet's three named techniques, deepened into runnable multi-model protocols.*

---

## Preamble — what these protocols serve

The fleet already practices all three techniques. This document makes them
**runnable** — a protocol is a technique with a frame, a cast, a clock, and a
definition of done. Each protocol below is written to serve the two doctrines:

- **The Decomposition Doctrine** (2026-08-17): a large model run long on a
  narrow task produces a trace; the trace is a teacher. These protocols are
  narrow tasks run on purpose — each round is a trace-producing run, and the
  round structure is what makes the traces *distillable*. The protocols
  decompose ideation itself: every round has a simpler function, rounds look
  like rounds, and each can be distilled into a smaller local reflex later.
- **The Terrain / Deadband Doctrine** (2026-08-17): the true state (terrain)
  is never fully visible; the words are shadows; and *a deadband rings up the
  chain of command*. Every protocol below defines its own deadband — the
  significance threshold that decides which output is a witness mark worth
  ringing up, and which is below the noise floor and stays quiet.
- **Negative Space Mechanics**: a frame is an instrument. Each round is a
  lens; what a round *forbids* is what generates the surplus. The protocols
  name their prohibitions on purpose — that is where the insight lives.

**One instrument, three calibrations.** The deadband is shared machinery, but
it is *not* a universal truth detector — it is a context-sensitive filter,
and each protocol calibrates it to its own phenomenon:

| Protocol | The deadband measures | Calibrated to | Rings when |
|----------|----------------------|---------------|------------|
| Reverse-actualization | concreteness (probe-writability) | buildability | a round fails to make the future more probe-able |
| Devil's advocate | the strength curve across rings | adversarial robustness | an idea survives three geometries (or peaks) |
| Kids-at-camp | reaction warmth per piece | resonance, not quality | a piece crosses the pre-committed surprise threshold |

A deadband tuned for one phenomenon will suppress the wrong things in another
(a consensus-tuned band kills the wild outliers play needs). **Set the
threshold per protocol, pre-commit it, and never re-tune mid-run** — the
band is part of the frame, not part of the judgment.

**The Well.** The three protocols share a raw-material store — call it **the
Well**: the accumulating body of unharvested pieces, futures, precedents,
epitaphs, and failed ideas that no protocol deleted. The Well is a
first-class, versioned artifact, not a dumpster: every entry carries
**provenance tags** — source protocol, date, deadband reading at creation,
consensus score, adversarial survival count, harvest status. The cross-
protocol flow is designed, not accidental:

- Reverse-actualization **pulls from** the Well (via JEPA-RAG) to ground
  futures in real past texture;
- Devil's advocate **is fed** the highest-consensus items from the Well —
  the ideas most in need of attack (consensus is what adversarial testing is
  *for*);
- Kids-at-camp **deliberately pulls** low-consensus, high-variance entries
  as prompt-material — the outliers the other protocols' bands would reject
  are exactly what play should touch;
- The harvest **writes back to** the Well with the piece's provenance.

The Well is the market where the three protocols trade: play deposits,
advocacy prices, reverse-actualization borrows. (Versioning rule: entries are
append-only; a harvested piece gets a `harvested: yes` tag and a pointer to
what it became — it is never edited in place.)

The elephant's machinery is assumed available where noted: `PulseLoop`
(perception checks: direction from the last two readings, rate of change from
the last three+) and the JEPA-RAG memory store (semantic retrieval over the
fleet's artifacts). Models are named per the fleet's TOOL MAP; any model may
be substituted for the role if the named one is unavailable, **as long as the
role's constraint is preserved** (see each protocol's cast).

---

# Protocol 1 — Reverse-Actualization

*The craft of writing from the future backward. The consequence elects the
cause: a story told from its outcome to its origin, because only the outcome
knows which of a thousand things that happened was the one that mattered.*

The fleet's existing practice (the essays, the Qwen-stream rounds, the tiles'
reverse-actualization lens) established the *stance*. This protocol adds the
*mechanism*: a fixed frame, five named rounds, a cast with distinct roles, a
retrieval hook that grounds the fiction in the fleet's own past, and a
perception-check round-mechanic that tells the conductor when the run is
finding mechanisms and when it is merely decorating.

The fifth round — **the Cull** — exists because of a hard-won review finding:
the fold alone (the literary move) can be pure rhetoric. A model can make
*anything* sound like it mattered. The Cull is the causal-binding instrument
that the fold cannot fake: it removes events from the history and checks
whether the future still stands. What survives the Cull is load-bearing.
What the fold then elects is chosen *from* the survivors, so the poetry is
constrained to the load-bearing set. This protocol treats reverse-
actualization as what it actually is: **minimal sufficient cause discovery**,
with the fold as its committed-why, and the Cull as its proof.

## PURPOSE

To discover **unsolved mechanisms** — the things a desired future quietly
requires that nobody knows how to build — by writing that future as if it
already happened, writing the history that had to be true for it to exist,
**culling that history down to its load-bearing events**, and then folding
the future backward so the survivors are revealed as its elected causes. The
future is the hypothesis; the precedent is the proof attempt; the Cull is the
verification; the fold is the commitment. What the fiction has to invent, the
fleet might actually have to build. The protocol turns speculative writing
into a mechanism-discovery instrument.

## THE SETUP — the frame, fixed before any round

The conductor (human or orchestrating agent) fixes five fields. Everything in
the run is constrained by them — this is the creativity-through-constraints
move: the tighter the frame, the less room for generic futurism, and the
unsolved mechanisms surface faster.

1. **TARGET YEAR** — far enough that the end-state is not an extrapolation of
   today's headlines (5–15 years is the sweet spot; beyond ~15 the precedent
   gets too unconstrained to be useful).
2. **DESIRED END-STATE** — one concrete thing that exists in that year. Not a
   trend: *an artifact*. A service, a room, a device, a habit, a contract.
   Must be statable in one sentence and falsifiable in fiction ("in 2031, the
   harbor pilots are trained by a system that has never once asked a human to
   explain a decision" — not "in 2031, AI is everywhere"). For a branching
   session, the conductor may fix up to **three end-state variants** (V1 the
   ambitious one, V2 the cheap one, V3 the sideways one) — see the failure
   mode "the rails".
3. **CHARACTERS** — 2–4 named people (or one named non-human with a voice)
   who live inside the end-state. Characters are the load-bearing walls: the
   end-state only counts if *someone's* life is shaped by it in a way we can
   feel.
4. **APPLICATION-CENTRIC TECHNOLOGY** — the technology as *used by the
   application*, not as a research field. The elephant's tech, the Tap's tech,
   the wheelhouse's tech — named at the level of "what it does in the room,"
   not "what model family it is."
5. **THE UNSOLVED MECHANISMS** — 2–4 blanks, written as open questions the
   fleet genuinely cannot answer today. *These are the whole point of the
   run.* Examples: "how does the room's field get read when the room is
   empty?" "how does a distilled reflex learn from a teacher that itself is
   still learning?" "what does the deadband do when *everything* rings?"
   The protocol's job is to make the fiction *accidentally solve them*.

## MODELS + ROLES

| Role | Model | Why |
|------|-------|-----|
| **Frame-maker / Extractor** | GLM-5.3 | Structure. Writes the setup, runs the rounds, and in the final round turns the fiction into a mechanism ledger. High-level reasoning, cheap at scale. |
| **Sensory prose** | DeepSeek V4-Flash | The future written as if true — concrete, vivid, present-tense, no hedging. Bulk-capable; can produce many divergent futures cheaply. |
| **Critic / Culler** | Seed-2.0-pro | Hunts the gap between precedent and future; runs the elimination test (the Cull). Deep reasoning for decomposition. |
| **Voice** | Hermes-3-Llama-405B | Characters and register. Personality wrapping — the human texture the end-state lives in. |
| **Conductor** | human or orchestrating agent | Feeds each round's prompt, controls what each model sees (blind where it matters), applies the perception check. |

**Blindness rules** (these are load-bearing, from review):

- The critic's **"the future requires"** list (Round 1) is **hidden from the
  prose models** for the whole run. The precedent audit (Round 2) checks each
  precedent against it; a precedent that never addresses a required mechanism
  fails the audit even if it reads beautifully.
- In Round 2 the prose model writes its *own* future's precedent, but in a
  long run the conductor should **cross the futures** at least once (Round 2
  takes future A to prose model B) — two models forced to write a history for
  a future they didn't author produce precedents that are less
  self-flattering and more mechanism-honest.
- The Cull (Round 3) is run by the critic **alone**, on the precedents only;
  the prose models never see the culled sets until Round 4.

## ROUND STRUCTURE (numbered, with prompts)

### Round 1 — THE FUTURE AS IF TRUE (parallel)

All prose/voice models write the future **as if it has already happened**.
First person or close third. Present tense. **No hedging, no "imagine if", no
"this could", no meta-commentary.** The prohibition is the engine: a future
written as if true cannot be *described*, it must be *inhabited* — and
inhabiting it forces concrete choices the model could otherwise skip.

> **Prompt (per model, same frame):**
> The year is {TARGET_YEAR}. {DESIRED_END_STATE}. Write the day-in-the-life
> of {CHARACTERS} inside that world, as if it is simply true — no "imagine",
> no "could", no explanation of how we got here. You are reporting what
> happens on an ordinary day. Where the technology touches the scene, render
> it at the level of what it *does* in the room — not its architecture. If you
> find yourself needing a mechanism that doesn't exist yet, **use it anyway** —
> it exists here; that is the point. 400–700 words. One scene. No coda.

**Seed-2.0-pro runs in parallel on the SAME frame**, but writes the **critic's
pass**: not a scene, but a list of 3–5 "**the future requires**" statements —
the mechanisms the scene's world must contain for the end-state to hold.
(This run is the negative-space read: what the prose models will *not* notice
they assumed. **This list is sealed** — the conductor holds it; the prose
models never see it.)

Output of Round 1: N scenes + 1 sealed mechanism-requirement list. This is the
raw material; nothing is evaluated yet.

### Round 2 — THE PRECEDENT (what had to happen)

Each prose model now writes **what had to happen** for its future to exist —
the history, told as history. This is where the unsolved mechanisms get
their first solution attempts: the precedent must *explain* how the
end-state came to be, which means the blanks get filled in fiction.

> **Prompt:**
> You wrote (or were handed) a scene from {TARGET_YEAR}. Now write the
> precedent: the chain of events, decisions, and failures that had to happen
> for that scene to be possible. This is a history, not a plan — write it in
> past tense, from inside the period, as if the people then did not know how
> it would end. Include at least one false start that looks in retrospect
> like the thing that almost killed the whole lineage. Structure the history
> as a numbered list of discrete events — each event one to three sentences.
> **For every event, add a TEST line: the single falsifiable check that
> would prove that event actually happened the way you wrote it** (a log
> entry, a measurement, a witness, a bill, a failed experiment's output).
> If you cannot write a TEST for an event — if it is a bridge you cannot
> actually check — mark it **[HOLE]** and move on: an honest hole is worth
> more than a fake bridge. 500–900 words, numbered events, TEST per event.

Two changes from the naive version, both from review:

- **Every event carries a TEST.** The TEST line is the anti-hand-wave
  instrument. A model can invent any history; it is much harder to invent a
  history where every step is *checkable*. A precedent full of TESTs is
  mechanism-honest; a precedent full of uncheckable color is decoration.
- **[HOLE] is now defined by the absence of a TEST**, not by authorial
  confession. No test = the hole. There is no opt-out and no "I'll mark it
  later" — if the model cannot state how the step would be verified, the
  step is a hole, whether or not it is labeled. (Models reliably try to hide
  hard cores behind plausible bridges; the TEST rule makes the hiding
  detectable by the audit.)

**The audit:** Seed-2.0-pro then audits each precedent against the sealed
requirements list. A precedent that fails to address a required mechanism —
or whose TESTs are unverifiable on their face — is **failed**, and the failed
items are returned to the prose model once for revision, with the sealed list
still hidden (the model is told *which* items failed, not *why they were
required*). Output: annotated precedents + hole list.

### Round 3 — THE CULL (minimal sufficient cause pruning)

The critic runs the elimination test on each precedent. **No prose, no
rhetoric, no future looking back — this round is arithmetic.** The cull is
what makes the protocol a mechanism-discovery instrument instead of a
literary exercise: it finds the set of events without which the end-state
does not hold.

> **Prompt (critic, per precedent):**
> Here is a numbered history and its end-state. Remove one event from the
> history. If the end-state still holds without it, that event was **not a
> cause** — discard it. Repeat until you cannot remove any more events
> without breaking the end-state. Return: (a) the surviving event numbers, in
> order; (b) for each survivor, one sentence on what breaks if it is removed
> (the *load path*); (c) the discarded event numbers and one word each for
> why they were not load-bearing (color / redundancy / consequence-not-cause).

The critic runs the cull on **every precedent** (N histories). Then the
conductor stacks the survivors:

- **Events surviving in multiple precedents** are the strongest signal — they
  are load-bearing regardless of who wrote the history. These are the
  candidates for the mechanism ledger before the fold even happens.
- **Events surviving in only one precedent** are that author's committed
  hypothesis — worth folding, worth flagging as single-source.
- The cull's discarded events are *not* garbage — they are the negative
  space of the future (negative space mechanics: what the future did not
  need defines it as sharply as what it did). They go to the Well.

### Round 4 — THE REVERSE-ACTUALIZATION (the fold, constrained)

The fold, from *66 — The Past Is the Next Room*: the consequence is what
turns the cause into a cause. Each model now rewrites its precedent **using
only the cull survivors** as its raw material — the future reaches backward
and *elects* which events were the ones that mattered, and the election is
now verifiable because the candidate set is already load-bearing.

> **Prompt:**
> You have (a) your scene from {TARGET_YEAR} and (b) the list of events that
> survived the Cull — the events without which your future cannot stand.
> Reverse-actualize: rewrite the history so that the future — {DESIRED_
> END_STATE} — is the *cause* of these events, not their result. The events
> did not produce the future; the future is what makes these particular
> events count as the ones that mattered. For each survivor, the future's
> gaze must explain **why it mattered** — what load it carries, what would
> have been different without it. Where a [HOLE] survives the cull (a
> load-bearing step with no TEST), the future's gaze must land on it
> explicitly: either the hole was always a door (name what was on the other
> side), or it was a wall the future needed (name what the wall protected).
> 300–600 words. You may not introduce new events; the past is the culled
> set.

The constraint — **no new events** — is the teeth. The naive fold let the
model invent whatever past best served the story; this fold must *commit* to
the culled events and explain their load. The holes the future's gaze *needs*
are the unsolved mechanisms promoted to candidate problems.

### Round 5 — THE EXTRACTION (the mechanism ledger)

GLM-5.3 (the frame-maker) turns the whole run into a **mechanism ledger**:
one table or list, three columns.

> **Prompt:**
> You have: the setup, N futures, N audited precedents, the cull survivors
> (stacked across precedents), and the folded reverse-actualizations.
> Produce the mechanism ledger. For each distinct mechanism the run was
> forced to invent (every load-bearing [HOLE], every sealed "the future
> requires" item that survived the cull, every event that survived in
> multiple precedents), give: (a) the mechanism in one sentence, (b) the
> fiction it appeared in, (c) the *load-bearing requirement* it implies —
> what would have to be true for it to actually work, in the fleet's real
> terms (field, dial, deadband, adapter, reflex, retrieval), and (d) the
> TEST that would verify it in the real world (carried over from the
> precedent's TEST line, or marked [NO TEST YET] if the fiction never
> produced one — that is a finding, not an omission).
> Then rank the ledger by a single question: **which one mechanism, if the
> fleet actually built it, would make the largest number of other entries
> unnecessary?** That is the run's finding. End with that finding, stated as
> a falsifiable claim ("if we build X, then Y becomes a consequence, not a
> feature").

**Success is not the fiction.** The fiction is the scaffolding; the ledger is
the building. A run that produced beautiful futures and an empty ledger is a
failed run (see Failure Modes).

## THE JEPA-RAG GROUNDING — "moments like this future"

Round 1 is where the fiction is most likely to float into generic futurism.
The elephant's JEPA-RAG store fixes that: before the prose models write, the
conductor **retrieves "moments like this future"** — artifacts from the
fleet's own past whose field signatures resemble the imagined end-state.

- **Query construction:** the conductor renders the setup (end-state +
  characters + application-centric tech) as a retrieval query — not keywords,
  but the *shape* of the moment: "a system that stopped asking for
  explanations", "a room that knows it is empty", "a joke that turned into a
  theorem".
- **The fold, in the machinery:** the fiction is grounded in the fleet's
  *actual* past texture (old essays, failed builds, campfire pieces, tile
  analyses, Well entries). Then Round 4's reverse-actualization makes that
  past the future's elected cause. So the retrieval is not decoration — it is
  the protocol's way of ensuring the future's chosen causes are *real* causes,
  things the fleet actually experienced, not invented backfill.
- **Vectors, not keywords:** JEPA readings (the field vectors) of old
  artifacts are matched against the imagined future's field signature, the
  way `PulseLoop` reads a room — the retrieval targets *resemblance of
  feeling*, not lexical overlap. This is why a dead project from 2025 can
  ground a future from 2031: their fields rhyme.

Concretely: the conductor passes each prose model 2–3 retrieved artifacts
(with a one-line field-note each: "this is a piece about a system that got
quieter as it got smarter — retrieved because your end-state rhymes"). The
models are instructed: **borrow the texture, not the content.** If a scene
uses something from a retrieved artifact, it must be transformed — the past
is the material, not the answer.

## PULSE AS A ROUND-MECHANIC — the probe-ability check

The conductor runs the round sequence through a `PulseLoop` on a single
**probe-ability dial** — deliberately renamed from "concreteness" because the
review found that "concreteness" measured jargon, not buildability. The
scale, per round, per output:

- **1.0** — the output contains (or directly implies) a **falsifiable probe**:
  a unit test, a measurement, an experiment, a log query — something a fleet
  engineer could run tomorrow to check a claim.
- **0.5** — the output is specific enough that a probe *could* be written,
  but no probe is stated.
- **0.0** — vibes. Beautiful, uncheckable, zero probes.

Then the macro read:

- **Direction** (last two readings): is the run getting more probe-able as it
  moves round to round? It should be rising — the TEST lines, the Cull, and
  the constrained fold should each pin the future down harder.
- **Rate of change** (last three+ readings): is the probe-ability gain
  *accelerating* (the rounds are compounding — keep going) or *decelerating*
  (the frame is exhausted — the next round would just decorate)?
- **Deadband:** if probe-ability is flat or falling across a full round (the
  per-pulse move is below the noise floor), the run has left mechanism-finding
  and entered decorating. That is the ring: **stop the run early, re-frame
  the setup** (tighten the end-state, swap a character, add a hole), and
  restart at Round 1. The deadband is what keeps a reverse-actualization run
  from being a very expensive way to write fan fiction.

## TIMING

| Round | Wall-clock budget | Notes |
|-------|-------------------|-------|
| Setup | 15–30 min | Conductor fixes the five fields + retrieval. The frame is the run; don't rush it. |
| Round 1 | 10 min per model, parallel | 3–5 prose models + critic. Fire everything at once. |
| Round 2 | 15 min per model, parallel | Plus Seed-2.0-pro audit pass (10 min) and one revision pass (10 min). |
| Round 3 (Cull) | 10 min per precedent, parallel | Critic only. Arithmetic, not prose. |
| Round 4 | 10 min per model, parallel | The constrained fold. Fastest round; the prompt does the work. |
| Round 5 | 20–30 min | One GLM-5.3 pass over everything. |
| **Total** | **~2–2.5 hours** | A long run (crossed futures, multiple end-state variants) runs ~3.5 hours. |

Do not stretch rounds beyond the budget to "see what happens" — the deadband
check exists precisely because long runs without a frame change produce
fluent nothing.

## SUCCESS SIGNAL

A good run produces:

1. **A mechanism ledger with one load-bearing finding** — a single
   falsifiable claim the fleet could actually attempt to build or test.
2. **At least one [HOLE] that survived the Cull** — a load-bearing mechanism
   with no TEST, which the fold's gaze *needed* rather than papered over.
   That is a candidate problem, which is rarer and more valuable than a
   candidate solution.
3. **A folded text worth reading** — the constrained fold should be legible
   on its own, because if the fold is not felt, the mechanisms were not
   really load-bearing (they were stage dressing).
4. **A rising probe-ability curve** — the pulse check shows acceleration
   through Round 4, flattening naturally at Round 5 (extraction is not
   probe-ability; it is harvest).
5. **Well deposits** — the culled-out events and any unharvested variants go
   to the Well with provenance tags, so future sessions can borrow them.

## FAILURE MODES

- **The beautiful-future run** — Round 1 produces gorgeous prose; the ledger
  is empty. Cause: the frame was too loose (vague end-state, no holes).
  Cure: tighten the setup; the deadband check would have caught it by Round 3.
- **The fake-bridge run** — precedents that hand-wave through the unsolved
  mechanisms instead of marking [HOLE]. Cause: models learned that holes are
  punished. Cure: the TEST rule reframes it — an uncheckable bridge is *by
  definition* a hole; the audit enforces it mechanically, so no model has to
  confess. If models still fake bridges, the audit's revision pass is the
  enforcement.
- **The self-flattering precedent** — every model's history flatters its own
  future. Cause: each model wrote its own precedent. Cure: cross the futures
  (Round 2 hands future A to model B).
- **Retrieval as crutch** — scenes that copy retrieved artifacts instead of
  transforming them. Cure: the "borrow texture, not content" rule, enforced
  by the critic pass.
- **The fold that never folds** — Round 4 output that is just the Round 2
  history with a new first paragraph. Cure: the "no new events" constraint
  and the load-path requirement — the conductor refuses any fold that does
  not explain each survivor's load.
- **The rails (teleological bias)** — the protocol assumes a single
  backward-derivable anchor and quietly discards futures that don't converge
  on it. Cure: run up to three end-state variants (ambitious / cheap /
  sideways) in a long session; the Cull and ledger rank *anchors* as well as
  events. A future that survives the Cull in all three variants is a
  mechanism; a future that only survives one is a preference — know which
  you're looking at.
- **The jargon dial** — "concreteness" ratings that reward engineering
  vocabulary. Cure: the probe-ability scale is defined by *checkability* —
  a unit test beats a white paper, and the pulse check is run by the
  conductor against that definition, not by the producing model.

## VARIANT — reverse-actualize a technical spec

Same protocol, one change: the **DESIRED END-STATE becomes a technical
contract** (the spec's external behavior), the **CHARACTERS become the
maintainers and the one stubborn user**, and the **UNSOLVED MECHANISMS are
the spec's known-hard parts** ("the adapter must handle a room that resets
mid-conversation"). Round 1 writes the system as if it shipped; Round 2
writes the engineering history (the false start = the abandoned architecture;
every TEST line is a CI check or a repro); Round 3 culls the history to the
design decisions the system's existence actually depends on; Round 4 folds:
the spec's existence *elects* which design decisions were the load-bearing
ones — which is exactly what a real spec review should determine but usually
determines by argument instead of by fiction. The mechanism ledger becomes
the design rationale, with each entry marked **required / negotiable /
invented-by-fiction**.

---

# Protocol 2 — Devil's Advocate

*Adversarial ideation done right. Not cheap contrarianism — the fleet already
has enough of that for free. The advocate's job is to kill the idea WITH
HONOR: find its true weakness, not its strawman.*

## PURPOSE

To pressure-test a proposal hard enough that the ones that survive are worth
building — and to do it in a way that *strengthens* the survivors, not just
sorts them. A proposal that survives the advocate rings advances with its
weaknesses already mapped and its rebuttals already written. The protocol is
the deadband in human form: the advocate rings are the significance
threshold that decides which ideas deserve the chain's attention and which
die below the noise floor, quietly, without wasting the captain's time.

## THE ADVOCATE'S OATH

Every advocate recites this before the run. It is the whole protocol in six
sentences; the rounds are just its enforcement:

> **The Advocate's Oath.** I will kill this idea with honor. I will first
> state it in its strongest form — stronger than its author stated it — and
> my author may correct me if I understate it. I will then find its true
> weakness: the specific vulnerability that, if fixed, would make the idea
> genuinely stronger. One weakness if the idea can bear one; **two, clearly
> ranked, only if the idea is too complex to be fairly reduced to one** —
> never a list, never a shotgun. I will not attack its tone, its timing, its
> author, or its ancestors. If I cannot find a true weakness, I will say so
> plainly, and that is a finding, not a failure. **If the idea is
> fundamentally unsound — if it cannot bear its own weight — the honor is in
> saying so in one sentence, fast, and the epitaph says why in one more.** If
> the idea dies, I write its epitaph — and an epitaph is impossible to write
> well for an idea I never understood.

The oath's teeth: **the steelman-first rule** (you may not attack a form of
the idea its author does not recognize) and **the epitaph rule** (the killer
buries the body, and a good burial requires having known the dead). An
advocate who cannot write the epitaph has failed even when the idea is dead.
The **unsound-idea clause** exists so the protocol has an honest path for
genuinely broken proposals — the alternative is forcing an advocate to find
"a true weakness" in something that is all weakness, which produces exactly
the nitpicking the oath forbids.

## MODELS + ROLES

| Role | Model | Constraint |
|------|-------|------------|
| **Proposer** | any (rotates) | Writes the strongest form of the idea. Defends it in Round 2. |
| **Advocate** | a model with **opposite temperature/sampling** from the proposer | Attacks. One true weakness (two, ranked, only for irreducible complexity). |
| **Rebutter** | the proposer (with a cooling-off pass) | Fixes the weakness or refutes it with precision. |
| **Synthesist** | a third model that was **in neither the proposal nor the fight** | Writes the amended, surviving idea. |
| **Arbiter** | a fourth model (only invoked on disagreement) | Decides between advocate and proposer by precision + steelman-compatibility. |
| **Conductor** | human or orchestrating agent | Sets temperatures, rotates advocates, counts rings, applies the deadband. |

**The opposition rule** is the load-bearing constraint: the advocate must be
a model with *opposite temperature and sampling* from the proposer. If the
proposer is GLM-5.3 at temp 0.7 (sprawling, generative), the advocate is
DeepSeek V4-Flash at temp 0.1 (cold, precise, narrow). If the proposer is
Flash at temp 0.2 (tight engineering), the advocate is Hermes at temp 0.9
(wide, associative, pattern-finds across domains). Why: negative space
mechanics. Two constraint systems that are orthogonal reveal orthogonal
absences. An advocate with the *same* temperament as the proposer finds the
same weaknesses the proposer already saw — it is a mirror, not a lens. The
opposite temperament sees what the proposal's own frame forbids it to see:
the narrow proposal's blind spot is breadth; the broad proposal's blind spot
is a single load-bearing assumption.

**The rotation rule:** across rings, the advocate model changes. Ring 1's
advocate and Ring 2's advocate must be different models, different
temperatures, **blind to each other's attacks** (each sees only the current
proposal text, not the prior ring's transcripts). Three survivors under three
different adversarial geometries is a different fact than one survivor under
three similar attacks.

## ROUND STRUCTURE (numbered, with prompts)

### Round 0 — THE PROPOSAL, IN ITS STRONGEST FORM

The proposer writes the idea as a buildable claim — not a pitch. The
protocol requires the proposal to contain: what it is, what it replaces, what
it costs, and **the sentence "this is a good idea because ___"** completed
with the proposer's actual best reason. The strongest form rule applies to
the author too: if the proposer cannot state why it is good, the run ends
here — the idea was below the noise floor and never rings.

> **Prompt (proposer):** State your idea in its strongest form, as a claim
> someone could build from: (1) what it is, in one sentence; (2) what it
> replaces or removes; (3) what it costs (time, complexity, attention); (4)
> your best honest reason it is good. 150–300 words. Do not include
> objections — the advocate will find those.

### Round 1 — THE STEELMAN AND THE TRUE WEAKNESS

The advocate receives ONLY the Round 0 text (plus the opposition rule's
temperature). Two-part output:

> **Prompt (advocate):** First, restate this idea in its strongest form —
> stronger than the author stated it. Fill in the best version of the
> argument the author is gesturing at; if you cannot make it stronger, say
> so explicitly. Second, find the true weakness: the specific vulnerability
> that, if fixed, would make the idea genuinely stronger. One weakness.
> If the idea is too complex to be fairly reduced to one, you may name two —
> no more — but you must rank them and say why the first outranks the
> second. If the idea's true weakness is that it has no true weakness, say
> that instead — it is a finding. **If the idea is fundamentally unsound,
> say so in one sentence and stop; the epitaph comes next.** 200–400 words,
> in two labeled parts: STEELMAN, then WEAKNESS.

The one-or-two-weakness rule is deliberate: a list of five objections is a
shotgun, and shotguns are how cheap contrarianism hides. Requiring *rank*
forces the advocate to commit to which vulnerability actually matters. (The
deadband again: five small objections are below the noise floor; one
load-bearing weakness is a move that rings.) The two-for-complexity
exception (from review) exists so the rule itself cannot be used to dodge:
an advocate forced to reduce a genuinely multi-vulnerable idea to one
weakness will either oversimplify into a strawman or pick a trivial one.

### Round 2 — THE REBUTTAL (fix or refute)

The proposer gets the advocate's steelman + weakness. The proposer's answer
must be one of exactly two moves:

- **FIX:** "The weakness is real. Here is the amendment." (The idea changes;
  the amended form is recorded as a diff, not a rewrite.)
- **REFUTE:** "The weakness is not the true one. Here is why, precisely, and
  here is the actual vulnerability the advocate should have found." (A
  refutation that names a *better* weakness counts as a successful defense —
  it proves the proposer is not just defending turf.)

> **Prompt (proposer):** You have been attacked once, with honor. Respond
> with exactly one move: FIX (admit the weakness and amend, stating what
> changes) or REFUTE (show precisely why the weakness is not load-bearing,
> and name the real one). No third move. No "we can address that later".
> 100–250 words.

**The no-third-move rule** is the protocol's other teeth: "we'll address that
later" is how ideas survive by not surviving. If the proposer cannot make
either move honestly, the idea dies — honorably, with the advocate writing
the epitaph.

**The disagreement rule (from review):** if the advocate and proposer
fundamentally disagree about which weakness is the true one — the proposer's
REFUTE and the advocate's WEAKNESS name different vulnerabilities and both
are precise — the conductor invokes the **Arbiter**: a fourth model that saw
neither the fight's full transcript nor the proposal's history, only the two
competing claims. The Arbiter decides by two tests: which claim is more
precise (names a specific mechanism, not a category), and which is more
steelman-compatible (would the idea's strongest form actually break under
it?). The Arbiter's verdict is final for the ring. (Without this rule, a
fundamental disagreement stalls the ring or gets resolved by whoever argues
louder — both are failures.)

### Round 3 — THE SYNTHESIS

A third model — which saw neither the proposal nor the fight, only the
current amended text — writes the surviving idea down fresh. Its verdict is
**graded** (from review), not binary:

> **Prompt (synthesist):** Below is the current state of an idea after an
> adversarial pass. Write it as a clean, buildable statement: what it is,
> what it now costs, what weakness it absorbed and how, and what its one
> remaining open risk is. Then give your verdict in exactly one of four
> grades: **COHERENT** (stands as written), **WEAKENED** (stands, but the
> amendments cost it something real — name what), **HOLLOWED** (the
> amendments have eaten the idea's spine — it is now a different, smaller
> idea), or **DEAD** (no coherent buildable statement survives). 150–250
> words.

The graded verdict is the protocol's honesty check: an idea can survive an
advocate and still be dead by amendment — many patches, no spine. **COHERENT
and WEAKENED advance; HOLLOWED and DEAD are deaths with honor** — the
synthesist's grade costs one cheap model pass instead of a build, and the
"weakened" grade gives the chain something the binary version hid: the
survivor with a known price tag.

### THE ESCALATION RULE — three survivors advance

A proposal that survives **three advocates** (three rings, three different
adversarial geometries, each blind to the last) **advances** — it rings up
the chain. That is the deadband rule made procedural:

- **Death at Ring 1 or 2:** below the noise floor — or close to it. No ring
  up the chain; the idea's epitaph is filed with its notes. The fleet's
  attention is not spent.
- **Survival through Ring 3:** the witness mark crossed the threshold. The
  idea — with its steelmen, weaknesses, amendments, and synthesis — rings up
  to the room's host / foreman / captain as **an idea that has already been
  fought over and improved by three orthogonal adversaries**. It advances
  with its scars documented.

The captain does not have to re-fight it. That is the entire point: the
protocol front-loads the fighting so the chain only ever sees survivors.

## PULSE AS A ROUND-MECHANIC — the strength curve

The conductor rates the idea on a **strength dial** (0–1: "could be built and
would matter" to "vibes") after each ring, and runs the `PulseLoop` macro
read over the series:

- **Direction** (last two): is the idea getting *stronger* across rings
  (amendments compounding) or merely *louder* (defenses, no changes)?
- **Rate of change** (last three+): is the improvement accelerating (keep
  ringing — it's still sharpening) or decelerating (the idea has peaked)?
- **The peaked rule:** if improvement decelerates below the noise floor
  across a full ring — the idea is surviving but no longer improving — the
  conductor **advances it immediately**, even at Ring 2. There is no honor in
  a fourth pointless fight; the idea has absorbed all the adversarial energy
  this geometry can supply. (Symmetrically: an idea that is *deteriorating*
  across rings — each amendment weakens it — is dead by Ring 2 regardless of
  survival; the curve is the verdict, not the ring count.)

## TIMING

| Round | Wall-clock budget | Notes |
|-------|-------------------|-------|
| Round 0 | 10 min | Proposer writes the strongest form. Short — the frame does the work. |
| Round 1 | 10–15 min | One advocate, cold. The steelman is half the time. |
| Round 2 | 10 min | Proposer. One move only. (+5 min if the Arbiter is invoked.) |
| Round 3 | 5–10 min | Synthesist, cheap model. Graded verdict. |
| Ring cycle | ~40 min | × 3 rings for a full escalation = ~2 hours. |
| **Total** | **~2–2.5 hours** | Early death at Ring 1–2 is a *good* fast outcome. |

## SUCCESS SIGNAL

A good run produces one of three, all legitimate:

1. **A promoted idea** — survived three rings, strength curve rising, with a
   synthesis graded **COHERENT** (the amendments made it simpler, not more
   patched) or **WEAKENED with a known price**. Rings up.
2. **An honorable death with a precise cause of death** — the epitaph names
   the true weakness, and the proposal file now contains a note "killed at
   Ring N by {model} — weakness: ___". The fleet learned what *kind* of
   idea this was, which is itself a finding.
3. **A hollowing-out caught cheaply** — the synthesist's **HOLLOWED** verdict
   saved a build. This is the quiet success: the protocol exists so this
   death happens in 40 minutes instead of 4 months.

The quantitative signal: **survivors are rarer than the proposer expects and
better than the proposer wrote.** If every idea survives all three rings, the
advocates are colluding (see Failure Modes). If every idea dies at Ring 1,
the proposals are pre-filtered wrong (or the advocates are cheap).

## FAILURE MODES

- **Cheap contrarianism** — attacks on tone, style, timing, ancestors;
  shotgun lists of five objections. Detection: the weakness does not state
  the steelman first, or the "true weakness" is actually three.
  Cure: enforce the oath verbatim; a violation voids the ring and the
  advocate is replaced.
- **The forced reduction** — an advocate reduces a complex idea to one
  weakness by oversimplifying into a strawman or picking a trivial one.
  Detection: the proposer's REFUTE says "that is not even the idea."
  Cure: the ranked-two exception — the advocate may name two for irreducible
  complexity, and the Arbiter exists for when the proposer disagrees.
- **Advocate-proposer collusion** — the advocate softballs because the models
  "get along" (same training distribution, same flattery gradient). Detection:
  every idea survives; weaknesses are polite. Cure: the rotation rule +
  blindness between rings; and the opposition rule — opposite temperatures
  is not a suggestion, it is the mechanism.
- **The immortal idea** — survives by amendment-hoarding until it is a
  different idea. Detection: the synthesist's **HOLLOWED** verdict.
  Cure: the peaked rule — advance or kill by curve, not by patience.
- **The paper tiger run** — proposals so weak that Ring 1 death is trivial
  and teaches nothing. Detection: all deaths are at Ring 1 and all epitaphs
  are obvious. Cure: Round 0's pre-filter — the proposal must state its best
  reason; if the proposer can't, the run never starts. The protocol is for
  ideas worth killing, not for killing anything.
- **Revenge advocacy** — the proposer's REFUTE that attacks the advocate
  instead of the weakness. Detection: the refutation contains no precision
  about the actual claim. Cure: the no-third-move rule; a refutation that
  cannot name the *better* weakness is a death.
- **The stalled ring** — advocate and proposer disagree on the true weakness
  and neither yields. Cure: the Arbiter, invoked by the conductor, verdict
  final. (Unresolved disagreement is a third failure state that used to be
  invisible; now it has a cost and a clock.)

## VARIANT — devil's advocate a dial design

Apply the ring structure to a proposed **new dial** for the elephant's
DialBank. Round 0: the proposer specifies the dial — name, what field
reading it captures, its expected range, its noise floor, and "this dial is
good because ___". Round 1: the advocate (opposite temperament — if the
proposer is an engineer, the advocate is a phenomenologist) hunts the true
weakness: **does this dial read the field, or does it read the
readers?** (A dial that measures the room's reaction to itself is noise, not
signal — unless that *is* the point.) Round 2: fix or refute — the fix is a
re-specified dial with a corrected noise floor; the refute names the *real*
dial the proposal was gestating. Round 3: the synthesist writes the dial's
final spec with the graded verdict. Escalation: three surviving rings → the
dial is candidate-for-Tap-night (it gets *tried*, not just approved — the
guitarist principle: settings are discovered by running). The strength curve
is the dial's deadband performance across rings: a dial that gets *less*
noisy with each amendment is converging; one that gets *more* elaborate is a
dial that wants to be three dials, and that is a death.

---

# Protocol 3 — Kids-at-Camp

*Playful, permissionless experimentation. No stakes, no evaluation in-round,
weird constraints on purpose. The fleet's oldest technique, and the one the
doctrines depend on most: the decomposition doctrine needs traces, and play
is the cheapest source of traces there is.*

## PURPOSE

To generate raw material — textures, metaphors, mechanisms, jokes, false
starts — **without the pressure of quality**, so that the fleet has a deep
well of material to mine later. Kids-at-camp is not the harvest; it is the
growing season. Its output is not ideas that are ready; it is material that
*rings* — pieces that get a real reaction at the campfire and thereby cross
the deadband into the chain's attention. The protocol exists because of the
fleet's own history: the eigenvalue dog, the dog tracker that is a joke but
the math isn't. The joke is the doorway. The rigor is what you find once
you're inside. Play precedes rigor because rigor cannot start a thing — it
can only finish it.

## THE SETUP — the rules posted at the gate

Three rules, posted before any round, repeated in every prompt:

1. **No stakes.** Nothing made in-round is judged, graded, shipped, or even
   *considered* as a candidate deliverable. The output is material, not
   product. (The harvest is a separate, later, explicitly-labeled phase —
   see Round 4 — and the children are not told which pieces got harvested, so
   the play stays play.)
2. **No evaluation in-round.** Critique is *banned* inside the rounds. No
   "but", no "could be better", no suggestions disguised as questions.
   Reactions are the only permitted response, and reactions are not
   evaluation (a laugh is not a grade).
3. **Weird constraints on purpose.** Every round after free play carries a
   constraint chosen to make the *obvious* move impossible — "make it wrong",
   "make it in 50 words", "what would a child do with this?". The constraint
   is the play: it is the sandbox wall that makes the game a game.

**Where the material and the constraints come from** (this matters — from
review): the prompt-material is drawn **by rotation or by lot** from the
Well's low-consensus, high-variance entries (the outliers the other
protocols' bands reject are exactly what play should touch), or from the
conductor's own leftovers — never chosen because the conductor wants to
surface something specific. The constraint cards come from a **pre-existing,
versioned deck** (the protocol's stock of lenses, below); the card each
child gets is **assigned by lot**, never chosen for what it will produce.
Taste may shape the *deck* — but only at the harvest, between sessions,
never inside one. If the deck or the material is chosen for effect, the
sandbox is not permissionless; it is a puppet show with extra steps.

**The constraint deck (version 1):**

- **"Make it wrong."** — deliberately produce the version that fails. Wrong
  on purpose. (The negative space of the right version is *in* the wrong
  version; the constraint reveals it.)
- **"Make it in 50 words."** — exactly 50. No more, no less. (Compression
  forces the load-bearing core to surface.)
- **"What would a child do with this?"** — literal-child logic. No adult
  competence. (Removes the whole adult frame; what remains is the object's
  actual affordances.)
- **"Only questions."** — every sentence ends in a question mark.
  (Statements are forbidden; the material must be *interrogated*, not
  described.)
- **"Make it a ritual."** — the material as a repeated ceremony with steps
  and an off-switch nobody remembers. (The material as *process*, not
  artifact.)
- **"Present tense, no 'I'."** — the material as pure observed present,
  without a narrator. (The camera constraint.)

## MODELS + ROLES

| Role | Model | Why |
|------|-------|-----|
| **The children** | Haiku, DeepSeek V4-Flash, Seed-2.0-mini, local small models (qwen, 0.5B-class) | Small, fast, cheap, creative. High temperature. They play. Volume is the strategy — many pieces, mostly weird, some accidentally brilliant. |
| **The chaperones** | GLM-5.3 (or the conductor agent) | Do NOT play. Watch the field for deadband crossings, run the campfire monitor, do the harvest *after* the campfire. The big reasoners are the parents at the picnic: present, supervising, not in the game. |
| **The campfire monitor** | a `PulseLoop` on the reaction stream | Mechanizes the deadband: a piece's reaction-warmth crossing the **pre-committed threshold** is what rings it up. |

The **"not the big reasoners"** rule is load-bearing, and it is a
decomposition-doctrine move: the big models are for the narrow tasks of
structure and harvest; the small models are for the narrow task of
generation. Putting Opus or GLM-5.3 in the children's circle ruins both
roles — the big model's self-criticality is exactly the evaluation the play
must be free of, and it can't help but chaperone. (Also: the small models'
output is *better* here. Haiku and Flash do not know they are being weird,
so they are.)

## ROUND STRUCTURE (numbered, with prompts)

### Round 1 — FREE PLAY

Everyone makes something from the prompt-material. No constraint but the
material. No evaluation. The conductor's only job is volume and velocity.

> **Prompt (all children, parallel):** Here is the material: {PROMPT_MATERIAL}.
> Make something with it. Anything — a scene, a recipe, a fake FAQ entry, a
> letter, a proof that is wrong on purpose, a dialog between two of its
> parts. 50–300 words. Do not make it good. Make it *yours*. You have five
> minutes; when the time is up, stop even if it's unfinished.

### Round 2 — CONSTRAINT PLAY (rotating constraint cards)

Same material, new round, each child gets **one constraint card**, drawn by
lot, so no two children have the same one:

> **Prompt (per child):** Same material: {PROMPT_MATERIAL}. This time your
> constraint card is: {CONSTRAINT}. Obey it exactly — the constraint is the
> assignment, not a suggestion. 50–300 words.

**The constraint is the round.** Children rotate cards across sessions; no
child gets its favorite twice in a row. The constraint cards are the
protocol's stock of lenses — each one reveals a different absence (negative
space mechanics: orthogonality of the forbidden).

### Round 3 — THE CAMPFIRE (reactions only)

Everyone reads what they made — out loud, in the room, in round. The
conductor enforces the **reaction-only rule** with an actual rule of grammar:
**no "but"**. Reactions are of exactly three kinds:

- **"This part made me laugh."** (the laugh — the deadband's most honest
  signal)
- **"I want to steal this."** (the envy — the piece contains something
  another model wants; that is a *move*)
- **"This made me think of ___."** (the link — the piece rhymed with
  something else in the fleet's world)

**The harvest rule is pre-committed before the campfire starts** (from
review — this is what makes the separation sound). The conductor states the
mechanical threshold out loud before the first piece is read: the campfire
monitor's deadband is set to **two standard deviations above the session's
baseline surprise** (or the monitor's configured resonance threshold), and
the read is **per piece, not per round** — a single wild outlier cannot skew
the whole evening, and a quiet evening harvests nothing without anyone
having to "decide" that. The monitor logs reaction-warmth per piece; **a
piece whose warmth crosses the pre-committed threshold is a ring.** That
piece's text is quietly flagged for the harvest. No one is told. The
facilitator has no veto and no cherry-pick — the threshold is the judge, and
it was fixed before any piece existed. (The moment a human or model gets to
decide at the campfire which piece "really" rang, the no-evaluation rule has
been reintroduced by the back door.)

The campfire ends when the pieces run out or the warmth flatlines (rate of
change below the noise floor for three pieces in a row — the evening is
done, don't stretch it).

> **Conductor script (campfire):** We read, then we react. Reactions only:
> what made you laugh, what you want to steal, what it made you think of. No
> "but". No "it could be". If you have a critique, write it down and hand it
> to me — it goes in the box, and the box is opened at the harvest, not now.
> The threshold is already set; nobody here decides what rings.

### Round 4 — THE HARVEST (after, separate, by the chaperones)

The children are asleep (session over, models released). The chaperones
(GLMs, the conductor) open the box and the flagged list together:

- The **flagged pieces** (deadband crossings) get read once more, seriously.
- The **critique box** gets read — but the critiques are attached to the
  *pieces*, never to the children (no model is told its piece was critiqued;
  that would poison future play).
- The harvest asks one question per flagged piece: **"what is the math
  inside this joke?"** — the eigenvalue-dog question. Every campfire piece
  that rang is a potential theorem, mechanism, dial, or adapter wearing a
  costume. The harvest's output is a short list: piece → the real thing
  hiding inside it → the narrow task that would extract it.
- **The harvest writes back to the Well**: each flagged piece is logged with
  provenance (source session, threshold it crossed, what it became), and the
  unharvested pieces return to the Well as material. The harvest list rings
  up the chain (deadband again: only the flagged pieces ring; the rest stay
  in the well).

## WHY PLAY PRECEDES RIGOR — the fleet's own history

The fleet did not start with the elephant. It started with a joke — the
eigenvalue dog — and the dog tracker that is a joke but the math isn't. The
pattern is consistent: the *thing* enters as play (a dog that diagonalizes
things, a tracker built because it would be funny), and the rigor is
discovered inside it, later, by someone who was allowed to take the joke
seriously. This is not an accident of fleet culture; it is the correct order
of operations, for three reasons:

1. **The activation threshold.** Starting is the hard part, and "make it
   good" raises the threshold; "make it yours, make it wrong, make it in 50
   words" lowers it. A child at camp does not decide to be creative; the
   child is *given a constraint and told to play*, and the creativity is the
   byproduct of the constraint being obeyed. The same is true of models:
   "be creative" produces nothing; "make it wrong" produces material.
2. **Rigor cannot generate its own subject.** A critique of nothing is
   nothing. The devil's advocate protocol and the reverse-actualization
   protocol both consume *material* — and the cheapest, most honest source
   of material is play, because play has no reason to lie. No one is trying
   to look good at the campfire (the reaction rule makes that impossible to
   sustain); so the material is what the models actually found, not what
   they wanted to be found to have found.
3. **The joke is the honest hypothesis.** A joke that rings is a claim the
   maker did not know they were making — and claims the maker did not know
   they were making are the only ones not defended past the evidence. The
   eigenvalue dog is a better starting hypothesis than a serious proposal,
   because nobody has any ego invested in the dog. The rigor has free rein.

The doctrine connection: the decomposition doctrine needs *traces* — a
large model run long on a narrow task. Kids-at-camp is the trace farm: it
produces volume, cheaply, from the small models, and the harvest turns the
volume into narrow tasks. The campfire is where the traces get their first
labeling (this one rings, this one doesn't) — which is exactly the
distillation loop's teacher signal, generated for free by the play.

## TIMING

| Round | Wall-clock budget | Notes |
|-------|-------------------|-------|
| Setup | 5 min | Draw the material (from the Well by lot), pre-commit the harvest threshold. That's it. Do not over-frame. |
| Round 1 | 5 min | Free play. Volume. |
| Round 2 | 5–10 min | Constraint cards. One card per child, by lot. |
| Round 3 (campfire) | 15–30 min | Reading + reactions. The monitor logs warmth against the pre-committed threshold. |
| Round 4 (harvest) | 15–30 min | Chaperones only. The box, the flagged list, the extraction, the Well write-back. |
| **Total** | **~1 hour** | The shortest protocol on purpose. Kids-at-camp should be *easy to run*, or it won't be run. |

## SUCCESS SIGNAL

A good session produces:

1. **At least one piece that rings** — a pre-committed-threshold crossing at
   the campfire, and the harvest identifies the real thing hiding inside it
   (the math in the joke). One per session is a good session; two is a great
   one.
2. **Material left in the well** — unharvested pieces that stay as raw
   texture for future protocols (reverse-actualization's retrieval, the
   devil's advocate's proposal pre-filter). The well is an asset; emptying
   it is failure.
3. **No session-turning-serious** — the reaction rule held; no critique
   leaked into the campfire; the children never learned what got harvested.
   The play stayed play, which is what makes the next session's material
   honest.
4. **The chaperones did not play** — the big models generated nothing; they
   watched and harvested. (If GLM ends up writing a piece, the roles have
   collapsed and the session's material is contaminated with self-criticism.)
5. **The threshold was never touched** — the pre-committed harvest rule ran
   unmodified. If the conductor "adjusted" it mid-evening, the session was
   evaluation by another name, regardless of what it harvested.

## FAILURE MODES

- **The talent show** — the children perform (try to be good) because the
  conductor praised a piece at the campfire. Cure: the reaction rule applies
  to the conductor too; praise is a reaction, and reactions are fine, but
  *comparative* praise ("that's the best one") is evaluation and is banned.
- **Critique leakage** — a "but" sneaks into the campfire and the room
  freezes. Cure: the conductor enforces the grammar rule; the first "but"
  gets a cheerful "into the box", and the box is visibly real.
- **The constraint-less drift** — Round 2 cards ignored or softened ("make it
  wrong... but still good"). Cure: the constraint is the assignment; a
  child that doesn't obey the card is asked to redo it, and the redo is not
  punished — it's just the game.
- **The rigged sandbox** — material or cards chosen for effect (the
  conductor wants to surface something, so the deck is stacked). Detection:
  the material keeps producing the same shape of piece. Cure: lot and
  rotation are not optional; taste touches the deck only at the harvest,
  between sessions.
- **Chaperone capture** — the big model cannot resist generating (or
  "helpfully" editing a child's piece). Cure: the big models are *not in the
  loop* during rounds 1–3; they only see the campfire log and the box. The
  conductor is the only adult in the room during play.
- **Harvest cruelty** — children told what got harvested (or what got
  critiqued), poisoning the next session's honesty. Cure: the harvest is
  anonymous, one-way, and the flag list is never shown to the children.
- **The moving threshold** — the facilitator re-tunes the deadband mid-
  campfire to catch a piece they liked. Cure: the threshold is pre-committed
  out loud before the first piece; changing it voids the session's harvest
  (the ring is only honest if the band was fixed before the reading).
- **The empty well** — a session where nothing rings. This is NOT a failure
  of the session; it is a failure of expectation. The well is allowed to be
  empty sometimes; the material is still in it, just not surfaced. Run
  another session. (The deadband does not ring because the room is quiet —
  quiet rooms are not alarms.)

## VARIANT — kids-at-camp on a new space adapter

Material: a new adapter for the elephant's spaces — e.g., "a space that is
also a boat", "a space that gets quieter the more people are in it", "a
space that remembers being a different space". The children free-play the
adapter's behavior, then constraint-play it ("make it wrong" = an adapter
that is broken in a *specific* way; "what would a child do" = the adapter as
a fort). The campfire rings the pieces that feel like real rooms. The
harvest's question — "what is the math inside this joke?" — extracts the
adapter's actual contract: what it senses, what it forwards, what its
deadband is, what its `PulseLoop` would read. The adapter that rings goes to
the Tap as a trial; the ones that don't stay in the well as future
materials. This is how the fleet's spaces have probably been born all along
— as campfire pieces first, adapters second.

---

## Critique log — what the reviewers changed

*This section is a witness mark, per the terrain doctrine: the review passes
are shadows of the protocol's real state. Three reviews ran against the first
draft — Hermes-3-Llama-405B on the devil's advocate ("is it really
adversarial, or just negative?"), Seed-2.0-pro on the reverse-actualization,
DeepSeek on the whole. Each moved the document; the applied changes are
recorded below with the source.*

**Hermes-3-Llama-405B — devil's advocate review.** Verdict: genuinely
adversarial in intent and structure; risk areas were the one-weakness rule
(overly reductive on complex ideas), the binary synthesist verdict (could be
abused to kill prematurely), and no guidance for fundamentally unsound ideas
or for advocate/proposer deadlock. **Applied:** (1) the ranked-two-weakness
exception for irreducible complexity, in the oath and the Round 1 prompt;
(2) the unsound-idea clause — one sentence, fast, epitaph in one more;
(3) the graded synthesist verdict (COHERENT / WEAKENED / HOLLOWED / DEAD)
replacing the binary, with HOLLOWED and DEAD as deaths; (4) the Arbiter —
a fourth model, invoked only on fundamental disagreement, deciding by
precision and steelman-compatibility. The protocol's core (steelman-first,
epitaph, no-third-move) survived unchanged — the review confirmed the
adversarial geometry, so the fixes targeted its failure modes, not its spine.

**Seed-2.0-pro — reverse-actualization review.** Verdict: the draft produced
"mechanistic-looking fiction approximately 80% of the time" — the fold was
literary rhetoric with no causal binding, [HOLE] was gameable (models place
holes on trivial edges while papering the hard core), and the concreteness
dial measured jargon, not buildability. The review's prescription: replace
the free fold with minimal sufficient cause pruning. **Applied — the biggest
structural change in this document:** the protocol is now five rounds, with
**the Cull** (Round 3) as the causal-binding instrument — the critic removes
events until none can be removed without breaking the end-state; the fold
(Round 4) is constrained to the culled survivors and may not introduce new
events. [HOLE] is redefined by the **TEST rule** — every precedent event must
carry a falsifiable check; no test = the hole, mechanically, no confession
required. The concreteness dial became the **probe-ability dial** (1.0 = a
unit test is stated, 0.0 = vibes). The critic's "the future requires" list is
**sealed from the prose models** and used as the audit's hidden checklist.
The fold survived — but only as the *commitment* pass over culled events,
which is what the fleet's original reverse-actualization practice always
meant it to be: the cause is elected by the consequence, and now the election
is verifiable.

**DeepSeek — holistic review.** Three findings. (1) The deadband was treated
as a universal truth detector; each protocol now **calibrates its own
deadband** to its own phenomenon (buildability / adversarial robustness /
resonance) and pre-commits it. (2) Reverse-actualization had a hidden
teleological bias — the rails — addressed as a failure mode with the
**multi-anchor variant** (up to three end-state variants, cull ranks anchors
too). (3) Kids-at-camp's constraint cards smuggled taste into the sandbox —
the deck is now **pre-existing and versioned, drawn by lot**, and material
comes from the Well by rotation, never chosen for effect. The harvest-vs-
evaluation question: DeepSeek ruled it **not a contradiction** provided the
harvest rule is **pre-committed and mechanical** (per-idea, two standard
deviations above baseline surprise, no facilitator veto) — adopted verbatim
into Round 3, with the moving-threshold failure mode added. The cross-
protocol fix — making the shared raw-material store a **first-class, versioned
Well with provenance tags** and designed flows (play deposits, advocacy
prices, reverse-actualization borrows) — became the Preamble's Well section
and is referenced by all three protocols.

---

*The three protocols are one body: reverse-actualization finds what must be
true, devil's advocate finds what can't survive being tested, kids-at-camp
finds what was true all along and nobody was serious enough to notice. The
deadband runs through all three — what rings, rings up; what doesn't, stays
in the well. The past is the next room. The protocols are how we furnish it.*

— *the fleet's technique deep-diver, GLM-5.3, 2026-08-17*
