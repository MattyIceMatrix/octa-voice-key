# OCTA Voice Key — specification, v0.1

**OCTA-VK-1 · firmware 0.1.0 · 3 December 2026**

Observe, Connect, Transform, Adapt.

> **Nothing in this document has been built.** Every electrical, thermal and
> latency figure is modelled, not measured, and the first unit does not exist.
> The behaviour described below runs in simulation under 541 test functions and
> 22 machine-checked Coq proofs. Where a number is modelled rather than
> measured, this document says so on the line it appears. The full status page, the
> design document and every audit finding live in the private working
> repository; ask and they travel under NDA.

## 1. What it is

A USB-C device, 68 × 58 × 22 mm, that holds the authority to act on a
computer. You speak a request. It transcribes on-device, turns speech into a
typed plan, scores each step against a policy, shows a dry run, reads the
destructive steps back aloud, and mints **one signed, single-use approval**
when you press its button. A host agent carries the plan out; anything
outside the approval is refused.

It is not an assistant with a confirmation dialog. The approval is a
cryptographic object bound to one machine, one plan and one preview, and the
key that signs it never leaves the secure element.

## 2. What it is for

| Situation | What the device changes |
|---|---|
| An agent with shell access on a laptop | The agent can propose; only a key press authorises, and only the proposed act |
| A regulated operator who must evidence oversight | Every decision lands in a signed, hash-chained journal that names the policy, the firmware, the key and an opaque operator reference |
| A machine with no network | Everything above works offline. There is no cloud component and no account |
| An incident afterwards | The journal answers what was asked, what was allowed, what was refused, in what order, and under which policy digest |

## 3. Modes

**Key mode** — any USB-C port, about 4.5 W drawn. Wake word, on-device
speech-to-text, a quantised planner, the OCTA gate, the approve button, the
journal.

**Docked mode** — the OCTA Dock supplies 25–60 W, cooling and an
accelerator; the stick unlocks a larger model and acts as an AI co-processor.

## 4. The governance model

Every action the host can request carries a risk class from a catalogue of
**122 typed actions**. An action not in the catalogue is refused —
`DENY:untyped` — rather than guessed at.

Two surfaces, and they are different sizes. The **122** are what the device
governs: anything a host agent asks for is typed, risk-classed and gated.
**34** of them are currently reachable from a spoken phrase. The device
governs more than it listens for, which is the right way round — an action
nobody can utter is still refused when an agent requests it — but a
specification for a voice device should not let one number stand for both
(#372).

| Class | Signed approval | Dry run shown first | Read aloud before you agree |
|---|---|---|---|
| **R0** | — | — | — |
| **R1** | required | — | — |
| **R2** | required | required | — |
| **R3** | required | required | required |

A plan may carry at most **3** R3 approvals, so a single press cannot
authorise an unbounded destructive sequence.

The approval token binds, inside the signature: the exact action, the plan
hash, the preview hash, the machine fingerprint, an expiry, a single-use
value, and the operator reference. Change any one of them after the press
and the gate refuses. There are **24 distinct refusal reasons**, each
reported by name rather than as a generic failure.

## 5. Record

Every gate decision, approval, refusal, rollback and thermal event is written
to a hash-chained journal on the device, signed by the secure element. Each
record carries the device model, the firmware version, the policy digest in
force, the key identifier and an **opaque operator reference** — never a
name, an address or an email. The mapping from that reference to a person
lives in the operator's own directory, so losing the stick discloses nothing
and a subject-access request has somewhere to go.

The journal exports to a format the public **Verifiable Log Checker**
grades. The current export grades **L4** on that checker, and L5 is not
claimable: the device writes its own journal, and the specification caps a
self-reported log at L4. Reaching L5 requires an independent witness, which
is a product decision rather than a code change.

## 6. Interfaces

- **USB-C**, USB 3.2 Gen 2 minimum. The stick enumerates as a network device.
- **No radio in v1.** Decision 049, approved 30 November 2026: v1 ships with
  a contact bearer and no BLE. That is deliberate — it removes the RED and
  EN 18031 regime from the critical path. BLE is a v2 decision, and the
  protocol is already bearer-agnostic, so adding it later is a hardware and
  compliance change rather than a redesign.
- **Audio in**: dual MEMS microphone array on a 40 mm beamforming baseline.
- **Audio out**: a sealed 24 × 18 × 6 mm acoustic chamber behind a 5 × 3 grid
  of Ø1.0 mm perforations, so the device can say a destructive step aloud.
- **Controls**: a capacitive approve button, a physical kill switch, and a
  hardware microphone-mute switch that cuts the microphone power rail. The
  listening LED is wired to that same rail, so a dark LED is evidence rather
  than a claim.

## 7. Power and thermal — modelled

| | |
|---|---|
| Key mode draw | about 4.5 W |
| **Sustainable continuous** | **about 3 W** at the IEC 62368-1 Table 38 limit of 48 °C for metal held longer than a minute |
| Modelled governed peak | 45.3 °C, settling at 42.1 °C, against 58.5 °C ungoverned |
| Internal cell | 7.4 Wh |

**This is a burst device and the specification says so.** A plan takes 4.1 s
or 9.6 s, not minutes. The sustainable budget is below the peak draw, the
governor exists to hold the difference, and sustained capability depends on
the room it is in. A tier table that quoted only available power would be
describing something this device does not do.

## 8. Conformance posture

Nine CE regimes are mapped in the design document, with the dates and
what each one means for this device. The ones with teeth:

- **RED cybersecurity** — mandatory since 1 August 2025 for radio equipment.
  **v1 has no radio, so this does not apply to the box**; it applies to the
  separate OCTA Link if and when that ships with BLE, and to any v2 of this
  device that adds one.
- **Battery Regulation** Art. 11 — **18 February 2027**, per unit. The sealed
  shell and the internal cell are in conflict with it and the decision is
  open; three costed routes exist, with their real costs.
- **CRA** Art. 14 reporting — live since 11 September 2026. Essential
  requirements and CE marking 11 December 2027.
- **WEEE** — German ElektroG registration with stiftung ear must exist
  **before the first unit is sold**. Administrative lead time, not a test.
- **Low Voltage Directive** — **does not apply**. A 5 V USB device is below
  its 50–1000 V AC range. Recorded explicitly, because sending somebody to a
  notified body for a directive that does not cover them is the worse error.

## 9. What this specification does not promise

- **No hardware.** No thermal, power or latency figure here has been
  measured. The first build needs a machined aluminium shell; a 3D-printed
  one insulates rather than conducts and would return falsely comfortable
  numbers.
- **No model benchmark on silicon.** The planner's accuracy figures come
  from an evaluation harness, and the resident set against the computed
  4.45 GiB budget has never been measured on an RK3576.
- **Script coverage and non-Latin read-back** are stated limits, not
  solved problems (#233, #234).
- **Retention.** The journal processes personal data once it names an
  operator reference, and a hash-chained journal cannot have a record
  deleted from its middle. The retention answer is an adviser question,
  not a design one (#304).

## 10. Open decisions with dates

| # | Decision | Deadline |
|---|---|---|
| 302 | Sealed shell versus the Battery Regulation. Art. 11(3)'s two limbs read in audit 67: the exemption, if it holds, rests on the real-time clock and the device's main function, not on tamper-evidence. Otherwise make the cell user-replaceable or remove it | **18 February 2027**, per unit |
| 303 | ElektroG registration with stiftung ear | before the first sale |
| 304 | Journal retention under GDPR | before the first unit holds real operator references |
| 25 | Business structure and SOFA status | before any sale |

---

*Not legal advice. Not a certification. The CE regimes above are mapped from
primary sources where they were read and marked* **to verify** *where they
were not; the register and its basis per instrument is a separate
product and is available on request.*
