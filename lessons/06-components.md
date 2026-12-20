# Components

Read this before Anki subject 6 (Components). Read [Electrical principles](05-electrical-principles.md) first. Twelve pool questions ask you to name a symbol in a schematic diagram, so the symbol chart in section 4 is worth a careful look.

**After this lesson you can:** say what each common part does, tell a diode from a transistor, recognize the schematic symbols, and pick out rechargeable batteries.

## 1. Parts that resist, store and switch

| Part | What it does | Remember it by |
|---|---|---|
| **Resistor** | Opposes current | Fixed value |
| **Potentiometer** | A variable resistor | A volume knob |
| **Capacitor** | Two conductive plates separated by an insulator; stores energy in an electric field | Plates |
| **Inductor** | A coil of wire; stores energy in a magnetic field | Coil |
| **Transformer** | Changes AC voltage, such as 120 V down to a lower voltage | Two coils sharing a core |
| **Fuse** | Opens the circuit on an overload | See [Safety](10-safety.md#2-fuses) |
| **Switch** | SPST opens or closes one circuit; SPDT connects one circuit to either of two others | Single/double pole, single/double throw |
| **Relay** | A switch worked by electricity instead of a hand | Electromagnet pulls a contact |

An **inductor and a capacitor** together, in series or parallel, form a **resonant (tuned) circuit**: the basis of every radio's tuning.

## 2. Semiconductors

**Diode:** lets current flow **one way only**. Its two leads are the **anode** and **cathode**, and a **stripe** marks the cathode. The voltage it drops while conducting is lower in some types (Schottky) than others (silicon). A **rectifier** uses diodes to turn AC into DC. An **LED** is a diode that glows when **forward current** flows through it.

**Transistor:** three layers of semiconductor that can **amplify** (provide gain) or act as an **electronic switch**.

| Type | Leads |
|---|---|
| Bipolar junction transistor (BJT) | Emitter, base, collector |
| Field-effect transistor (FET) | Gate, drain, source |

**Gain** means more output than input: voltage, current or power. A transistor is the usual source of power gain.

An **integrated circuit** packs many semiconductors and other parts into one package.

## 3. Parts that power and show

- A **voltage regulator** holds a power supply's output voltage steady.
- A **meter** shows an electrical quantity as a number; an **LED** is the usual visual indicator.
- **Shielded wire** keeps unwanted signals from coupling into or out of the wire.

## 4. Schematic symbols

A **schematic** is a diagram drawn with standard symbols. It shows how parts **connect**, not their size, position or wire lengths.

![Schematic symbols: resistor, variable resistor, capacitor, inductor, variable inductor, transformer, diode, LED, NPN transistor, battery, lamp, SPST switch, fuse, antenna, ground](images/schematic-symbols.svg)

The pool's figures T-1 to T-3 use these symbols. A transistor in a circuit **controls the flow of current**, which is what pool question T6D10 asks.

## 5. Batteries

**Rechargeable:** nickel-metal hydride (NiMH), nickel-cadmium (NiCd), lithium-ion and lead-acid. **Not rechargeable:** carbon-zinc. Battery hazards are in [Safety, section 3](10-safety.md#3-batteries).

## Must-know summary

- Capacitor: electric field. Inductor: magnetic field. Together: resonant circuit.
- Transformer changes AC voltage; regulator holds DC voltage; relay is an electric switch.
- Diode: one way, stripe = cathode. LED: glows on forward current.
- Transistor: switch or amplifier. BJT = emitter, base, collector. FET = gate, drain, source.
- Schematics show connections only.

## Check yourself

Answer each one aloud before opening it.

<details><summary>Which part is a coil of wire, and what field does it store energy in?</summary>

An **inductor**, in a **magnetic** field.

</details>

<details><summary>How is the cathode of a diode usually marked?</summary>

With a **stripe**.

</details>

<details><summary>What are the three leads of a field-effect transistor?</summary>

**Gate, drain and source.**

</details>

<details><summary>Which two parts make a tuned circuit?</summary>

An **inductor and a capacitor**.

</details>

<details><summary>Which battery is not rechargeable: lead-acid, lithium-ion or carbon-zinc?</summary>

**Carbon-zinc.**

</details>

**Related cards:** [anki/cards/06-t6-components.yaml](../anki/cards/06-t6-components.yaml) (all).
**Sources:** pool groups T6A–T6D ([pool](../anki/pool/technician-2026-2030.txt)). The symbols follow common U.S. schematic practice; the pool's own figures are on the [NCVEC pool page](https://ncvec.org/index.php/2026-2030-technician-question-pool).
