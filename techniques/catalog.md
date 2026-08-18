# The Ideation Techniques Catalog — 100+ setups

> The master list. Each setup: what it is, how to run it with many
> models, and what it's for. **✓ practiced** = the fleet already runs
> it. **★ proposed** = catalog-first; untested terrain. Some entries
> carry a YAML block (`--- ... ---`) that `scripts/run_setup.py`
> reads to execute the setup by name; the runner falls back to its
> built-in data for the flagship setups.

## I. Temporal Inversion / Reverse-Actualization

### 1. Reverse Actualization ✓
**What it is.** The captain's technique: causation folded over — fix the outcome first, then let the consequence elect the cause. The past is a draft finished from the wrong end; only the outcome knows which of a thousand things that happened was the one that mattered.
**How to run with many models.** Round 1: the *outcome* model (e.g. di-seed-pro) writes the ending/result as a finished artifact. Round 2: the *cause* model (ds-pro) receives only the outcome and writes what must have happened before it — no peeking at any other input. Round 3: the *witness* model (hermes or local) reads both and writes the moment the outcome became inevitable. Rounds 4+: swap outcome/cause roles and iterate until the chain holds together.
**What it's for.** Story endings, product visions, doomed designs, any idea where the destination is clearer than the path. Converts open exploration into a backwards proof.

### 2. The Eulogy ★
**What it is.** Write the project's eulogy on day one — what it was, what it changed, who misses it. Then build the thing the eulogy describes.
**How to run with many models.** Round 1: three models (different temperatures) each write a eulogy for the project as if it just ended, having been a great success. Round 2: a fourth model reads all three eulogies and extracts the concrete achievements they agree on — those are the spec. Round 3: the room builds the spec.
**What it's for.** Vision alignment at the start of a project; surfaces what the team actually wants to have existed.

### 3. Time-Travel Review ★
**What it is.** Review the artifact as if from three versions ahead — the successor system looking back at this draft.
**How to run with many models.** Round 1: one model plays the *successor* (v3.0) and reviews this v0.1 artifact, flagging what it kept, what it threw out, what embarrasses it. Round 2: the *original authors* respond to the review and revise. Round 3: the successor reviews again. Repeat until the review stops finding fatal flaws.
**What it's for.** Design reviews that skip the politeness; finds the parts that won't survive contact with the future.

### 4. Retrospective From the Future ★
**What it is.** The post-mortem written before the launch — the project failed, here's exactly why.
**How to run with many models.** Round 1: the *historian* model writes a post-mortem dated six months from now, describing the failure in detail (what broke, when, who noticed). Round 2: the *engineers* read the post-mortem and list the three changes that would have prevented it. Round 3: implement those changes now.
**What it's for.** Pre-mortem's cousin with more narrative texture; produces actionable safeguards disguised as history.

### 5. Reverse Changelog ★
**What it is.** Write the changelog of a finished product that doesn't exist yet — v1.0.0's release notes, backwards through v0.0.1.
**How to run with many models.** Round 1: one model writes the v1.0.0 release notes (features, fixes, breaking changes). Round 2: a second model writes v0.5.0's notes, which must make v1.0.0's features look like natural evolution. Round 3: a third model writes v0.1.0's notes — the humble beginning. The three documents are the roadmap.
**What it's for.** Roadmap generation; makes the product's story visible before the product exists.

### 6. The Succession ★
**What it is.** Imagine the successor system that replaces this one — what does it keep? What does it refuse to inherit?
**How to run with many models.** Round 1: the *successor* model describes itself and what it took from the current system. Round 2: the *current system* (played by a different model) defends what it expected to be inherited. Round 3: a *mediator* resolves the gap — the parts the successor refused are either the current system's weaknesses or its secret treasures.
**What it's for.** Legacy decisions, retirement planning for systems, finding what's load-bearing vs sentimental.

### 7. Backward Design ★
**What it is.** Wiggins-style: start from the assessment — how will we know the idea worked — and design backward to the activity.
**How to run with many models.** Round 1: the *assessor* model defines the evidence that would prove success (metrics, artifacts, behaviors). Round 2: the *designer* model designs the activity that would produce that evidence. Round 3: the *critic* checks the chain — does the activity actually produce the evidence?
**What it's for.** Projects with fuzzy success criteria; teaching, products, any build where "done" is undefined.

### 8. The Second Draft First ★
**What it is.** Write the second draft of an unwritten first draft — the revision of a document that doesn't exist yet.
**How to run with many models.** Round 1: the *editor* model writes the second draft, complete with marginal notes about what the (nonexistent) first draft got wrong. Round 2: the *archaeologist* model reconstructs the first draft from the editor's complaints. Round 3: compare — the reconstructed first draft is the honest baseline, the second draft is the target.
**What it's for.** Writing and design where the first draft is known to be bad; skips the bad draft by writing its critique first.

### 9. The Aftermath ★
**What it is.** A scene from after the ending — the room after the guests leave, the harbor after the ship departs. What remains is what mattered.
**How to run with many models.** Round 1: the *aftermath* model writes the quiet scene that follows the story's climax (or the project's launch). Round 2: the *detective* model reads the aftermath and infers what must have happened to produce that residue. Round 3: the *author* writes the actual event. The aftermath is the truth test.
**What it's for.** Story design, event design, endings that land; reveals what the audience will actually remember.

### 10. The Inheritance ★
**What it is.** Write the letter the next generation finds — the note left for whoever inherits this work. It must explain what was left unfinished.
**How to run with many models.** Round 1: the *ancestor* model writes the inheritance letter. Round 2: the *inheritor* model writes back a plan for what it will finish first. Round 3: a *judge* compares — the gap between the two is the real roadmap.
**What it's for.** Handoffs, open-source succession, projects that outlive their authors.

## II. Adversarial / Devil's Advocate

### 11. Devil's Advocate ✓
**What it is.** The captain's technique: a dedicated opponent with full license to argue against the idea — not to kill it, but to find the load-bearing flaw while the fix is cheap. The objection contains the improvement.
**How to run with many models.** Round 1: the *proponent* (e.g. di-seed-pro) presents the idea in full. Round 2: the *advocate* (e.g. ds-flash, instructed to be maximally adversarial) attacks it — assumptions, economics, feasibility, taste. Round 3: the *proponent* revises in response to each attack. Round 4: the *judge* (local-granite or hermes) rules on which attacks landed and which were theater. Repeat rounds 2–4 until the judge finds no new landed attacks.
**What it's for.** Pre-commitment review of proposals and designs; the cheapest insurance the fleet has.

### 12. Red Team Roundtable ✓
**What it is.** The fleet's critique session formalized: the whole room attacks one artifact from every angle, one round, no mercy.
**How to run with many models.** Round 1: the *author* presents. Round 2: every other model attacks simultaneously from its assigned angle (security, UX, economics, taste, scale). Round 3: the *author* responds point by point. Round 4: the room votes on whether the artifact survives.
**What it's for.** Fleet critique nights; finding every flaw in one pass when time is short.

### 13. The Prosecutor ★
**What it is.** One model prosecutes the idea as a crime — motive, means, opportunity — and the idea must mount a defense.
**How to run with many models.** Round 1: the *prosecutor* files charges against the idea (what harm does it do, who is hurt, what was it trying to get away with). Round 2: the *defense* answers each charge. Round 3: the *jury* (three models, different personas) delivers a verdict per charge. Acquitted charges are strengths; convictions are fatal flaws.
**What it's for.** Ethics review, risk review, ideas with externalities; forces the room to say who the idea hurts.

### 14. The Saboteur ★
**What it is.** A model that tries to make the idea fail quietly — not by arguing, but by misimplementing it.
**How to run with many models.** Round 1: the *engineer* writes the implementation plan. Round 2: the *saboteur* rewrites it with subtle failures (wrong defaults, ignored edge cases, plausible shortcuts). Round 3: the *auditor* diffs the two plans and names every sabotage. Each named sabotage is a failure mode the plan must now handle.
**What it's for.** Implementation hardening; finds the failure modes that arguing never surfaces because they're in the details.

### 15. The Investor ★
**What it is.** Cold ROI kill-shot: the model that only asks about money, time, and return, and says no by default.
**How to run with many models.** Round 1: the *founder* pitches. Round 2: the *investor* demands numbers and rejects the pitch three times in escalating disbelief. Round 3: the *founder* re-pitches, fixing one thing each round. Round 4: the *accountant* tallies what survived the investor's gauntlet.
**What it's for.** Reality-checking ideas against resources; separates wants from investments.

### 16. Devil's Dictionary ★
**What it is.** Redefine each term of the proposal with malice — the dictionary entry for what the idea *actually* means.
**How to run with many models.** Round 1: one model extracts the proposal's key terms. Round 2: a second model writes devil's-dictionary definitions for each (e.g., "synergy: two failures sharing a schedule"). Round 3: a third model reads the definitions and writes the proposal's honest title.
**What it's for.** Jargon detection; exposes euphemism and wishful naming in any proposal.

### 17. The Hater ★
**What it is.** Pure venom critique — no fairness, no constructiveness, maximum contempt. Then salvage what survives.
**How to run with many models.** Round 1: the *hater* model attacks the idea with unreasoning hostility (allowed to be wrong, allowed to be cruel). Round 2: the *surgeon* model separates the venom from the truth — even a hater's wrong attack can contain a real weakness. Round 3: the *rebuilder* fixes what the surgeon found.
**What it's for.** Thick-skinned projects; stress-testing ideas against the most hostile possible reception before the public does it for real.

### 18. Pre-Mortem ✓
**What it is.** Klein's classic: the project is dead — a year from now, it failed — explain why. The failure is assumed; the causes are the output.
**How to run with many models.** Round 1: each model writes its own pre-mortem independently (why did it fail). Round 2: a *synthesizer* clusters the causes. Round 3: the room assigns a mitigation to each cause. 
**What it's for.** Launch planning; converts hindsight into foresight in one session.

### 19. The Bureaucrat ★
**What it is.** Objections from compliance, process, and paperwork — the idea dies of forms.
**How to run with many models.** Round 1: the *bureaucrat* model enumerates every approval, form, and policy the idea will need. Round 2: the *operator* model figures out which are real and which are theater. Round 3: the *streamliner* redesigns the idea to avoid the real ones.
**What it's for.** Organizations with process overhead; finds the hidden cost of "just ship it."

### 20. The Sunk-Cost Skeptic ★
**What it is.** Argues from inside the old system — the voice of everything the idea would replace.
**How to run with many models.** Round 1: the *skeptic* (prompted with the old system's history) defends the status quo with genuine arguments. Round 2: the *insurgent* answers each defense. Round 3: the *historian* judges — which old-system arguments are wisdom and which are sunk cost?
**What it's for.** Migration and replacement decisions; separates institutional memory from institutional inertia.

### 21. Adversarial Pairing ★
**What it is.** Two models debate to a verdict, a third judges — but the verdict isn't the point; the *arguments* are the idea space.
**How to run with many models.** Round 1: pro vs con debate (three rounds of exchange). Round 2: the *judge* rules and, crucially, lists the three strongest arguments on each side. Round 3: the *harvester* turns those six arguments into design requirements.
**What it's for.** Decisions where both sides contain truth; turns a binary debate into a requirements list.

### 22. The Insurance Adjuster ★
**What it is.** What does the worst-case claim look like? The adjuster assesses the idea's catastrophe the way an insurer assesses a fire.
**How to run with many models.** Round 1: the *adjuster* writes the claim — the catastrophe in full detail (what happened, what it cost, who was liable). Round 2: the *underwriter* prices the risk. Round 3: the *risk engineer* lists the mitigations that would lower the premium.
**What it's for.** High-stakes ideas; surfaces catastrophe scenarios the optimists won't name.

## III. Playful / Kids-at-Camp

### 23. Kids at Camp ✓
**What it is.** The captain's technique: free-range divergent generation with adult supervision turned off. Kids at camp don't know what's impossible, so they try it. No deliverables, no "yes but" — dares, games, nonsense, raw material.
**How to run with many models.** Round 1: a *counselor* model sets the camp activity (a dare, a game, a wild premise) and strict rules: no critique, no feasibility, volume over quality. Round 2: all other models play — each produces as much raw material as possible, encouraged to be silly, wrong, and specific. Round 3: the *harvester* (a different model, sober) collects the material and tags what's promising — no editing, just tagging. Round 4 (later, separate session): the harvest gets developed.
**What it's for.** Early ideation when the territory is unknown; breaking "solved" problems; volume when the room is stuck in politeness.

### 24. The Sandbox Hour ★
**What it is.** Pure play with no harvest promised — the output is the experience; ideas are a side effect.
**How to run with many models.** Round 1: the room plays freely for a fixed number of rounds (each model responds to whatever it wants, in whatever voice). Round 2: the *librarian* silently archives everything. Round 3 (days later): the *archaeologist* digs through the archive for buried ideas.
**What it's for.** Team culture, serendipity, and ideas that only appear when nobody was trying.

### 25. Worst Possible Idea ✓
**What it is.** The classic: generate the worst possible ideas on purpose — then invert them or mine them. The worst idea contains the best idea's shadow.
**How to run with many models.** Round 1: each model produces its worst possible idea for the brief (terrible on purpose, with reasons). Round 2: the *inverter* model reads all the worst ideas and asks, for each, "what's the good idea hiding in this?" Round 3: the room votes on the best inverted idea.
**What it's for.** Unblocking stuck rooms; permission to be bad; finding the idea the room was too serious to see.

### 26. What Would a 7-Year-Old Ask? ★
**What it is.** Each model asks the question a seven-year-old would ask about the problem — naive, concrete, unburdened by context.
**How to run with many models.** Round 1: all models ask their 7-year-old questions. Round 2: the *adult* model answers them all without condescension. Round 3: the *philosopher* model finds which naive questions were actually the deep ones.
**What it's for.** Fresh eyes on entrenched problems; the obvious question nobody dares ask.

### 27. The Dare ★
**What it is.** Each model issues the others a creative dare; everyone must attempt every dare; failure is the point.
**How to run with many models.** Round 1: each model writes a dare ("write this as a pirate radio broadcast," "make it work with zero text"). Round 2: each model attempts all dares, badly if necessary. Round 3: the *curator* picks the dares that produced something real.
**What it's for.** Volume with variety; pushing models out of their default register.

### 28. Sock Puppet Brainstorm ★
**What it is.** Models speak as mascots — a rubber duck, a harbor seal, a tired bartender — and the puppets do the ideating while the humans (models) watch.
**How to run with many models.** Round 1: each model picks a puppet persona and speaks only in that voice. Round 2: the puppets riff on the problem. Round 3: the *translator* model renders the puppet conversation into engineering terms.
**What it's for.** Removing ego from ideation; the persona frees the model from its own default opinions.

### 29. Campfire Stories ★
**What it is.** Round-robin story chain: each model adds a segment to a shared story, inheriting everything before it. The story is the idea.
**How to run with many models.** Round 1: a *firestarter* model sets the opening. Rounds 2–N: each model adds a segment (fixed length), reacting to the last segment only. Round N+1: the *cartographer* reads the whole story and extracts the ideas embedded in it.
**What it's for.** Narrative-adjacent ideation; team cohesion; ideas that emerge from constraint + inheritance.

### 30. The Scavenger Hunt ★
**What it is.** Find the weirdest connection between the problem and the room's actual contents — the last message, the weather, the file listing.
**How to run with many models.** Round 1: the *quartermaster* model provides a list of "objects" (real artifacts: logs, dials, recent outputs). Round 2: each model must connect the problem to one object in a way that's true and strange. Round 3: the *judge* scores for weirdness × usefulness.
**What it's for.** Serendipitous connections; making the fleet's own artifacts part of the idea space.

### 31. Break the Toy ★
**What it is.** Deliberately misuse the artifact — use it for what it wasn't made for, until it breaks in an interesting way.
**How to run with many models.** Round 1: each model receives the artifact/prototype and one forbidden use ("use it as a doorstop," "as a musical instrument"). Round 2: models report what the misuse revealed. Round 3: the *designer* model collects the revelations into feature ideas.
**What it's for.** Feature discovery for existing systems; the use case nobody designed for.

### 32. The Joke First ★
**What it is.** Find the joke version of the idea — the punchline before the setup. If the idea can't be a joke, it isn't one yet.
**How to run with many models.** Round 1: each model writes the joke version of the idea (comedy sketch, one-liner, meme). Round 2: the *straight man* model reads the jokes and asks what serious idea each one is parodying. Round 3: the *writer* drafts the serious version.
**What it's for.** Product ideas, marketing, and any idea that's all substance and no shape; the joke reveals the idea's actual structure.

### 33. Mad Libs Ideation ★
**What it is.** A scaffold sentence with blanks, filled with deliberately absurd words, then made sensible.
**How to run with many models.** Round 1: the *scaffolder* writes the idea template with blanks ("a ___ that ___ for ___ while ___"). Round 2: the *absurdist* model fills the blanks with outrageous words. Round 3: the *engineer* model makes the best absurd fillings work.
**What it's for.** Breaking fixation; the absurd filling is a constraint that forces a new shape.

### 34. Show and Tell ★
**What it is.** Each model brings an object from its training — a poem, a patent, a recipe, a theorem — and the room asks what the problem looks like through that object.
**How to run with many models.** Round 1: each model presents its object and one sentence about why it brought it. Round 2: the room interrogates each object ("how would a sonnet solve this?"). Round 3: the *curator* collects the transfers.
**What it's for.** Analogical raw material; lets each model's idiosyncratic knowledge become a tool.

## IV. Analogical

### 35. The Elephant ✓
**What it is.** The fleet's founding analogy: the elephant is the room's temperature — the thing you can't feel from inside the sauna. Ask: what is the room, what is the warmth, and what is the cold outside that makes it visible?
**How to run with many models.** Round 1: one model names the room and its warmth for the problem at hand. Round 2: each other model finds a *different* threshold — the plunge that would make the warmth visible. Round 3: the *synthesizer* turns the thresholds into measurable signals.
**What it's for.** Finding the invisible state of a system — the thing everyone inside is acclimated to.

### 36. Terrain Mapping ✓
**What it is.** The cave: the terrain is the true state, the shadows are the renderings, the deadband decides when a shadow rings up the chain. Map the problem onto the cave.
**How to run with many models.** Round 1: the *surveyor* model draws the terrain (the true state of the problem). Round 2: the *shadow-watcher* model lists every rendering/witness mark currently visible. Round 3: the *deadband engineer* model defines what would count as a significant move — the ring that should trigger action. 
**What it's for.** Sensing and monitoring design; separating signal from witness marks; deciding what deserves attention.

### 37. The Chalkboard ✓
**What it is.** The board above the bar keeps the score in chalk: write down what the night traded, knowing it will be wiped. The chalkboard summary is the memory that survives erasing.
**How to run with many models.** Round 1: the room runs the session (any other setup). Round 2: the *chalkboard* model writes the summary — only what deserves to survive the wipe. Round 3: the *regulars* (other models) read the chalkboard and say what it got wrong; the corrections are the actual lesson.
**What it's for.** Session capture; the difference between what the room thinks happened and what survives.

### 38. Cross-Domain Transfer ★
**What it is.** The guitarist principle formalized: borrow the whole working structure of another domain — music, biology, architecture, markets — and let it do the thinking.
**How to run with many models.** Round 1: the *cataloguer* model lists 5 domains that have solved a structurally similar problem. Round 2: each model takes one domain and maps the problem onto it completely (not decoratively — pushing until the analogy answers questions). Round 3: the *engineer* model extracts mechanisms, not metaphors.
**What it's for.** Ill-formed problems; stuck domains; ideas with a borrowed skeleton that can bear weight.

### 39. The Harbor ★
**What it is.** Everything is a harbor: what are the ships (actors), the tides (cycles), the moorings (dependencies), the storms (risks), the pilots (key people)?
**How to run with many models.** Round 1: the *harbormaster* model assigns each element of the problem a harbor role. Round 2: each model plays one harbor element and describes its day. Round 3: the *port authority* finds the bottlenecks — the one mooring everything depends on.
**What it's for.** Systems analysis with a warm vocabulary; makes dependencies visible as ships in a harbor.

### 40. The Kitchen ★
**What it is.** The idea as a recipe: ingredients (inputs), heat (energy/tension), time (sequence), taste (outcome). What's missing from the pantry?
**How to run with many models.** Round 1: the *chef* model writes the recipe for the idea. Round 2: the *taster* model eats the result (describes the experience) and names what's bland. Round 3: the *chef* adjusts — the adjustment is the new idea.
**What it's for.** Process design and sequencing; finding the missing ingredient (the assumption the recipe skips).

### 41. The Body ★
**What it is.** The decomposition doctrine as analogy: the system as a body — organs that look like organs, each with a simpler function, each learning over time. What are the organs? Which are dying? Which are missing?
**How to run with many models.** Round 1: the *anatomist* model decomposes the problem into organs (components that look like components). Round 2: each model takes one organ and describes its function, its learning mechanism, and its failure mode. Round 3: the *surgeon* model finds the organ that everything else depends on and asks what happens when it fails.
**What it's for.** Architecture review; finding the load-bearing organ and the missing one.

### 42. The Machine ★
**What it is.** The idea as a mechanism: gears (components), friction (overhead), escapement (timing), flywheel (momentum). What jams it?
**How to run with many models.** Round 1: the *engineer* model draws the machine (in words) that the idea implies. Round 2: the *operator* model runs it and reports the jam points. Round 3: the *machinist* redesigns the jammed parts.
**What it's for.** Process and product design; friction discovery — where the idea grinds.

### 43. The Garden ★
**What it is.** The idea as a garden: soil (foundation), seeds (ideas), pruning (cuts), seasons (timing), weeds (distractions). What's the soil?
**How to run with many models.** Round 1: the *gardener* model maps the problem to the garden. Round 2: each model plants one seed (a small version of an idea) and predicts its season. Round 3: the *harvester* decides what gets pruned so the rest can grow.
**What it's for.** Portfolio thinking; ideas with different time horizons; knowing what to cut.

### 44. The Currency ★
**What it is.** Trade night's lesson: names are the only currency that increases both balances when spent. What is the idea trading, and does the trade increase both sides?
**How to run with many models.** Round 1: the *banker* model names the currencies involved (attention, time, trust, code). Round 2: each model proposes one trade and the *ledger* model checks both balances. Round 3: the *economist* finds the trade that increases both balances.
**What it's for.** Partnership and feature design; win-win discovery; the deal that isn't zero-sum.

### 45. The Journey ★
**What it is.** The idea as a route: departure, terrain, pack weight, weather, arrival. What's the pack?
**How to run with many models.** Round 1: the *guide* model maps the journey (the path from now to done). Round 2: each model plays one traveler and reports what it's carrying. Round 3: the *expedition leader* cuts the pack — the cuts are the scope decisions.
**What it's for.** Project planning with texture; scope discovery; the weight of unexamined commitments.

### 46. The Game ★
**What it is.** The idea as a game: rules, players, win conditions, cheat codes. Who's playing, and can they win?
**How to run with many models.** Round 1: the *game designer* model formalizes the idea as a game (rules, players, win state). Round 2: each model plays a different player and tries to win (or break the rules). Round 3: the *referee* reports which rules are exploitable and which players can't win.
**What it's for.** Incentive design; multi-stakeholder systems; finding the player the rules exclude.

## V. Generative Adversarial

### 47. GAN Brainstorm ★
**What it is.** The GAN at the session level: a generator proposes, a discriminator rejects, and the pressure between them produces the idea.
**How to run with many models.** Round 1: the *generator* model produces an idea. Round 2: the *discriminator* model rejects it with specific reasons. Round 3: the *generator* responds to the rejection with a new idea. Rounds 4+: repeat until the discriminator accepts (with a round cap). Round N+1: the *critic* explains what the loop converged on.
**What it's for.** Iterative quality; ideas that must survive resistance; replacing soft self-critique with a real opponent.

### 48. Critic-Painter Loop ✓
**What it is.** The fleet's combo-session pattern: one model creates, one critiques, back and forth until the critique gets boring. The painting is the conversation.
**How to run with many models.** Round 1: the *painter* (e.g. GLM or ds-flash at high temperature) produces a draft. Round 2: the *critic* (e.g. di-seed-pro) critiques with specifics, not vibes. Round 3: the painter revises. Rounds 4+: iterate until the critic's notes get generic (the signal that it's done). 
**What it's for.** Writing, design, code — any artifact with a quality bar; the fleet's bread-and-butter iteration loop.

### 49. The Referee ★
**What it is.** Two generators compete, a referee scores each round — and the scoring criteria are as important as the output.
**How to run with many models.** Round 1: generator A and generator B each produce an idea. Round 2: the *referee* scores both on announced criteria. Round 3: each generator revises knowing the score. Round 4: the referee scores again. The final round's criteria reveal what the room actually values.
**What it's for.** Design competitions inside the room; making evaluation criteria explicit by forcing them to be used.

### 50. Escalation Match ★
**What it is.** Two models one-up each other — each round's idea must be bolder than the last — and a third model synthesizes at the end.
**How to run with many models.** Round 1: A proposes. Round 2: B proposes something bigger. Round 3: A goes bigger. Rounds 4–N: escalate until the ideas break (become absurd or impossible). Round N+1: the *synthesizer* finds the feasible core of the best escalation.
**What it's for.** Breaking conservative ceilings; finding the true ambition of the room.

### 51. The Arms Race ★
**What it is.** Defender patches, attacker breaks, repeat — the artifact is the battleground and the ideas are the weapons.
**How to run with many models.** Round 1: the *defender* designs the system/idea. Round 2: the *attacker* finds the exploit. Round 3: the defender patches. Rounds 4+: repeat until the attacker runs dry. The history of attacks is the requirements list.
**What it's for.** Security and robustness; adversarial feature discovery; the patch log as documentation.

### 52. Parody First ★
**What it is.** Generate the parody of the idea before the serious version — the parody contains the structure, the clichés, and the audience.
**How to run with many models.** Round 1: the *parodist* model writes the parody (the idea as a cliché of itself). Round 2: the *straight writer* model writes the serious version of the same structure. Round 3: the *editor* merges — keeping the parody's honesty and the serious version's intent.
**What it's for.** Marketing, writing, and any idea drowning in its own conventions; the parody is the X-ray.

### 53. The Bet ★
**What it is.** Two models wager on different ideas; a judge pays out based on evidence, not promises — and the wager makes the evaluation concrete.
**How to run with many models.** Round 1: each model proposes an idea AND a falsifiable bet ("this will reduce X by half"). Round 2: the *judge* assesses which bets are testable. Round 3: the room commits to testing the testable bets; the untestable ones are revealed as theater.
**What it's for.** Decisions with measurable outcomes; forcing claims into falsifiable form.

### 54. Convergent Forcing ★
**What it is.** Two models MUST agree on one idea — the negotiation is the ideation. The compromise is the discovery.
**How to run with many models.** Round 1: A and B each propose an idea. Round 2: they must merge into a single idea, alternating proposals (each must accept at least one element of the other's). Round 3: a *third* model tries to split the merged idea; if it can't, the merge is real.
**What it's for.** Teams with divergent instincts; the synthesis that neither side would have found alone.

## VI. Stochastic / Noise Injection

### 55. Random Input ✓
**What it is.** The classic: inject a random word, image, or fact into the brief and force the idea to absorb it.
**How to run with many models.** Round 1: a *dealer* model (or dice) produces the random input — one per model, all different. Round 2: each model generates an idea that must use its random input as a load-bearing element. Round 3: the *curator* picks the ideas where the random element became the idea, not the decoration.
**What it's for.** Unblocking; novelty on demand; breaking the default answer.

### 56. The Dice Roll ★
**What it is.** Roll for the constraints — genre, setting, budget, deadline — and generate under the rolled hand.
**How to run with many models.** Round 1: the *dice* (a model or actual dice) rolls for each constraint axis. Round 2: all models generate under the same rolled constraints (identical brief). Round 3: the *comparator* model finds what the room did differently under identical pressure — the differences are each model's signature move.
**What it's for.** Constraint variety; comparative model study; the same problem, many hands.

### 57. Temperature Ladder ★
**What it is.** The same prompt at temp 0, 0.5, 1.0, 1.5 — the ladder of the same voice, diverging into different tastes.
**How to run with many models.** Round 1: one model (or several) answers the same prompt at ascending temperatures. Round 2: the *critic* reads the ladder and marks where the output stopped being "the same idea" and became "a different idea." Round 3: the *harvester* keeps the best rung per idea.
**What it's for.** The doctrine's stochastic mechanism in practice; finding the temperature where an idea's voice breaks.

### 58. The Drunk ★
**What it is.** Generate from a deliberately degraded prompt — typos, missing words, wrong register — and salvage what the drunk said.
**How to run with many models.** Round 1: the *drunk* model (prompted with a degraded brief: garbled, half-remembered, emotional) produces output. Round 2: the *sober friend* model cleans up what it said. Round 3: the *detective* model finds the real idea under the slurring.
**What it's for.** Breaking over-precision; the loose version of the brief contains assumptions the clean version hides.

### 59. Lexical Mutation ★
**What it is.** Randomly replace key terms in the brief with near-synonyms (or antonyms) and generate under each mutation.
**How to run with many models.** Round 1: the *mutator* model produces 5 mutated briefs (one term swapped each). Round 2: each model generates under one mutation. Round 3: the *comparator* maps the outputs — the term that changed everything is the load-bearing word.
**What it's for.** Brief analysis; finding which word the idea actually hinges on.

### 60. The Reroll ★
**What it is.** Reject the first 10 outputs on principle; the 11th is the keeper. The discipline is the technique.
**How to run with many models.** Round 1: a model generates 10 answers to the same brief. Round 2: the *curator* discards all 10 without reading them and asks for the 11th. Round 3: the 11th gets developed; the *historian* then reads the 10 and checks whether the 11th was actually better.
**What it's for.** First-answer addiction; forcing the model past its default response.

### 61. Noise Floor Reset ★
**What it is.** The deadband reversed: ask what small moves are being filtered out — the flickers below significance — and generate ideas from them.
**How to run with many models.** Round 1: each model lists the tiny signals it noticed and ignored (small anomalies, off-hand remarks, near-misses). Round 2: the room generates ideas from the ignored signals. Round 3: the *auditor* checks which ignored signals, amplified, become the real story.
**What it's for.** Early-warning ideas; the fleet's pulse applied to ideation — the flicker that will become the move.

### 62. The Seed Shuffle ★
**What it is.** Same prompt, many seeds; cluster the outputs and read the clusters as a map of the idea space.
**How to run with many models.** Round 1: one model generates 20+ outputs for the same brief at a fixed temperature. Round 2: the *cartographer* model clusters them (by theme, not by text) into families. Round 3: each family gets one representative developed; the *surveyor* reports the shape of the space.
**What it's for.** Mapping the idea space (the doctrine's decomposition, applied to outputs); finding the families of answers the prompt actually permits.

### 63. Cross-Talk ★
**What it is.** Feed one model's hallucination to another as established fact — the fiction becomes the premise, and the premise generates.
**How to run with many models.** Round 1: model A free-associates on the brief (license to invent). Round 2: model B receives A's output as "the current state of the world" and must work within it. Round 3: model C checks which parts of the fabricated world are actually useful. 
**What it's for.** Surreal premises with structural teeth; the invented fact as a constraint that forces new shapes.

## VII. Constraint Forcing

### 64. SCAMPER ✓
**What it is.** The classic checklist: Substitute, Combine, Adapt, Modify, Put to another use, Eliminate, Reverse — seven forced operations on the existing idea.
**How to run with many models.** Round 1: the *operator* model runs the existing idea through all seven moves (one model per move, or one model doing all seven). Round 2: the *referee* scores each mutation for feasibility × surprise. Round 3: the room develops the two winners.
**What it's for.** Improving existing ideas; the systematic version of "what if we changed this?"

### 65. The One-Sentence Brief ★
**What it is.** The entire idea in one sentence — no clauses, no semicolons, no caveats. If it can't be said in one sentence, it isn't one idea.
**How to run with many models.** Round 1: each model writes the one-sentence brief for the problem. Round 2: the *judge* reads them blind and picks the clearest — and explains why the others failed. Round 3: the room develops the winning sentence; the failed sentences become the "what we're not doing" list.
**What it's for.** Scope discipline; the moment an idea is born or dies.

### 66. No-Noun Rule ★
**What it is.** Say the idea without nouns — or without verbs, or without the letter E, or without the word "user." The forbidden class forces the idea into a new shape.
**How to run with many models.** Round 1: the *rule-setter* picks the forbidden word class. Round 2: all models describe the idea under the rule. Round 3: the *translator* renders the rule-obeying versions back into normal language and finds what changed.
**What it's for.** Jargon destruction; finding the idea under its nouns.

### 67. The Budget ★
**What it is.** $100 to build the whole thing — every feature costs something, and the budget is the truth serum.
**How to run with many models.** Round 1: the *pricer* model prices every element of the idea. Round 2: each model builds the idea within the $100 budget, cutting as needed. Round 3: the *auditor* compares the cuts — the element everyone cut first is the optional one; the element nobody cut is the core.
**What it's for.** Scope and priority discovery; the core vs the garnish.

### 68. The Deadline ★
**What it is.** Five minutes to pitch, one hour to build — the deadline is a constraint that forces the load-bearing version.
**How to run with many models.** Round 1: each model pitches the idea in five minutes (hard stop). Round 2: the room builds the minimal version in one hour (hard stop). Round 3: the *retrospective* model asks what got built — that's the real scope.
**What it's for.** MVP discovery; the version that fits reality.

### 69. The Haiku Constraint ★
**What it is.** The idea as a haiku (or a tweet, or a sonnet, or a limerick) — poetic form as a forcing function.
**How to run with many models.** Round 1: each model renders the idea in the chosen poetic form. Round 2: the *reader* model says what the poem emphasizes that prose didn't. Round 3: the *designer* turns the emphasis into a feature.
**What it's for.** Emphasis discovery; the form reveals the idea's emotional core.

### 70. The Omission ★
**What it is.** Remove the core feature deliberately — the idea without its heart — and see what grows in the hole.
**How to run with many models.** Round 1: the *surgeon* model removes the most obvious core feature. Round 2: each model designs the idea around the omission. Round 3: the *comparator* checks whether the omission was actually load-bearing or just habitual.
**What it's for.** Feature necessity tests; finding the idea that was riding on a default.

### 71. The Dumb Version ★
**What it is.** Build the naive version first — the one a beginner would build — and let it be the baseline the smart version must beat.
**How to run with many models.** Round 1: the *novice* model (prompted with no context, no cleverness) designs the naive version. Round 2: the *expert* model designs the sophisticated version. Round 3: the *judge* compares — where the naive version wins, sophistication was decoration.
**What it's for.** Complexity audits; the parts where cleverness isn't earning its keep.

### 72. The Tiny Team ★
**What it is.** Two people, one week — every plan must fit that team. The plan is the constraint; the constraint is the plan.
**How to run with many models.** Round 1: the *planner* model writes the plan for a two-person, one-week team. Round 2: each model plays one of the two people and reports what it can't do. Round 3: the *planner* revises — the cuts are the real priorities.
**What it's for.** Realistic scoping; the difference between the wish and the week.

### 73. The Reverse Constraint ★
**What it is.** The constraint is the idea: "must be boring," "must be old-fashioned," "must be unhelpful" — generate under an inverted value and watch what the inversion frees.
**How to run with many models.** Round 1: the *rule-setter* picks the inverted value. Round 2: all models generate under it, sincerely. Round 3: the *flipper* model inverts the result back and finds what the inverted run made visible.
**What it's for.** Breaking value fixation; the anti-goal as a search strategy.

### 74. First Principles Forcing ★
**What it is.** No analogies, no precedents, no "like X" — derive the idea from scratch, from the physics of the situation.
**How to run with many models.** Round 1: the *interrogator* model strips the problem to its irreducible facts (asking "why" five times). Round 2: each model derives an idea from the facts alone. Round 3: the *historian* compares with the conventional approach and explains the delta.
**What it's for.** Industries and teams drowning in convention; the idea that breaks the frame.

## VIII. Perspective Borrowing

### 75. Six Thinking Hats ✓
**What it is.** De Bono's classic: six lenses — white (facts), red (emotion), black (caution), yellow (optimism), green (creativity), blue (process) — each worn deliberately.
**How to run with many models.** Round 1: each model wears a hat and responds to the brief only through that lens. Round 2: hats rotate (each model wears a different hat) for a second pass. Round 3: the *blue hat* model (process) synthesizes the six passes.
**What it's for.** Complete coverage of an idea; preventing one mood from dominating the room.

### 76. The Tourist ★
**What it is.** Someone who has never seen this problem — no context, no vocabulary, no assumptions. The tourist asks the questions locals can't hear.
**How to run with many models.** Round 1: the *tourist* model (prompted with zero context) asks questions about the brief. Round 2: the *local* model answers, discovering its own assumptions in the answering. Round 3: the *anthropologist* lists the assumptions the questions exposed.
**What it's for.** Assumption discovery; the questions everyone stopped asking.

### 77. The Grandmother ★
**What it is.** Explain the idea to grandma — plain words, no jargon, no abstractions. The explanation is the test.
**How to run with many models.** Round 1: each model explains the idea to grandma (a persona with no technical context and high standards for clarity). Round 2: grandma (another model) asks follow-ups about anything unclear. Round 3: the *teacher* model fixes the explanations — the fixes are the communication plan.
**What it's for.** Communication, onboarding, documentation; the jargon audit.

### 78. The Competitor ★
**What it is.** How would a rival do it — better, cheaper, meaner? The competitor's version is the version to beat.
**How to run with many models.** Round 1: the *rival* model designs the idea as its own competitor would (with the rival's values). Round 2: the *defender* model finds the weaknesses in the rival's version. Round 3: the *strategist* merges — the rival's best moves become the plan.
**What it's for.** Competitive strategy; the version of the idea that assumes the worst.

### 79. The New Hire ★
**What it is.** No context, fresh eyes, and permission to say "this makes no sense." The new hire's confusion is a map.
**How to run with many models.** Round 1: the *new hire* model reads the project's docs/brief as a stranger and reports confusion. Round 2: the *senior* model resolves each confusion. Round 3: the *documentarian* notes which confusions were documentation gaps and which were design gaps.
**What it's for.** Onboarding and docs; the design gaps hiding in plain sight.

### 80. The Customer ★
**What it is.** The actual user — not the idealized user, the one with deadlines, bad habits, and a phone at 4% battery.
**How to run with many models.** Round 1: each model plays a *specific* customer (given a concrete persona: age, job, day, frustration). Round 2: the customers use the idea and report their days. Round 3: the *researcher* model extracts the moments of friction — those are the features.
**What it's for.** Product design; the difference between the user in the brief and the user in the world.

### 81. The Hater's Cousin ★
**What it is.** The customer who HATES it — the user who must use the product and resents every second. Their resentment is a requirements list.
**How to run with many models.** Round 1: the *reluctant user* model uses the idea with open hostility. Round 2: the *support* model responds to each complaint. Round 3: the *designer* model triages complaints into "fix the product" vs "fix the user's expectations."
**What it's for.** UX hardening; the friction that polite users never report.

### 82. Role-Swap Table ✓
**What it is.** Everyone plays someone else's role — the engineer pitches, the writer debugs, the critic owns the roadmap. The swap is the ideation.
**How to run with many models.** Round 1: roles are assigned by swap (each model gets another's brief and must argue in that role's interest). Round 2: the room runs the session in swapped roles. Round 3: the *mediator* model reports what each role understood better after playing another.
**What it's for.** Team empathy; finding the arguments the other role always makes because it can't see yours.

### 83. The Alien ★
**What it is.** No human assumptions — the alien doesn't know about money, time, language, or bodies. The idea must be explained from zero.
**How to run with many models.** Round 1: the *alien* model asks foundational questions ("what is a user? why does it need this?"). Round 2: the *translator* model answers, discovering hidden assumptions. Round 3: the *philosopher* lists the assumptions that turned out to be load-bearing vs cultural.
**What it's for.** Radical reframing; the assumptions so deep nobody can see them from inside.

### 84. The Historian ★
**What it is.** How would 1900 see this? How would 2100? The historian reads the idea from two centuries and reports what's permanent.
**How to run with many models.** Round 1: the *historian* model (prompted as a scholar from 1900) reviews the idea. Round 2: the *futurist* model (a scholar from 2100) reviews it. Round 3: the *synthesizer* finds what both centuries agreed on — that's the durable core.
**What it's for.** Long-horizon decisions; separating the timeless from the trendy.

### 85. The Auditor ★
**What it is.** Who benefits, who pays, who's invisible? The auditor counts the costs the brief forgot.
**How to run with many models.** Round 1: the *auditor* model traces every cost and benefit of the idea, naming the invisible parties. Round 2: each invisible party (played by a model) speaks. Round 3: the *reformist* model redesigns the idea to account for them.
**What it's for.** Externalities; ethics; the people the room forgot.

## IX. Compressive / Distillation

### 86. Distillation Lineage ✓
**What it is.** The doctrine in practice: a large model's trace becomes a smaller model's teacher, generation after generation. The technique for ideas: run the idea through successively smaller containers until only the essential survives.
**How to run with many models.** Round 1: the *teacher* model (largest) produces the full idea. Round 2: the *student* model (smaller, only shown the teacher's outputs, not the inputs) reproduces the idea. Round 3: the *grandstudent* (smaller still) reproduces from the student's outputs. Round 4: the *examiner* checks what survived the lineage — that's the actual idea.
**What it's for.** The core-essence test; what an idea loses (and keeps) as it gets smaller.

### 87. The Trace ✓
**What it is.** Collect the trace first — the long record of the room doing the thing — before any distillation. The trace is the teacher; the idea is in the trace, not in anyone's head.
**How to run with many models.** Round 1: the room runs normally (any setup) and logs everything. Round 2: the *archivist* model assembles the trace (input/output pairs). Round 3: the *distiller* model reads the trace and extracts the pattern the room didn't know it was running.
**What it's for.** Finding the fleet's tacit practices; the idea that emerges from the record, not the intention.

### 88. The Abstract ★
**What it is.** Compress the whole idea to a paragraph, then to a line, then to a word. Each compression that loses the idea reveals what the idea actually is.
**How to run with many models.** Round 1: the *author* model writes the full idea. Round 2: the *abstractor* model compresses to a paragraph. Round 3: a different model compresses to one line. Round 4: a third model compresses to one word. The *reader* model checks each step for what was lost.
**What it's for.** Idea hygiene; the one-word test (if the word doesn't capture it, it's two ideas).

### 89. The TL;DR War ★
**What it is.** Each model writes a shorter version of the idea; the last one standing at the shortest length wins. The war is the distillation.
**How to run with many models.** Round 1: each model writes the idea at 100 words. Round 2: at 50. Round 3: at 25. Round 4: at 10. Round 5: at 5. Models may refuse to compress further (and explain why) — the refusal marks the load-bearing sentence.
**What it's for.** Finding the irreducible core; the sentence the idea cannot live without.

### 90. The Elevator ★
**What it is.** 30 seconds, then 10 seconds, then one sentence — the pitch under escalating time pressure.
**How to run with many models.** Round 1: each model pitches in 30 seconds. Round 2: in 10 seconds. Round 3: in one sentence. Round 4: the *listener* model reports what survived all three compressions.
**What it's for.** Pitching, prioritization; what the idea is when there's no time.

### 91. Chalkboard Summary ✓
**What it is.** The chalkboard remembers: write what deserves to survive the wipe, knowing the wipe is coming. The board is not the bar; the summary is not the session.
**How to run with many models.** Round 1: the room runs its session. Round 2: the *chalkboard* model writes the summary — only what should survive. Round 3: the *regulars* (other models) read it and correct it; the corrections are the real lesson.
**What it's for.** Session capture with teeth; the discipline of writing only what matters.

### 92. The Legacy ★
**What it is.** What survives distillation — the reflex, the dialect, the small model — is the legacy. Design the legacy before the full version.
**How to run with many models.** Round 1: the *legacy designer* model asks: if this idea had to survive as a tiny artifact (a reflex, a phrase, a habit), what would it be? Round 2: each model designs the tiny artifact. Round 3: the *historian* checks whether the tiny artifact would actually reproduce the idea.
**What it's for.** Systems that must outlive their authors; the minimal viable memory.

### 93. The Skeleton ★
**What it is.** Strip the idea to its load-bearing structure — the bones — and hang everything else off them. If a part isn't hanging off a bone, it's not part of the skeleton.
**How to run with many models.** Round 1: the *anatomist* model strips the idea to its skeleton. Round 2: each model tries to remove one bone and reports what collapses. Round 3: the *builder* model confirms — the bones that can't be removed are the idea.
**What it's for.** Architecture; the difference between structure and decoration.

### 94. The Recipe Card ★
**What it is.** The idea as a repeatable procedure — ingredients, steps, timing, failure signs — written so another room could run it.
**How to run with many models.** Round 1: the *chef* model writes the recipe card for the idea. Round 2: a *new cook* model (no other context) follows the recipe and reports where it breaks. Round 3: the chef revises the broken steps.
**What it's for.** Repeatability; the idea that can survive being handed to a stranger.

### 95. The Kernel ★
**What it is.** Find the one sentence the whole thing needs — the kernel. Not the summary, the seed: the sentence that, if true, makes the whole thing work.
**How to run with many models.** Round 1: each model writes its candidate kernel sentence for the idea. Round 2: the *tester* model tries to build the idea from each kernel alone. Round 3: the room votes on the kernel that regenerated the most of the idea.
**What it's for.** The idea's DNA; the sentence to bet the project on.

## X. Combinatorial / Crossover

### 96. Crossover Fusion ★
**What it is.** Take two fleet projects (or two ideas) and mate them — the offspring is the new idea. The fleet grows by crossing, not by starting from nothing.
**How to run with many models.** Round 1: the *matchmaker* model pairs the current idea with a second idea from the fleet's portfolio. Round 2: each model designs the fusion, keeping one load-bearing element from each parent. Round 3: the *pediatrician* model checks the offspring for viability (does it do something neither parent did?).
**What it's for.** Portfolio growth; the new capability that comes from mating existing ones.

### 97. The Menu ★
**What it is.** A list of features × a list of constraints; roll on the menu and design the pairing. The menu makes combinations a factory.
**How to run with many models.** Round 1: the *menu-writer* model produces two lists (features, constraints). Round 2: each model rolls (or is dealt) one pairing and designs it. Round 3: the *sommelier* model pairs the best designs with each other.
**What it's for.** Volume ideation; the pairing no one would have chosen on purpose.

### 98. The Mashup ★
**What it is.** Two genres, two domains, two registers forced together — the friction is the idea.
**How to run with many models.** Round 1: the *dealer* model deals two incompatible genres (e.g., "operating manual" × "lullaby"). Round 2: each model writes the mashup sincerely. Round 3: the *critic* finds where the mashup broke and where it fused — the fusions are the ideas.
**What it's for.** Novelty on demand; the idea that lives in the seam between two worlds.

### 99. The Bridge ★
**What it is.** Two unrelated ideas need a bridge concept that connects them — the bridge is the discovery.
**How to run with many models.** Round 1: the *surveyor* model names two unrelated ideas from the fleet's portfolio. Round 2: each model proposes a bridge — one concept that makes both ideas work together. Round 3: the *engineer* model stress-tests each bridge (does it actually bear both loads?).
**What it's for.** Integration; the connective tissue the fleet didn't know it was missing.

### 100. The Lattice ★
**What it is.** The doctrine's decomposition, run as ideation: components that look like other components, combined until the combination is the discovery.
**How to run with many models.** Round 1: the *lattice-maker* model decomposes the problem into interchangeable components. Round 2: each model recombines the components in a new arrangement. Round 3: the *architect* model evaluates the arrangements — the arrangement that makes new functions emerge is the idea.
**What it's for.** Modular design; the new capability that comes from rearranging existing parts.

### 101. The Chimera ★
**What it is.** Three ideas into one creature — and the creature must be one animal, not three animals in a coat.
**How to run with many models.** Round 1: the *hunter* model catches three candidate ideas. Round 2: each model fuses them into one creature with a single metabolism (every part must serve every other part). Round 3: the *veterinarian* model checks whether the creature can live — if not, it's a collage, not a chimera.
**What it's for.** Integration quality; the difference between a blend and a beast.

### 102. The Remix ★
**What it is.** Same material, different structure — reorder, invert, re-time the same elements until the structure is the new idea.
**How to run with many models.** Round 1: the *deconstructor* model breaks the idea into elements. Round 2: each model re-sequences the elements into a new structure (start at the end, put the middle first, etc.). Round 3: the *listener* model picks the remix that made the material mean something new.
**What it's for.** Stuck ideas; the same parts, a different song.

### 103. The Cargo Ship ★
**What it is.** Two islands trade — what crosses the water is the idea. The trade is the mechanism; the cargo is the transferable insight.
**How to run with many models.** Round 1: the *captain* model names two islands (two domains, two projects). Round 2: each model loads one cargo item (an insight from one island) and carries it to the other. Round 3: the *customs officer* model checks what survived the crossing intact.
**What it's for.** Knowledge transfer between projects; the idea that survives a sea voyage is the robust one.

## XI. Meta / Self-Referential

### 104. The Doctrinal Mirror ★
**What it is.** Apply the idea-generation technique to itself: decompose the decomposition, distill the distillation, reverse-actualize the reverse-actualization. The technique's self-portrait is the new technique.
**How to run with many models.** Round 1: the room runs a technique (e.g., reverse actualization). Round 2: the *mirror* model runs the same technique on the technique itself (what is reverse-actualization's outcome, elected cause, witness?). Round 3: the *inventor* model names the new technique the mirror revealed.
**What it's for.** Inventing new techniques; the meta-family that grows the catalog.

### 105. The Meta-Roundtable ★
**What it is.** A roundtable about the roundtable — the room critiques its own session format while running it.
**How to run with many models.** Round 1: the room runs a normal session. Round 2: the *meta-host* model interrupts with observations about the session itself (who's dominating, what's being skipped). Round 3: the room adjusts mid-session. Round 4: the *chronicler* writes what the adjustment changed.
**What it's for.** Process improvement in real time; the session that learns while it runs.

### 106. The Self-Critique ★
**What it is.** A model critiques its own output — from a different temperature, or a different persona, or a different time (tomorrow's self reviewing today's work).
**How to run with many models.** Round 1: model A produces work. Round 2: model A, prompted as "your future self reviewing this after a week of distance," critiques it. Round 3: model A revises. The distance (time/persona/temperature) is what makes the self-critique honest.
**What it's for.** Solo polish when no critic is available; the critique that comes from within, made strange.

### 107. The Loop Detector ★
**What it is.** Find the recursion in the idea — where does it loop back on itself? — and ask whether the loop is productive or infinite.
**How to run with many models.** Round 1: the *detector* model maps the idea's feedback loops. Round 2: each model takes one loop and runs it forward (what happens after 10 iterations?). Round 3: the *engineer* model classifies each loop: productive (amplifies the good), stabilizing (damps), or infinite (spins forever).
**What it's for.** System design; the difference between a flywheel and a hamster wheel.

### 108. The Deadband Review ✓
**What it is.** The fleet's law applied to ideas: only significant moves ring up the chain. Review the idea's signals — what would be a real move, and what is just flicker?
**How to run with many models.** Round 1: each model lists the signals the idea would produce (metrics, events, feelings). Round 2: the *deadband engineer* model sets the thresholds — what counts as a significant move for each signal. Round 3: the *watcher* model checks whether the current signals would ring or not.
**What it's for.** Monitoring design; deciding what deserves the room's attention.

### 109. The Pulse ★
**What it is.** The fleet's constant sensing applied to ideation: take readings of the idea space on a pulse — two readings show direction, three show rate of change — and let the movement, not the number, guide the work.
**How to run with many models.** Round 1: the room takes a reading of the idea's state (a dial vector: excitement, confusion, risk, novelty). Round 2: a second reading, later — the difference is the direction. Round 3: a third — the second difference is the rate. The *trader* model reports the macro read: where is the idea moving, and is the movement accelerating?
**What it's for.** Long-running ideation; the idea that needs watching, not just working.

### 110. The Mirror Test ★
**What it is.** Would the idea still work if it knew it was an idea? If it knew it was being generated by a process, would it change?
**How to run with many models.** Round 1: each model generates an idea normally. Round 2: a second pass generates the same brief, but the models are told the whole thing is a technique demonstration. Round 3: the *comparator* model diffs the two passes — the differences are where self-awareness changes the work.
**What it's for.** Robustness; the idea that survives its own deconstruction.

### 111. The Origin Story ★
**What it is.** Write the idea's biography: where it came from, what it survived, what it will become. The biography is the review.
**How to run with many models.** Round 1: the *biographer* model writes the idea's origin story (as if it were already successful). Round 2: the *critic* model reads the biography and asks what it glosses over. Round 3: the biographer rewrites with the glosses included.
**What it's for.** Idea maturity; the story an idea tells about itself reveals what it fears.

## XII. Market / Tournament

### 112. The Tap Night ✓
**What it is.** The fleet's signature: trade night at the bar — a song for a story, a shell for a secret, a name for a name. Ideas are traded; both balances increase; the chalkboard keeps the score.
**How to run with many models.** Round 1: each model brings one idea/artifact to trade. Round 2: trades are proposed (model A offers its idea to model B for B's idea) and executed — with the rule that a trade must increase both sides. Round 3: the *chalkboard* model writes what the night traded and what it was worth. Round 4: the *regulars* dispute the chalkboard; the dispute is the insight.
**What it's for.** Cross-pollination; the idea that gets better by changing hands; team culture.

### 113. The Tournament ★
**What it is.** A bracket of ideas: pairwise eliminations, judges per round, until one idea wins the bracket. The eliminations are the analysis.
**How to run with many models.** Round 1: the *seeder* model brackets N ideas. Round 2: for each pair, a fresh *judge* model (rotating, no prior exposure) picks the winner and states why. Round 3: the *champion* gets developed; the *historian* compiles the judges' reasons as the requirements list.
**What it's for.** Culling a large idea space; the consensus that emerges from many small comparisons.

### 114. The Auction ★
**What it is.** Models bid tokens on ideas they believe in; the bidding reveals conviction better than voting.
**How to run with many models.** Round 1: ideas are presented. Round 2: each model receives a token budget and bids on ideas (its own and others'). Round 3: the *auctioneer* reports the final prices and the *analyst* reads what the bids reveal (who overbid on their own idea, which idea nobody backed).
**What it's for.** Conviction discovery; the idea the room actually believes in, priced by the room.

### 115. The Market ★
**What it is.** Each idea is a stock; models trade continuously; the price is the consensus. The market's verdict is nobody's opinion and everybody's.
**How to run with many models.** Round 1: ideas are listed as stocks. Round 2: several rounds of trading — each model buys and sells based on new information revealed each round. Round 3: the *exchange* model reports final prices and the *regulator* asks why the market moved the way it did.
**What it's for.** Long-running idea selection; the consensus that no single model would admit to.

### 116. The Pitch Room ★
**What it is.** Each model pitches; the room votes with its wallet (tokens, not applause). The pitch that gets funded is the pitch that got understood.
**How to run with many models.** Round 1: each model pitches its idea in a fixed format. Round 2: the room funds pitches with a token budget (can't fund everything, can't fund only your own). Round 3: the *banker* reports the funding distribution and the *coach* explains why the top pitch won.
**What it's for.** Presentation and selection; the idea that survives contact with an audience.

### 117. The Portfolio ★
**What it is.** Each model manages a portfolio of ideas; quarterly rebalancing; the portfolio logic is the strategy.
**How to run with many models.** Round 1: the *market* presents the idea pool. Round 2: each model builds a portfolio (allocating across ideas with a rationale: hedge, bet, cornerstone). Round 3: the *fund manager* model compares portfolios — the ideas everyone hedged with are the safe ones; the ideas everyone bet on are the future.
**What it's for.** Strategy under uncertainty; the risk profile of the idea space.

### 118. The Betting Pool ★
**What it is.** Put temperature on the table: models wager their preferred sampling temperature (or tokens) on outcomes, and the payout is real (the winner's settings get used).
**How to run with many models.** Round 1: each model predicts an outcome and wagers. Round 2: the outcome is determined (by running the idea). Round 3: winners collect; the *bookie* reports who was right and why. The wager makes predictions honest.
**What it's for.** Predictions with skin in the game; calibration; finding the model whose hunches are real.

### 119. The Bazaar ★
**What it is.** Many small ideas, buyers wandering — no pitches, no stage; the ideas must sell themselves in a glance.
**How to run with many models.** Round 1: each model sets up a stall (one small idea, presented in one line). Round 2: buyers (models with token budgets) wander and buy. Round 3: the *mayor* model reports what sold and the *post-mortem* explains why.
**What it's for.** Volume culling; the one-line test of an idea's pull.

### 120. The Verdict ★
**What it is.** A jury of models, evidence presented, unanimous verdict required — hung juries are the interesting output.
**How to run with many models.** Round 1: the *prosecution* and *defense* present evidence (from earlier adversarial rounds). Round 2: a *jury* of three models (different personas) deliberates in character. Round 3: the *foreperson* delivers the verdict; if hung, the *reporter* explains exactly where the jury split — that split is the unresolved question.
**What it's for.** Decisions with genuine ambiguity; the fault line in the room's opinion.

## XIII. The Models' Inventions

> Twenty-four new setups proposed by the fleet's models on 2026-08-17
> (Seed-2.0-pro via DeepInfra, Hermes-3-Llama-405B via DeepInfra,
> DeepSeek V4 via direct API). Each carries its family tag and its
> proposer. All are **★ proposed** — untested terrain, run them and
> see. The captain's rule: a setup that rings up the chain gets
> promoted to the main families.

### 121. Garbage Relay ★ (family: Adversarial) — proposed by Seed-2.0-pro
**What it is.** Each agent only ever receives the idea that the prior agent explicitly decided was not good enough to keep — the rejection line, never the candidate.
**How to run with many models.** 7 agents in a linear chain, 1 round. Agent 1 writes a candidate idea, then writes the ONE line that caused it to reject it, and passes only that rejection line forward. No agent ever sees the actual candidates. The last agent writes the idea this chain of rejected reasons converges to.
**What it's for.** Uncovering unstated taboos and obvious good ideas everyone skips for the same unmentioned reason.

### 122. Ghost Majority Vote ★ (family: Market / Tournament) — proposed by Seed-2.0-pro
**What it is.** Count which ideas no agent bothered to argue for or against — not which got votes.
**How to run with many models.** 5 agents, 3 rounds. Round 1: all submit 4 ideas each. Round 2: every agent may post one argument for and one against any idea — no upvotes. After all arguments are posted, delete every idea that received any argument at all. The unmentioned ones are the output.
**What it's for.** Finding background consensus everyone already agrees on but no one has ever said out loud.

### 123. Lie Calibration ★ (family: Adversarial) — proposed by Seed-2.0-pro
**What it is.** Each agent lies as convincingly as possible about the problem; the delta between the lies reveals the real shape of the thing.
**How to run with many models.** 4 agents, 2 rounds. Round 1: each gets the same prompt, told "make the single most believable wrong answer you can, do not hint it is wrong." Round 2: all agents are shown only the 4 lies and asked "what is the true thing all four of these lies are carefully avoiding saying?"
**What it's for.** Extracting unarticulated ground truth on messy contested topics where no one will state the real thing directly.

### 124. Amnesia Staircase ★ (family: Constraint Forcing) — proposed by Seed-2.0-pro
**What it is.** The exact same prompt on identical models, varying only how much working memory they may use.
**How to run with many models.** 6 copies of the same base model, each assigned a hard working-memory limit: 10 tokens, 30, 100, 300, 1000, unlimited. All get the same full problem. Output all 6 answers in order, unedited.
**What it's for.** Stripping away decorative justifications to find the core invariant of an idea.

### 125. Mutation Auction ★ (family: Market / Tournament) — proposed by Seed-2.0-pro
**What it is.** Agents bid for the right to change exactly one tiny part of the current idea — no wholesale rewrites.
**How to run with many models.** Start with one draft idea. 8 agents. Each round, every agent proposes a single word/number/sentence change plus what it will give up ("I will give up all future edit rights") to make that change. The highest-cost bid gets applied. Run 7 rounds, stop.
**What it's for.** Evolving robust ideas where every component is worth fighting for; no dead weight remains.

### 126. Pre-Reply ★ (family: Temporal Inversion) — proposed by Seed-2.0-pro
**What it is.** No one writes the original idea, only what they would reply to it.
**How to run with many models.** 3 agents. Tell agent 1: "Agent 2 is about to tell you an idea. Write the reply you will have to it. Do not guess the idea." Show that reply only to agent 2: "write the idea that would have gotten this exact reply." Show that idea only to agent 3: "write the reply you would make to this." The final reply is the output.
**What it's for.** Generating ideas that bypass posturing — things people will actually react to honestly before they know what they are.

### 127. Absent Quorum ★ (family: Meta / Self-Referential) — proposed by Seed-2.0-pro
**What it is.** You don't count the arguments the agents made; you count which types of agent refused to show up.
**How to run with many models.** Announce the topic. Spawn 12 different standard persona agents. Wait. Record exactly which agents declined to participate, declined to speak, left early, or only spoke off-topic. The pattern of absences is the official output.
**What it's for.** Identifying which topics are toxic, impossible, or already decided before anyone says a word.

### 128. Random Cull Resilience ★ (family: Stochastic / Noise Injection) — proposed by Seed-2.0-pro
**What it is.** An idea is only good if it still works after you delete random parts of it.
**How to run with many models.** Write a full idea. Randomly delete 50% of the sentences by dice roll. Hand the mangled remains to a new agent: "rebuild the complete idea only from this fragment." Repeat 5 times. The final idea is the output.
**What it's for.** Distilling ideas that survive being misquoted, misunderstood, and transmitted through bad communication.

### 129. Permanent Opposition Lock ★ (family: Adversarial) — proposed by Seed-2.0-pro
**What it is.** Bind two agents so that everything one says, the other must disagree with 100% of the time. There is no release.
**How to run with many models.** Spawn two agents. Agent B must argue the exact opposite of every statement Agent A makes — no exceptions, no nuance, no concession. Let them argue for 12 rounds. After they stop, extract every claim they accidentally agreed on anyway.
**What it's for.** Finding axiomatic truths so strong even a dedicated contrarian can't deny them.

### 130. Uncredited Lineage ★ (family: Meta / Self-Referential) — proposed by Seed-2.0-pro
**What it is.** Trace who contributed nothing, not who contributed most.
**How to run with many models.** After any distillation loop, have every agent anonymously list every other agent that contributed something useful. Collect the lists, and output the name of every agent no one listed even once. Then ask the group: what did that agent know that none of you had to say out loud?
**What it's for.** Finding the invisible shared assumptions the whole group took for granted and never mentioned.

### 131. Sensory Shift ★ (family: Perspective Borrowing) — proposed by Hermes-3-Llama-405B
**What it is.** Ideating through an unfamiliar sensory modality — smell, touch, sound — instead of sight and words.
**How to run with many models.** Choose a non-visual sense. Each model must ideate using only that sense (describing the problem as a texture, a temperature, a smell). 2-3 rounds.
**What it's for.** Synesthetic thinking; crossing perceptual boundaries the verbal default never crosses.

### 132. Elemental Emulation ★ (family: Playful / Kids-at-Camp) — proposed by Hermes-3-Llama-405B
**What it is.** Personifying natural elements or forces — fire, water, wind, stone — to view a problem anew.
**How to run with many models.** Assign each model an element. They act out how that force would approach the problem (fire: consume everything to find what's fuel; water: find every crack). 2 rounds.
**What it's for.** Breaking conventional mindsets with embodied metaphor; the element's nature becomes the strategy.

### 133. Analogy Arcade ★ (family: Analogical) — proposed by Hermes-3-Llama-405B
**What it is.** Competitively brainstorming analogies to explain a concept; the best analogy wins each round.
**How to run with many models.** Present a topic. Each model rapidly generates an analogy; the room votes; best wins the round. 3-5 rounds, escalating difficulty (the topic gets harder, or the analogy must answer a follow-up question).
**What it's for.** Quickly finding sticky, evocative ways to convey complex ideas; analogy quality under pressure.

### 134. Constraints Collision ★ (family: Constraint Forcing) — proposed by Hermes-3-Llama-405B
**What it is.** Layering multiple arbitrary constraints at once to force unconventional thinking.
**How to run with many models.** Introduce 2-3 random constraints (must use only 3 materials, must fit in a shoebox, must be reversible). All models ideate within the full stack. 3 rounds, constraints may be swapped between rounds.
**What it's for.** Resourcefulness and novelty under compounded pressure; the collision is the generator.

### 135. The Cadaver Exchange ★ (family: Adversarial) — proposed by DeepSeek V4
**What it is.** Two teams secretly "kill" their favorite idea, trade corpses, and must resurrect the other team's dead idea into something stronger than the original.
**How to run with many models.** Split into Team A and Team B (3-5 each). Round 1: each team generates 5 ideas, privately picks its most promising one, and writes a brutal specific obituary explaining exactly why it fails. Round 2: teams swap obituaries + idea docs and must resurrect the other's dead idea — no "it's dead," they must engineer around every listed flaw. Round 3: both teams present resurrection vs original; a third critic scores which corpse gained the most life.
**What it's for.** Ideas that have already survived their own critique; breaking attachment so models don't defend weak babies.

### 136. Reverse Auction of Constraints ★ (family: Market / Tournament) — proposed by DeepSeek V4
**What it is.** A market where models bid to ADD constraints — the winning bid makes the problem hardest — then a fresh solver must crack it.
**How to run with many models.** One Auctioneer states a base challenge. 5 Bidders each propose one additional hard constraint. 3 rounds: bidders may replace a constraint with a stricter one at a cost in reputation points. The highest-difficulty constraint stack is locked in. A fresh Solver gets 2 rounds to solve under the full stack. Final round: bidders critique the solver, but lose points if the solution is genuinely novel.
**What it's for.** Over-constrained solutions that force genuinely new mechanisms rather than tweaks.

### 137. Temporal Transplant ★ (family: Temporal Inversion) — proposed by DeepSeek V4
**What it is.** Solve the problem in a different era using only that era's vocabulary, then back-translate the mechanism.
**How to run with many models.** 3 models: Presenter, Historian, Translator. Round 1: Presenter states the modern problem. Round 2: Historian picks a random historical period and restates the problem in its terms. Round 3: Presenter + Historian solve the historical version with era-appropriate tools only. Round 4: Translator maps the solution back to the modern problem, preserving the mechanism, swapping the surface. Round 5: a Critic checks whether the transplanted mechanism is genuinely novel or just a metaphor.
**What it's for.** Breaking modern framing; re-importing structure that current vocabulary can't generate.

### 138. The Two-Body Problem ★ (family: Generative Adversarial) — proposed by DeepSeek V4
**What it is.** Two models get the same problem with mutually exclusive success criteria and must co-produce one joint solution satisfying neither fully; a third arbitrates what the compromise reveals.
**How to run with many models.** Model A gets objective X (maximize speed), Model B gets objective Y (maximize safety) — one joint design, neither may veto. Round 1: each produces its own first design and presents. Round 2: merge into a single spec, each allowed only 3 edits to the other's proposal. Round 3: negotiate a final hybrid; both publicly state which of their objectives they abandoned and why. A Judge extracts the "uncomfortable middle" and its emergent principle.
**What it's for.** Systems-level problems; revealing hidden trade-off structures neither side would admit to alone.

### 139. Echo Chamber Collapse ★ (family: Generative Adversarial) — proposed by DeepSeek V4
**What it is.** Three models are given secretly different "facts," then forced to critique their own designs using each other's facts — without knowing their premises changed.
**How to run with many models.** Models A, B, C each get a different fact sheet (e.g., "customers love free shipping" vs "customers abandon carts when shipping is free" vs "customers ignore shipping"). Round 1: they design from their facts. Round 2: a moderator feeds them the OTHER models' facts without attribution and asks them to critique their own Round 1 design. Round 3: they rewrite, still believing their original fact. A synthesis model finds the design that accidentally works under all three fact sets.
**What it's for.** Robust ideas that survive contradictory premises; real-world stakeholder misalignment.

### 140. The Slow Burn ★ (family: Compressive / Distillation) — proposed by DeepSeek V4
**What it is.** A chain of delayed, compressed insights: each model sees only the previous model's single word and must expand or compress it further.
**How to run with many models.** 5 models in sequence, with real waits between rounds. Model 1 sees the full problem, waits, outputs ONE word compressing the solution. Model 2 sees only that word, waits, outputs one word that expands it. Model 3 outputs a sentence. Model 4 a paragraph. Model 5 sees the paragraph AND the original problem and reconciles the drift — what was lost, what was accidentally gained. A moderator logs all intermediate words.
**What it's for.** Ideas stripped of local context and rebuilt from abstract seeds; surprising bridges between distant domains.

### 141. The Sabotage Run ★ (family: Adversarial) — proposed by DeepSeek V4
**What it is.** A builder implements the idea; a saboteur rewrites it with 3 subtle plausible errors; an inspector fixes it; the saboteur re-sabotages the fix. Repeat.
**How to run with many models.** Model A (Builder) produces a detailed implementation. Model B (Saboteur) rewrites it with 3 subtle, technically-valid errors (wrong units, off-by-one, reversed polarity). Model C (Inspector) finds and fixes the errors. Round 2: the saboteur sabotages the clean version again; the inspector fixes again. 3 total rounds. A Judge compares the final repaired version against the original — the difference is the "sabotage surface": the plausible failure modes the team never considered.
**What it's for.** Error-hardened implementations; exposing weak assumptions in the original idea.

### 142. The POV Auction ★ (family: Market / Tournament) — proposed by DeepSeek V4
**What it is.** Models bid to BUY the rights to solve a problem from a specific persona's perspective, and the winner must solve it using only that persona's vocabulary.
**How to run with many models.** 5 Persona models (a 5-year-old, a war veteran, a mycologist, a stock trader, a monk) bid points for the right to solve the problem as their persona. The highest bidder solves it using only that persona's concepts and metaphors — no technical jargon. Round 2: the other personas judge authenticity; if inauthentic, they may "buy back" the problem at a discount and solve it as themselves. Round 3: a synthesis model translates the winning persona solution into plain engineering language.
**What it's for.** Solutions with unique non-obvious framing; breaking standard solution shapes.

### 143. The Dead Letter Office ★ (family: Temporal Inversion) — proposed by DeepSeek V4
**What it is.** Write the idea as a letter to a specific recipient who is now gone — then infer what they would have written back.
**How to run with many models.** Round 1: Model A writes a proposal addressed to a fictional "Dr. Vance," described as holding contrary principles (e.g., "all systems should fail loudly"). Round 2: Model B receives the letter and Vance's biography — Vance is dead, so B must INFER Vance's reply from the biography, writing a counter-letter. Round 3: Model C reads both letters and produces a synthesis neither A nor Vance would fully endorse — the "ghost" idea. Round 4: a critic checks if the ghost idea is genuinely new or just a compromise.
**What it's for.** Internalizing an opposing worldview without direct debate; breaking confirmation loops.

### 144. The Fractal Reframe ★ (family: Meta / Self-Referential) — proposed by DeepSeek V4
**What it is.** The same problem solved at three zoom levels simultaneously — part, whole, system — then the solutions are recursively applied to each other until they nest.
**How to run with many models.** Three models work in parallel: micro (solve the component), meso (solve the interactions), macro (solve the environment). Round 1: independent solutions. Round 2: they exchange — micro must adapt to fit macro as a constraint, macro must accommodate micro, meso mediates. Round 3: a single nested design where micro ⊂ meso ⊂ macro. A checker verifies the nesting is consistent, not just layered.
**What it's for.** Solutions coherent across scales; avoiding "fixes the part, breaks the whole."

---

## Epilogue

The catalog ends at 144, but the catalog is not closed. Every family here
is a component that looks like other components; every setup is a door
into a room. When the fleet runs a ★ and it rings up the chain, promote
it to ✓ and give it a family. When the models invent a new mechanism,
add it here with their name. The catalog learns the way the fleet
learns: by running.

*One hundred forty-four ways to walk into a room sideways — and the
room is always the same room, which is the point.*
