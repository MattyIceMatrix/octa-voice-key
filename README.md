# OCTA Voice Key

**One press. One signed, single-use approval.**

A USB device that holds the authority to act on a computer. You speak a
request; it transcribes on-device, builds a typed plan, scores every step
against a policy, shows a dry run, reads the destructive steps back aloud,
and mints one approval bound to that machine, that plan and that preview
when you press its button. A host agent carries the plan out. Anything
outside the approval is refused — including by the agent holding it.

Observe, Connect, Transform, Adapt.

---

## No hardware exists

Every electrical, thermal and latency figure in this repository is
**modelled, not measured**, and every image is a render. The behaviour runs
in simulation under 618 test functions and 22 machine-checked Coq proofs.
Where a number is modelled rather than measured, the specification says so
on the line it appears.

That paragraph is the product. A governance device whose own claims are not
checkable is worth nothing, so the claims here are either derived from code
or marked as what they are.

## Look at it

| | |
|---|---|
| [`demo/scene.html`](demo/scene.html) | A twenty-two second film: the spoken request, the plan scored, the stick plugged in, the machine curtailed to what was approved, an out-of-scope act refused, the journal sealed |
| [`demo/device.html`](demo/device.html) | The device and its gate, interactive. Pick a spoken command, watch the seven-step flow, then break it on purpose with nine switches |

Both are single HTML files. No 3D library, no audio files, no fonts, no
network call of any kind — every face is projected in the page and every
sound synthesised in it, on one clock, so picture and sound cannot drift.

The gate in the interactive is the real one: the same risk classes, the same
per-class policy, thirteen of the device's twenty-three refusal strings in
the same order, and a journal really hash-chained with SHA-256 in your
browser. Press **Recompute the chain**, then **Edit a record, leave its
hash**, then recompute again — the links still agree, the sequence still has
no gap, every structural check still passes, and only the arithmetic names
the record that lies.

## Read it

- [`SPEC.md`](SPEC.md) — the specification. §9 is what it does **not**
  promise, and §10 is the four open decisions with their dates.
- [`PILOT.md`](PILOT.md) — two software pilots that can start next week, and
  a paid design partnership for the device. No hardware pilot is offered,
  because there is no hardware.

## Related

[`vlc-1`](https://github.com/MattyIceMatrix/vlc-1) — the completeness
specification this device's journal is graded against. Public, CC0. The
device's export grades **L4** on its checker; L5 is not claimable, because a
self-reported log caps at L4 by rule and reaching L5 needs an independent
witness.

## Contact

Matthew Moore, Kaiserslautern. Open an issue, or reach me through
[GitHub](https://github.com/MattyIceMatrix).

---

*Not legal advice, not a certification, not an offer.*

**Licence:** none yet — all rights reserved. The demos, the specification and
the renders are published here to be read and shown, not reused. If you want
to build on any of it, ask.
