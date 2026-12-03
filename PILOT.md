# Pilots and design partnerships

**3 December 2026.**

Three things can be put in front of an organisation this quarter. Two are
software that runs on a laptop today. One is a device that does not exist
yet, and the honest offer there is a design partnership rather than a pilot.

---

## Pilot A — "What does our agent log actually establish?"

**For:** anyone running AI agents with the ability to change a system, who
will at some point be asked to show what was authorised.

**Duration:** two weeks. **Effort on their side:** about three hours.

### What happens

| Week | |
|---|---|
| 0 | They send one log file. JSON Lines, whatever their agent already writes. No schema change, no integration, nothing installed — the scorer reads the field under several names so a log does not get rewritten to be scored |
| 1 | They get a report in German and English, a CSV of findings, and a structural grade S0–S5 plus a **recomputed** grade that reproduces every hash from its own content and verifies every signature against a key they supply |
| 1 | A ninety-minute session on what the report says, what it does not say, and which gaps are cheap |
| 2 | They apply the cheap fixes and re-score. The delta is the deliverable |

### What they get at the end

- A statement of what their log establishes and what it does not, per check,
  each mapped to the obligation it is offered against — EU AI Act Art. 12
  and 14, prEN 18229-1/-3, the IETF Agent Audit Trail draft — with the basis
  of each mapping marked *public text*, *our reading* or *unverified*.
- The two grades, and the gap between them. A log can pass every structural
  check and still be unverifiable; the recomputed figure is what says so.
- A fix list ordered by cost.

### What it is not

Not a certification, not legal advice, and not a conformity assessment. Only
they can declare conformity and only a competent body can assess it. The
report says this on every page.

### Why now

The CRA Article 14 reporting duty has been live since **11 September 2026**.
The AI Act's Annex III obligations land **2 December 2027**. Nobody has to
produce a specific log format yet — which is exactly the window in which
finding out what yours establishes is cheap.

**Price:** a fixed fee for the two weeks. The scorer itself is free to run,
offline, forever; what is sold is the reading of the report and the fix
sprint.

---

## Pilot B — "Which of these rules actually apply to us?"

**For:** a company putting a connected product, or an AI system, on the EU
market, who has a list of regulations and no map from them to their own
product.

**Duration:** one week.

### What happens

They describe the product by its attributes — does it carry a radio, a
battery, personal data, a user interface, does it act autonomously, is it on
the market yet. The register answers with the instruments that apply, which
duties are **already live**, which are watch items with dates, and which are
explicitly **out of scope with the reason** — because sending someone to a
notified body for a directive that does not cover them is a worse error than
omitting it.

Output: a register of their product-standard pairs, and a generated
**CRA Article 14 procedure** in German and English with the decisions they
have to make left as explicit blanks rather than filled in with a guess.

**Price:** fixed fee for the week, plus the procedure generation.

---

## Design partnership — the Voice Key

**Not a pilot.** No hardware exists, and offering a hardware pilot for a
device that has never been built is the kind of claim this estate spends its
time catching.

**For:** an organisation that runs agents on endpoints, has an oversight
obligation, and would rather shape the catalogue than receive it.

**What they get:**

- The full simulator — 122 typed actions, the policy, the gate with its 24
  refusal reasons, 556 test functions.
- Two running demos: the device and the gate as an interactive, and a
  twenty-two second film of the flow.
- the design document, the threat model, the security note, and the journal format with
  the export the public **Verifiable Log Checker** grades.
- The audit log. All 387 findings, including every one of the author's own
  errors, numbered — and the 22 machine-checked Coq proofs the gate's
  properties rest on, each one mapped to a theorem in its own file.

**What is asked of them:**

- Which actions are missing from the catalogue, and what class each should
  carry in their environment.
- Which of the 24 refusals would fire so often it would be turned off — the
  most useful thing a design partner can say.
- Whether an operator reference is enough, or whether their auditor needs
  something the device currently refuses to hold.

**What they do not get:** a delivery date. Four of the open items need a
decision, an adviser or a board on a desk rather than more engineering, and
a date quoted before those are settled would be a guess.

**Price:** a paid engagement. It is not a free consultation, and it is not a
pre-order.

---

## What would make all three stronger

One sentence, because it is the honest gap: **none of this has been run with
somebody else's log yet.** Every finding so far came from auditing our own
output. The first external log will find something these audits
could not, and the pilot that produces it is worth more than its fee.
