#!/usr/bin/env python3
"""run_setup.py — the ideation-setup runner.

Prints the round structure of any setup in the techniques catalog: which
model plays which role in which round, the prompt each model runs, and
who reacts to whom. The output is designed to be copy-pasted straight
into a session prompt file — stdout carries only the run plan; every
diagnostic goes to stderr.

Pure stdlib on purpose (Python 3.9+): no numpy, no PyYAML, no requests.
WHY: this runner must execute anywhere the fleet lands — thin boxes,
fresh containers, machines nobody owns. A runner that needs a package
install is a runner that doesn't run.

Data sources, in order of authority:
  1. catalog.md — `---`-fenced YAML blocks attached to `### N. Name`
     sections (they sit between the header line and the first
     `**What it is.**` line). A parsed catalog entry OVERRIDES the
     built-in of the same name: the catalog is the living document, the
     built-ins are the lifeboat.
  2. SETUPS — the built-in flagship definitions below. They always work,
     even when the catalog is missing, unreadable, or malformed.

Exit codes:
  0  success
  1  setup not found (close matches, if any, are listed)
  2  usage error

Usage:
  python3 run_setup.py --list
  python3 run_setup.py --setup "Worst Possible Idea"
  python3 run_setup.py --setup "Worst Possible Idea" --models di-seed-pro,ds-flash,local-granite
  python3 run_setup.py --setup worst --catalog /path/to/catalog.md
"""

import argparse
import difflib
import os
import re
import sys
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Tuple


# ---------------------------------------------------------------------------
# Data model
# ---------------------------------------------------------------------------

@dataclass
class ModelSlot:
    """One slot in a setup's model roster.

    `part` is the slot's standing description in the MODELS line (e.g.
    "generator", "absurdist", "chalkboard"). Built-ins specify it; catalog
    YAML only lists model names (the spec's field list is terse), so parts
    are derived from the rounds when missing — WHY: the MODELS line should
    always tell the captain what each voice is *for*.
    """

    name: str
    part: Optional[str] = None


@dataclass
class Round:
    """One step of a setup. Several steps may share a round number (a round
    run by several models in parallel is one round, many steps).

    `model` names a roster member, or the sentinel "all" (every roster
    member takes this step). `reacts_to` is free text naming the upstream
    material ("round 1 (all outputs)"). `note` is an optional headline for
    the round header; if absent one is derived from reacts_to — WHY: the
    header should always say what the round is *about*, not just who moves.
    """

    round: int
    role: str
    model: str
    prompt: str
    reacts_to: Optional[str] = None
    note: Optional[str] = None


@dataclass
class Setup:
    name: str
    family: str
    models: List[ModelSlot] = field(default_factory=list)
    rounds: List[Round] = field(default_factory=list)
    source: str = "built-in"


def _slot(name: str, part: str) -> ModelSlot:
    return ModelSlot(name, part)


def _r(round_no: int, role: str, model: str, prompt: str,
       reacts_to: Optional[str] = None, note: Optional[str] = None) -> Round:
    """Compact constructor so the built-in table below stays readable."""
    return Round(round_no, role, model, prompt, reacts_to, note)


# ---------------------------------------------------------------------------
# Built-in flagship setups
#
# WHY built-ins at all: the catalog is prose-first; these fifteen are the
# practiced core (the fleet's ✓ entries plus the runners the fleet calls
# by name). The runner must produce a run plan even with no catalog at
# hand — the built-ins are the fallback that always works.
#
# Model aliases stay generic on purpose ("di-seed-pro", "ds-flash",
# "ds-pro", "hermes", "local-granite", "glm", "local-qwen"): the runner
# prints plans, it does not call APIs — any name the captain uses with
# --models replaces these wholesale.
# ---------------------------------------------------------------------------

_BUILTIN_LIST: List[Setup] = [
    Setup(
        "Reverse Actualization",
        "Temporal Inversion / Reverse-Actualization",
        [_slot("di-seed-pro", "outcome"), _slot("ds-pro", "cause"), _slot("hermes", "witness")],
        [
            _r(1, "outcome", "di-seed-pro",
               "Write the ending first: the finished result of this brief as a completed "
               "artifact. The outcome is fixed here; everything else will be elected by it.",
               note="the ending is fixed first"),
            _r(2, "cause", "ds-pro",
               "You are shown only the outcome. Write what must have happened before it — "
               "the cause the consequence elected. No peeking at anything else.",
               reacts_to="round 1 (the outcome only)",
               note="the consequence elects the cause"),
            _r(3, "witness", "hermes",
               "Read the outcome and the cause together. Write the moment the outcome "
               "became inevitable — the hinge where the chain locks.",
               reacts_to="rounds 1-2 (outcome + cause)"),
            _r(4, "fold", "all",
               "Swap outcome and cause roles and run the fold again. Stop when the "
               "backwards story holds together with no contradictions.",
               reacts_to="round 3 (the whole chain)",
               note="swap roles and iterate until the chain holds"),
        ],
    ),
    Setup(
        "Devil's Advocate",
        "Adversarial / Devil's Advocate",
        [_slot("di-seed-pro", "proponent"), _slot("ds-flash", "advocate"),
         _slot("local-granite", "judge")],
        [
            _r(1, "proponent", "di-seed-pro",
               "Present the idea in its strongest full form. Every assumption on the table."),
            _r(2, "advocate", "ds-flash",
               "Attack: assumptions, economics, feasibility, taste. Maximum hostility, "
               "maximum specificity — every attack names a flaw, not a mood.",
               reacts_to="round 1 (the proposal)"),
            _r(3, "proponent", "di-seed-pro",
               "Revise. Answer every attack — fix it, refute it, or fold it in. "
               "Never wave it away.",
               reacts_to="round 2 (the attacks)"),
            _r(4, "judge", "local-granite",
               "Rule: which attacks landed and which were theater? Name what each "
               "landed attack changed.",
               reacts_to="rounds 2-3 (attacks + revisions)",
               note="repeat rounds 2-4 while new attacks land"),
        ],
    ),
    Setup(
        "Kids at Camp",
        "Playful / Kids-at-Camp",
        [_slot("ds-flash", "counselor"), _slot("di-seed-pro", "player"), _slot("ds-pro", "player"),
         _slot("local-granite", "harvester")],
        [
            _r(1, "counselor", "ds-flash",
               "Set the camp activity: a dare, a game, a wild premise. Post the rules: "
               "no critique, no feasibility, volume over quality.",
               note="adult supervision off"),
            _r(2, "player", "all",
               "Play hard. Produce as much raw material as you can — silly, wrong, "
               "specific. 'Yes but' is banned.",
               note="everyone plays"),
            _r(3, "harvester", "local-granite",
               "Harvest: tag what's promising. Tags only — no editing, no ranking.",
               reacts_to="round 2 (all material)",
               note="a sober model tags; nobody edits"),
            _r(4, "developer", "all",
               "Develop the harvest. Supervision is back on: pick tags and build "
               "the ideas out.",
               reacts_to="round 3 (the tagged harvest)",
               note="later, in a separate session"),
        ],
    ),
    Setup(
        "Worst Possible Idea",
        "Playful / Kids-at-Camp",
        [_slot("di-seed-pro", "generator"), _slot("ds-flash", "absurdist"),
         _slot("local-granite", "inverter")],
        [
            _r(1, "generator", "all",
               "Propose the worst possible idea for the brief. Be terrible on purpose.",
               note="each model proposes its worst idea"),
            _r(2, "inverter", "local-granite",
               "For each worst idea, name the good idea hiding inside it.",
               reacts_to="round 1 (all outputs)",
               note="reads round 1 output"),
            _r(3, "voter", "all",
               "Vote on the best inverted idea. The worst idea's shadow becomes the plan.",
               reacts_to="round 2 (all inversions)",
               note="the room votes on the best inverted idea"),
        ],
    ),
    Setup(
        "Critic-Painter Loop",
        "Generative Adversarial",
        [_slot("glm", "painter"), _slot("di-seed-pro", "critic")],
        [
            _r(1, "painter", "glm",
               "Paint the draft. Make the thing — specifics, not vibes."),
            _r(2, "critic", "di-seed-pro",
               "Critique with specifics, not vibes. Line-level, mechanism-level. "
               "'Feels off' is banned.",
               reacts_to="round 1 (the draft)"),
            _r(3, "painter", "glm",
               "Revise against every note.",
               reacts_to="round 2 (the critique)"),
            _r(4, "critic", "di-seed-pro",
               "Critique again. When your notes go generic, declare the loop done — "
               "boring critique is the stop rule.",
               reacts_to="round 3 (the revision)",
               note="repeat rounds 3-4 until the notes go generic — that is the convergence signal"),
        ],
    ),
    Setup(
        "Red Team Roundtable",
        "Adversarial / Devil's Advocate",
        [_slot("di-seed-pro", "author"), _slot("ds-flash", "red team: security"),
         _slot("ds-pro", "red team: economics"), _slot("hermes", "red team: taste"),
         _slot("local-granite", "chair")],
        [
            _r(1, "author", "di-seed-pro",
               "Present the artifact. Full version; no pre-emptive defenses."),
            _r(2, "attacker", "ds-flash",
               "Attack from SECURITY: exploits, failure modes, what breaks first.",
               reacts_to="round 1 (the artifact)"),
            _r(2, "attacker", "ds-pro",
               "Attack from ECONOMICS: cost, time, return — the numbers that kill it.",
               reacts_to="round 1 (the artifact)"),
            _r(2, "attacker", "hermes",
               "Attack from TASTE: the derivative, the ugly, the embarrassing.",
               reacts_to="round 1 (the artifact)", note="one round, no mercy, everyone at once"),
            _r(3, "author", "di-seed-pro",
               "Respond point by point: concede, fix, or refute. Nothing in between.",
               reacts_to="round 2 (all attacks)"),
            _r(4, "voter", "all",
               "Vote: does the artifact survive the roundtable? Majority rules.",
               reacts_to="round 3 (the defense)",
               note="the room votes; the artifact lives or dies"),
        ],
    ),
    Setup(
        "The Tap Night",
        "Market / Tournament",
        [_slot("di-seed-pro", "trader"), _slot("ds-flash", "trader"), _slot("ds-pro", "trader"),
         _slot("local-granite", "chalkboard")],
        [
            _r(1, "trader", "all",
               "Bring one idea or artifact to trade. Name it and say what it cost you."),
            _r(2, "trader", "all",
               "Propose and execute trades. A trade is legal only if it increases both "
               "sides — a song for a story, a name for a name.",
               reacts_to="round 1 (what everyone brought)",
               note="a trade executes only if both balances increase"),
            _r(3, "chalkboard", "local-granite",
               "Write the chalkboard: what the night traded and what it was worth. "
               "Only what deserves to survive the wipe.",
               reacts_to="rounds 1-2 (the trades)"),
            _r(4, "regular", "all",
               "Dispute the chalkboard. What did it get wrong? The corrections are the lesson.",
               reacts_to="round 3 (the chalkboard)",
               note="the dispute is the insight"),
        ],
    ),
    Setup(
        "Pre-Mortem",
        "Adversarial / Devil's Advocate",
        [_slot("di-seed-pro", "forecaster"), _slot("ds-flash", "forecaster"),
         _slot("ds-pro", "forecaster"), _slot("hermes", "synthesizer")],
        [
            _r(1, "mourner", "all",
               "It is one year from now and the project is dead. Write the post-mortem: "
               "what broke, when, who noticed first.",
               note="write independently, before reading anyone else's"),
            _r(2, "synthesizer", "hermes",
               "Cluster the causes of death across every post-mortem. Name each cluster.",
               reacts_to="round 1 (all post-mortems)"),
            _r(3, "mitigator", "all",
               "Assign one mitigation to each cause — with an owner and a check.",
               reacts_to="round 2 (the cause clusters)"),
        ],
    ),
    Setup(
        "Six Thinking Hats",
        "Perspective Borrowing",
        [_slot("glm", "white hat (facts)"), _slot("ds-flash", "red hat (emotion)"),
         _slot("ds-pro", "black hat (caution)"), _slot("di-seed-pro", "yellow hat (optimism)"),
         _slot("hermes", "green hat (creativity)"), _slot("local-granite", "blue hat (process)")],
        [
            _r(1, "white", "glm",
               "White hat: facts only. What is known, what is missing, what the numbers "
               "say. No feelings.",
               note="one lens per model, worn deliberately"),
            _r(1, "red", "ds-flash",
               "Red hat: emotion only. How the brief feels — gut reactions, "
               "no justification required."),
            _r(1, "black", "ds-pro",
               "Black hat: caution. What is wrong, what will fail, where the risk "
               "sits. No silver linings."),
            _r(1, "yellow", "di-seed-pro",
               "Yellow hat: optimism. Where the value is and why it works. No caveats."),
            _r(1, "green", "hermes",
               "Green hat: creativity. Alternatives, provocations, new angles. No judging."),
            _r(1, "blue", "local-granite",
               "Blue hat: process. What thinking is needed next and in what order. "
               "No content opinions."),
            _r(2, "red", "glm",
               "Second pass, hats rotated one seat: you now wear the red hat. "
               "Emotion only, on the same brief.",
               note="hats rotate — a second pass through six fresh eyes"),
            _r(2, "black", "ds-flash",
               "Rotated: you now wear the black hat. Caution only."),
            _r(2, "yellow", "ds-pro",
               "Rotated: you now wear the yellow hat. Optimism only."),
            _r(2, "green", "di-seed-pro",
               "Rotated: you now wear the green hat. Creativity only."),
            _r(2, "blue", "hermes",
               "Rotated: you now wear the blue hat. Process only."),
            _r(2, "white", "local-granite",
               "Rotated: you now wear the white hat. Facts only."),
            _r(3, "blue", "local-granite",
               "Synthesize both rotations: what did each lens see that the others "
               "couldn't? Write the summary under all six.",
               reacts_to="rounds 1-2 (all passes)"),
        ],
    ),
    Setup(
        "SCAMPER",
        "Constraint Forcing",
        [_slot("di-seed-pro", "substitute"), _slot("ds-flash", "combine"), _slot("ds-pro", "adapt"),
         _slot("hermes", "modify"), _slot("glm", "eliminate"), _slot("local-granite", "put-to-another-use"),
         _slot("local-qwen", "reverse")],
        [
            _r(1, "operator", "di-seed-pro",
               "SUBSTITUTE: replace one part of the idea. What swaps in, what changes?",
               note="seven forced moves on the existing idea, one model per move"),
            _r(1, "operator", "ds-flash",
               "COMBINE: merge the idea with another idea in the room. What fusion works?"),
            _r(1, "operator", "ds-pro",
               "ADAPT: what does the idea become when borrowed into a different context?"),
            _r(1, "operator", "hermes",
               "MODIFY/MAGNIFY: stretch one dimension — bigger, smaller, faster, slower."),
            _r(1, "operator", "glm",
               "ELIMINATE: cut a part entirely. What survives the cut? What breaks?"),
            _r(1, "operator", "local-granite",
               "PUT TO ANOTHER USE: reuse the idea for a different purpose. Which fits best?"),
            _r(1, "operator", "local-qwen",
               "REVERSE: flip the idea — invert it, reverse the order, do it backwards."),
            _r(2, "referee", "all",
               "Score every mutation: feasibility × surprise, one decimal each. Rank them.",
               reacts_to="round 1 (the seven mutations)",
               note="feasibility × surprise"),
            _r(3, "developer", "all",
               "Develop the top two mutations into full ideas. Winners take the stage.",
               reacts_to="round 2 (the scores)"),
        ],
    ),
    Setup(
        "Random Input",
        "Stochastic / Noise Injection",
        [_slot("hermes", "dealer"), _slot("di-seed-pro", "generator"), _slot("ds-flash", "generator"),
         _slot("ds-pro", "generator"), _slot("local-granite", "curator")],
        [
            _r(1, "dealer", "hermes",
               "Deal one random input to every other model — a word, an image, a fact. "
               "All different; say each aloud with its recipient.",
               note="one random input per model, all different"),
            _r(2, "generator", "di-seed-pro",
               "Generate an idea that uses your dealt input as a load-bearing "
               "element — not decoration.",
               reacts_to="round 1 (your dealt input)"),
            _r(2, "generator", "ds-flash",
               "Generate an idea that uses your dealt input as a load-bearing "
               "element — not decoration.",
               reacts_to="round 1 (your dealt input)"),
            _r(2, "generator", "ds-pro",
               "Generate an idea that uses your dealt input as a load-bearing "
               "element — not decoration.",
               reacts_to="round 1 (your dealt input)"),
            _r(3, "curator", "local-granite",
               "Curate: pick the ideas where the random element became the idea, "
               "not the decoration. Name the mechanism.",
               reacts_to="round 2 (all generations)"),
        ],
    ),
    Setup(
        "Distillation Lineage",
        "Compressive / Distillation",
        [_slot("di-seed-pro", "teacher"), _slot("ds-flash", "student"),
         _slot("local-granite", "grandstudent"), _slot("hermes", "examiner")],
        [
            _r(1, "teacher", "di-seed-pro",
               "Produce the full idea — complete, uncut, everything on the table."),
            _r(2, "student", "ds-flash",
               "You see only the teacher's output. Reproduce the idea from it alone. "
               "What you keep is what survived.",
               reacts_to="round 1 (the teacher's output only — not the brief)",
               note="smaller container, same idea"),
            _r(3, "grandstudent", "local-granite",
               "You see only the student's output. Reproduce the idea from it alone. "
               "Smaller container still.",
               reacts_to="round 2 (the student's output only)"),
            _r(4, "examiner", "hermes",
               "Examine the lineage: what survived every generation is the actual idea; "
               "what was lost first was decoration.",
               reacts_to="rounds 1-3 (the whole lineage)"),
        ],
    ),
    Setup(
        "The Pulse",
        "Meta / Self-Referential",
        [_slot("di-seed-pro", "reader"), _slot("ds-flash", "reader"), _slot("ds-pro", "reader"),
         _slot("hermes", "trader")],
        [
            _r(1, "reader", "all",
               "Reading one. Report the dials for the idea — excitement, confusion, "
               "risk, novelty — each 0-10, one sentence why.",
               note="take a reading of the dial vector"),
            _r(2, "reader", "all",
               "Reading two, later. Same dials. The difference is the direction.",
               note="later: two readings show direction"),
            _r(3, "reader", "all",
               "Reading three. The second difference is the rate: accelerating or decaying?",
               note="later still: three show rate of change"),
            _r(4, "trader", "hermes",
               "Report the macro read: where is the idea moving, and is the movement "
               "accelerating? Let the movement, not the number, guide the work.",
               reacts_to="rounds 1-3 (all readings)"),
        ],
    ),
    Setup(
        "GAN Brainstorm",
        "Generative Adversarial",
        [_slot("ds-flash", "generator"), _slot("di-seed-pro", "discriminator"),
         _slot("hermes", "critic")],
        [
            _r(1, "generator", "ds-flash",
               "Propose one idea. Full strength."),
            _r(2, "discriminator", "di-seed-pro",
               "Reject it with specific reasons. Every rejection names a defect the "
               "next proposal could fix.",
               reacts_to="round 1 (the proposal)"),
            _r(3, "generator", "ds-flash",
               "New idea, same brief — built to survive the rejection reasons.",
               reacts_to="round 2 (the rejection)"),
            _r(4, "generator", "ds-flash",
               "Again: revise to survive the latest rejection.",
               reacts_to="round 3 (latest rejection)",
               note="repeat rounds 2-3 until the discriminator accepts; cap at six exchanges"),
            _r(4, "discriminator", "di-seed-pro",
               "Reject again — or accept, and say what earned it.",
               reacts_to="round 4 (latest proposal)"),
            _r(5, "critic", "hermes",
               "Explain what the loop converged on and why. The convergence is the finding.",
               reacts_to="rounds 1-4 (the whole loop)"),
        ],
    ),
    Setup(
        "Temperature Ladder",
        "Stochastic / Noise Injection",
        [_slot("glm", "ladder"), _slot("ds-flash", "ladder"), _slot("di-seed-pro", "critic"),
         _slot("hermes", "harvester")],
        [
            _r(1, "ladder", "glm",
               "Answer the brief at temp 0, 0.5, 1.0, 1.5 — four labeled rungs, "
               "same voice, diverging tastes.",
               note="the same prompt at four temperatures"),
            _r(1, "ladder", "ds-flash",
               "Answer the brief at temp 0, 0.5, 1.0, 1.5 — four labeled rungs, "
               "same voice, diverging tastes."),
            _r(2, "critic", "di-seed-pro",
               "Read the ladders. Mark the rung where each voice stopped being 'the "
               "same idea' and became 'a different idea'.",
               reacts_to="round 1 (the ladders)"),
            _r(3, "harvester", "hermes",
               "Harvest: keep the best rung per idea. One per idea, named.",
               reacts_to="rounds 1-2 (ladders + marks)"),
        ],
    ),
]

# The built-in SETUPS dict, keyed by casefolded name — the lookup the
# resolver and the catalog merge both talk to.
SETUPS: Dict[str, Setup] = {s.name.casefold(): s for s in _BUILTIN_LIST}


# ---------------------------------------------------------------------------
# Mini-YAML parser (hand-rolled — PyYAML is banned by the pure-stdlib rule)
#
# WHY hand-rolled: the catalog's YAML blocks are a tiny, fixed schema
# (flat keys, a list of names, a list of flat round mappings). A
# ~150-line parser that handles quoted strings, `- ` bullets, nested
# blocks by indentation, and `[a, b]` flow lists covers it completely
# and drags in zero dependencies.
#
# Limitations (deliberate, documented): no anchors, no multi-line block
# scalars (| and >), no deep nesting beyond two levels. Malformed input
# raises YamlError; the caller skips the entry with a warning and falls
# back to the built-in — a catalog typo must never take the runner down.
# ---------------------------------------------------------------------------

class YamlError(Exception):
    pass


_KEY_RE = re.compile(r"^([^\s:]+)\s*:\s*(.*)$")


def _read_quoted(s: str, lineno: int) -> Tuple[str, str]:
    """Read a quoted scalar starting at s[0] (' or "). Returns (value, rest).

    Handles backslash escapes in double quotes and '' escaping in single
    quotes — the two quoting habits the catalog is likely to use.
    """
    q = s[0]
    out: List[str] = []
    i = 1
    while i < len(s):
        ch = s[i]
        if q == '"' and ch == "\\" and i + 1 < len(s):
            nxt = s[i + 1]
            out.append({"n": "\n", "t": "\t", '"': '"', "\\": "\\"}.get(nxt, "\\" + nxt))
            i += 2
            continue
        if ch == q:
            if q == "'" and i + 1 < len(s) and s[i + 1] == "'":
                out.append("'")
                i += 2
                continue
            return "".join(out), s[i + 1:]
        out.append(ch)
        i += 1
    raise YamlError("line %d: unterminated quoted string" % lineno)


def _split_flow(inner: str) -> List[str]:
    """Split the inside of a [a, b, c] flow list on top-level commas only."""
    parts: List[str] = []
    buf: List[str] = []
    quote = None
    for ch in inner:
        if quote:
            buf.append(ch)
            if ch == quote:
                quote = None
        elif ch in "\"'":
            quote = ch
            buf.append(ch)
        elif ch == ",":
            parts.append("".join(buf).strip())
            buf = []
        else:
            buf.append(ch)
    tail = "".join(buf).strip()
    if tail:
        parts.append(tail)
    return parts


def _parse_value(raw: str, lineno: int):
    """Parse one scalar-ish YAML value: quoted string, flow list, null/bool/
    int/float, or bare string (with inline `# comment` stripped)."""
    s = raw.strip()
    if not s:
        return None
    if s[0] == "[":
        if not s.endswith("]"):
            raise YamlError("line %d: unterminated flow list" % lineno)
        inner = s[1:-1].strip()
        if not inner:
            return []
        return [_parse_value(p, lineno) for p in _split_flow(inner)]
    if s[0] in "\"'":
        val, rest = _read_quoted(s, lineno)
        rest = rest.strip()
        if rest and not rest.startswith("#"):
            raise YamlError("line %d: trailing garbage after quoted scalar: %r" % (lineno, rest))
        return val
    # Bare scalar: strip an inline comment (a ` #` not inside quotes).
    m = re.search(r"\s#", s)
    if m:
        s = s[: m.start()].rstrip()
    if s in ("null", "Null", "NULL", "~"):
        return None
    if s in ("true", "True", "TRUE"):
        return True
    if s in ("false", "False", "FALSE"):
        return False
    try:
        return int(s)
    except ValueError:
        pass
    try:
        return float(s)
    except ValueError:
        pass
    return s


def _yaml_lines(text: str) -> List[Tuple[int, str, int]]:
    """Prepare (indent, content, lineno) tuples; blanks and full-line
    comments dropped. Tabs are rejected — mixing them with spaces makes
    indentation ambiguous, and ambiguity here is how data corrupts."""
    out: List[Tuple[int, str, int]] = []
    for lineno, raw in enumerate(text.splitlines(), 1):
        if raw.startswith("\t") or raw.startswith(" \t"):
            raise YamlError("line %d: tab indentation is not allowed" % lineno)
        stripped = raw.strip()
        if not stripped or stripped.startswith("#"):
            continue
        indent = len(raw) - len(raw.lstrip(" "))
        out.append((indent, stripped, lineno))
    return out


def _is_bullet(text: str) -> bool:
    return text == "-" or text.startswith("- ")


def _parse_map_line(lines: List[Tuple[int, str, int]], i: int, indent: int) -> Tuple[Tuple[str, object], int]:
    """Parse one `key: value` line (plus its nested block, if any)."""
    _, text, lineno = lines[i]
    key, _, raw = text.partition(":")
    key = key.strip()
    if not key:
        raise YamlError("line %d: empty key" % lineno)
    i += 1
    raw = raw.strip()
    if raw:
        return (key, _parse_value(raw, lineno)), i
    if i < len(lines) and lines[i][0] > indent:
        val, i = _parse_block(lines, i, lines[i][0])
        return (key, val), i
    return (key, None), i


def _parse_map(lines: List[Tuple[int, str, int]], i: int, indent: int) -> Tuple[Dict[str, object], int]:
    out: Dict[str, object] = {}
    while i < len(lines) and lines[i][0] == indent and not _is_bullet(lines[i][1]):
        (key, val), i = _parse_map_line(lines, i, indent)
        if key in out:
            raise YamlError("duplicate key %r" % key)
        out[key] = val
    return out, i


def _parse_seq(lines: List[Tuple[int, str, int]], i: int, indent: int) -> Tuple[List[object], int]:
    out: List[object] = []
    while i < len(lines) and lines[i][0] == indent and _is_bullet(lines[i][1]):
        _, text, lineno = lines[i]
        rest = text[1:].strip()
        i += 1
        if not rest:
            # `- ` alone: the item is the nested block below (or null).
            if i < len(lines) and lines[i][0] > indent:
                val, i = _parse_block(lines, i, lines[i][0])
                out.append(val)
            else:
                out.append(None)
            continue
        m = _KEY_RE.match(rest)
        if m:
            key, raw = m.group(1), m.group(2)
            item: Dict[str, object] = {key: _parse_value(raw, lineno) if raw.strip() else None}
            cont_indent: Optional[int] = None
            while i < len(lines) and lines[i][0] > indent:
                if cont_indent is None:
                    cont_indent = lines[i][0]
                if lines[i][0] != cont_indent:
                    raise YamlError("line %d: inconsistent indent inside list item" % lines[i][2])
                (k, v), i = _parse_map_line(lines, i, cont_indent)
                item[k] = v
            out.append(item)
        else:
            out.append(_parse_value(rest, lineno))
    return out, i


def _parse_block(lines: List[Tuple[int, str, int]], i: int, indent: int):
    if i >= len(lines):
        return None, i
    if _is_bullet(lines[i][1]):
        return _parse_seq(lines, i, indent)
    return _parse_map(lines, i, indent)


def parse_yaml(text: str) -> Dict[str, object]:
    """Parse a small YAML document into a dict. Raises YamlError on
    anything it doesn't understand — loudly malformed beats silently
    wrong."""
    lines = _yaml_lines(text)
    if not lines:
        raise YamlError("empty YAML block")
    obj, i = _parse_block(lines, 0, lines[0][0])
    if i != len(lines):
        raise YamlError("line %d: unexpected content (bad indentation?)" % lines[i][2])
    if not isinstance(obj, dict):
        raise YamlError("top level of the YAML block must be a mapping")
    return obj


# ---------------------------------------------------------------------------
# catalog.md reader
# ---------------------------------------------------------------------------

_SECTION_RE = re.compile(r"^###\s+\d+\.\s+(.+?)\s*$")
_FAMILY_RE = re.compile(r"^##\s+[IVXLCDM]+\.\s+(.+?)\s*$")
_WHAT_RE = re.compile(r"^\*\*What it is\.\*\*")


def _round_from_entry(d: object) -> Round:
    """Validate one parsed `rounds:` item and build a Round. Raises
    YamlError with a precise reason so the warning names the problem."""
    if not isinstance(d, dict):
        raise YamlError("round entry is not a mapping")
    n = d.get("round")
    if isinstance(n, bool) or not isinstance(n, int):
        if isinstance(n, str) and n.strip().lstrip("-").isdigit():
            n = int(n.strip())
        else:
            raise YamlError("round entry missing integer 'round'")
    role = d.get("role")
    if not isinstance(role, str) or not role.strip():
        raise YamlError("round entry missing 'role'")
    model = d.get("model")
    if model is None:
        model = "all"
    if not isinstance(model, str) or not model.strip():
        raise YamlError("'model' must be a name or 'all'")
    model = model.strip()
    if model.casefold() in ("all", "*", "every", "everyone"):
        model = "all"
    prompt = d.get("prompt")
    if not isinstance(prompt, str) or not prompt.strip():
        raise YamlError("round entry missing 'prompt'")
    reacts = d.get("reacts_to")
    if reacts is not None and (not isinstance(reacts, str) or not reacts.strip()):
        raise YamlError("'reacts_to' must be a non-empty string or null")
    note = d.get("note")
    if note is not None and not isinstance(note, str):
        raise YamlError("'note' must be a string")
    return Round(
        int(n),
        role.strip(),
        model,
        prompt.strip(),
        reacts.strip() if isinstance(reacts, str) else None,
        note.strip() if isinstance(note, str) else None,
    )


def _setup_from_yaml(name: str, family: str, data: Dict[str, object]) -> Setup:
    """Validate a parsed catalog block and build a Setup. Raises YamlError
    on the first thing that doesn't fit the schema — skip-and-warn is the
    caller's policy."""
    if not isinstance(data.get("name"), str) or not str(data["name"]).strip():
        raise YamlError("missing 'name'")
    fam = data.get("family")
    if fam is not None and not isinstance(fam, str):
        raise YamlError("'family' must be a string")
    models = data.get("models")
    if models is None:
        models = []
    if not isinstance(models, list) or not all(
        isinstance(m, str) and m.strip() for m in models
    ):
        raise YamlError("'models' must be a list of names")
    rounds_raw = data.get("rounds")
    if not isinstance(rounds_raw, list) or not rounds_raw:
        raise YamlError("'rounds' must be a non-empty list")
    steps = [_round_from_entry(r) for r in rounds_raw]
    setup = Setup(
        name=str(data["name"]).strip(),
        family=(fam or family or "Unfiled").strip(),
        models=[ModelSlot(m.strip()) for m in models],
        rounds=steps,
        source="catalog",
    )
    _derive_parts(setup)
    return setup


def _derive_parts(setup: Setup) -> None:
    """Fill in each roster slot's part from the rounds it plays.

    WHY: catalog YAML lists bare model names (the spec's field list has
    no parts), but the MODELS line should still tell the captain what
    each voice is for. A named round wins; an `all` round (which every
    slot plays) is the fallback; a model in no round at all is 'bench'.
    """
    for slot in setup.models:
        if slot.part:
            continue
        part = None
        for step in setup.rounds:
            if step.model.casefold() == slot.name.casefold():
                part = step.role
                break
        if part is None:
            for step in setup.rounds:
                if step.model == "all":
                    part = step.role
                    break
        slot.part = part or "bench"


def parse_catalog(text: str, source_name: str = "catalog.md") -> List[Setup]:
    """Extract YAML-block setups from catalog.md.

    Sections are `### N. Name` headers; the YAML block sits between the
    header line and the first `**What it is.**` line (that region is
    reserved for machine data — the prose stays below it). Sections
    without a block are skipped silently (most of the catalog is prose-
    only); sections with a broken block are skipped with a warning and
    the built-in (if any) stands.
    """
    lines = text.splitlines()
    setups: List[Setup] = []
    family = "Unfiled"
    # Collect boundary markers: (lineno, kind, payload). A section's body
    # ends at the next boundary of any kind (## or ###).
    boundaries: List[Tuple[int, str, str]] = []
    sections: List[Tuple[str, str, int, int]] = []  # name, family, start, end
    for i, ln in enumerate(lines):
        fm = _FAMILY_RE.match(ln)
        if fm:
            family = fm.group(1).strip()
            boundaries.append((i, "fam", family))
            continue
        sm = _SECTION_RE.match(ln)
        if sm:
            name = sm.group(1).strip().rstrip("✓★").strip()
            boundaries.append((i, "sec", name))
    for idx, (i, kind, payload) in enumerate(boundaries):
        if kind != "sec":
            continue
        end = boundaries[idx + 1][0] if idx + 1 < len(boundaries) else len(lines)
        # The family in force when the section header appeared.
        fam = "Unfiled"
        for j, k, p in boundaries[: idx + 1]:
            if k == "fam":
                fam = p
        sections.append((payload, fam, i, end))

    for name, fam, start, end in sections:
        # Region: header line .. first `**What it is.**` line (or section end).
        region_end = end
        for j in range(start + 1, end):
            if _WHAT_RE.match(lines[j].strip()):
                region_end = j
                break
        region = lines[start + 1 : region_end]
        fence_open = None
        for j, ln in enumerate(region):
            if ln.strip() == "---":
                fence_open = j
                break
        if fence_open is None:
            continue  # prose-only section: not an error, not a warning
        fence_close = None
        for j in range(fence_open + 1, len(region)):
            if region[j].strip() == "---":
                fence_close = j
                break
        try:
            if fence_close is None:
                raise YamlError("unterminated '---' fence")
            yaml_text = "\n".join(region[fence_open + 1 : fence_close])
            data = parse_yaml(yaml_text)
            setup = _setup_from_yaml(name, fam, data)
        except YamlError as exc:
            _warn("%s: entry '%s' skipped (%s); using built-in if present"
                  % (source_name, name, exc))
            continue
        except Exception as exc:  # last-resort: never crash on the catalog
            _warn("%s: entry '%s' skipped (unexpected %s: %s); using built-in if present"
                  % (source_name, name, type(exc).__name__, exc))
            continue
        setups.append(setup)
    return setups


def load_catalog(path: str, explicit: bool) -> List[Setup]:
    """Read catalog.md from disk. A missing/unreadable catalog is a
    warning, never a crash — the built-ins always answer."""
    if not os.path.exists(path):
        if explicit:
            _warn("catalog '%s' not found; running on built-ins only" % path)
        return []
    try:
        with open(path, "r", encoding="utf-8") as fh:
            return parse_catalog(fh.read(), os.path.basename(path))
    except OSError as exc:
        _warn("catalog '%s' unreadable (%s); running on built-ins only" % (path, exc))
        return []


# ---------------------------------------------------------------------------
# Resolution, override, rendering
# ---------------------------------------------------------------------------

def _warn(msg: str) -> None:
    print("[run_setup] warning: %s" % msg, file=sys.stderr)


def _note(msg: str) -> None:
    print("[run_setup] note: %s" % msg, file=sys.stderr)


def merge_setups(catalog_setups: List[Setup]) -> Dict[str, Setup]:
    """Built-ins keyed by casefolded name, then catalog entries folded in.
    A parsed catalog entry overrides the built-in of the same name — the
    catalog is the living document."""
    merged = dict(SETUPS)
    for s in catalog_setups:
        merged[s.name.casefold()] = s
    return merged


def resolve_setup(query: str, merged: Dict[str, Setup]) -> Tuple[Optional[Setup], List[Setup], str]:
    """Case-insensitive, substring/fuzzy name resolution.

    Returns (setup, suggestions, reason). `setup` is not None only when
    the match is unambiguous: exact (case-insensitive), a unique
    substring hit, or a unique close fuzzy hit. Anything else hands back
    suggestions for the error listing.
    """
    q = query.strip()
    qc = q.casefold()
    if not qc:
        return None, [], "empty --setup value"
    exact = merged.get(qc)
    if exact is not None:
        return exact, [], ""
    subs = [s for s in merged.values() if qc in s.name.casefold()]
    if len(subs) == 1:
        return subs[0], [], ""
    if len(subs) > 1:
        return None, sorted(subs, key=lambda s: s.name.casefold()), "ambiguous"
    close_names = difflib.get_close_matches(
        qc, [s.name.casefold() for s in merged.values()], n=6, cutoff=0.5
    )
    if len(close_names) == 1:
        return merged[close_names[0]], [], ""
    suggestions = [merged[c] for c in close_names if c in merged]
    return None, sorted(suggestions, key=lambda s: s.name.casefold()), "not found"


def _apply_override(slots: List[ModelSlot], override: Optional[List[str]]
                    ) -> Tuple[List[ModelSlot], List[str], Dict[str, str]]:
    """Rewrite the roster with --models. Models map to roster slots in
    order; fewer entries than slots repeats the last model to fill
    (WHY: one-model runs must still cover every role); extras become
    audience (they watch, they don't move). Returns (new_slots, audience,
    rename) where rename maps old casefolded names to new names for
    rewriting the round steps."""
    if not override:
        return list(slots), [], {}
    if not slots:
        return [], list(override), {}
    rename: Dict[str, str] = {}
    new_slots: List[ModelSlot] = []
    for i, slot in enumerate(slots):
        new_name = override[i] if i < len(override) else override[-1]
        rename[slot.name.casefold()] = new_name
        new_slots.append(ModelSlot(new_name, slot.part))
    return new_slots, override[len(slots):], rename


def _esc(text: str) -> str:
    return text.replace("\\", "\\\\").replace('"', '\\"')


def render_setup(setup: Setup, override: Optional[List[str]] = None) -> str:
    """The run plan the captain reads — designed to be copy-pasted into a
    session prompt file, so nothing decorative goes to stdout."""
    slots, audience, rename = _apply_override(setup.models, override)
    roster_names = [s.name for s in slots] or ["all"]
    steps = [
        Round(st.round, st.role, rename.get(st.model.casefold(), st.model),
              st.prompt, st.reacts_to, st.note)
        for st in setup.rounds
    ]

    # Group steps by round number, preserving first-appearance order —
    # parallel steps (same round, several models) share one header.
    groups: Dict[int, List[Round]] = {}
    for st in steps:
        groups.setdefault(st.round, []).append(st)

    # Column widths, computed across the whole plan so every round aligns
    # the same way (the captain scans columns, not lines).
    line_names = set(roster_names)
    for st in steps:
        if st.model != "all":
            line_names.add(st.model)
    name_w = max(8, max(len(n) for n in line_names))
    role_w = max([len("role=" + st.role) for st in steps] + [10])
    rt_w = max([len("reacts_to=" + st.reacts_to) for st in steps if st.reacts_to] or [0])

    out: List[str] = []
    out.append("SETUP: %s" % setup.name)
    out.append("FAMILY: %s" % setup.family)
    model_bits = ["%s (%s)" % (s.name, s.part or "bench") for s in slots]
    model_bits += ["%s (audience)" % a for a in audience]
    out.append("MODELS: %s" % (", ".join(model_bits) if model_bits else "(none)"))
    out.append("ROUNDS: %d" % len(groups))

    for round_no, group in groups.items():
        roles = {st.role for st in group}
        label = roles.pop() if len(roles) == 1 else "multi"
        note = next((st.note for st in group if st.note), None)
        if note is None:
            rt = next((st.reacts_to for st in group if st.reacts_to), None)
            note = ("reads " + rt) if rt else "parallel generation"
        out.append("")
        out.append("ROUND %d — %s: %s" % (round_no, label, note))
        for st in group:
            names = roster_names if st.model == "all" else [st.model]
            for nm in names:
                fields = [("role=" + st.role).ljust(role_w)]
                if st.reacts_to:
                    fields.append(("reacts_to=" + st.reacts_to).ljust(rt_w))
                out.append("  %s→ %s   prompt=\"%s\""
                           % (nm.ljust(name_w), "   ".join(fields), _esc(st.prompt)))
    return "\n".join(out) + "\n"


def render_list(merged: Dict[str, Setup], catalog_path: str) -> str:
    setups = sorted(merged.values(), key=lambda s: s.name.casefold())
    name_w = max([len(s.name) for s in setups] + [10]) + 2
    fam_w = max([len(s.family) for s in setups] + [8]) + 2
    out = ["Available setups: %d" % len(setups),
           "Catalog: %s" % catalog_path, ""]
    for s in setups:
        out.append("  %s%s  [%s]" % (s.name.ljust(name_w), s.family.ljust(fam_w), s.source))
    out.append("")
    out.append("Run one: python3 run_setup.py --setup NAME [--models m1,m2,...]")
    return "\n".join(out) + "\n"


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def default_catalog_path() -> str:
    # ../catalog.md relative to this script — the runner lives in
    # techniques/scripts/, the catalog in techniques/.
    return os.path.normpath(
        os.path.join(os.path.dirname(os.path.abspath(__file__)), os.pardir, "catalog.md")
    )


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        prog="run_setup.py",
        description="Print the round structure of an ideation setup from the techniques catalog.",
    )
    parser.add_argument("--setup", metavar="NAME",
                        help="setup name (case-insensitive; substring/fuzzy match)")
    parser.add_argument("--models", metavar="M1,M2,...",
                        help="override the setup's models (assigned to roles in order; "
                             "extras become audience)")
    parser.add_argument("--list", action="store_true",
                        help="list every available setup with its family and exit")
    parser.add_argument("--catalog", metavar="PATH", default=None,
                        help="path to catalog.md (default: ../catalog.md relative to this script)")
    args = parser.parse_args(argv)

    if not args.setup and not args.list:
        parser.print_usage(sys.stderr)
        print("error: give --setup NAME or --list", file=sys.stderr)
        return 2

    catalog_path = args.catalog if args.catalog else default_catalog_path()
    merged = merge_setups(load_catalog(catalog_path, explicit=bool(args.catalog)))

    if args.list:
        sys.stdout.write(render_list(merged, catalog_path))
        return 0

    override: Optional[List[str]] = None
    if args.models is not None:
        override = [m.strip() for m in args.models.split(",") if m.strip()]
        if not override:
            print("error: --models must name at least one model", file=sys.stderr)
            return 2

    setup, suggestions, reason = resolve_setup(args.setup or "", merged)
    if setup is None:
        print("error: no setup matched %r (%s)" % (args.setup, reason), file=sys.stderr)
        if suggestions:
            print("close matches:", file=sys.stderr)
            for s in suggestions:
                print("  %s — %s [%s]" % (s.name, s.family, s.source), file=sys.stderr)
        else:
            print("no close matches; try --list", file=sys.stderr)
        return 1
    if setup.name.casefold() != (args.setup or "").strip().casefold():
        _note("'%s' matched '%s'" % (args.setup, setup.name))

    sys.stdout.write(render_setup(setup, override))
    return 0


if __name__ == "__main__":
    sys.exit(main())
