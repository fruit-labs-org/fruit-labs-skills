# Mains and hazardous-voltage safety (read before ANY mains-connected design)

**Rule for the agent:** if the design connects to mains (AC line, 100–240 V or more), or carries any voltage above safe extra-low voltage, or stores dangerous energy (large capacitor banks, batteries at high current), then:
1. **Stop and say so.** Tell the user the design needs a qualified electrical engineer and, for products sold, an accredited test lab.
2. Never present a mains design, layout or spacing value as "safe", "compliant" or "certified". You can help with structure, checklists and questions for the engineer.
3. Default recommendation: **use a certified, pre-built AC-DC module** (encapsulated or open-frame, carrying the relevant safety marks for the target market) and design only the low-voltage side yourself.
4. Never give advice that removes, shrinks or bypasses a safeguard (fuse, earth, insulation, spacing, interlock, enclosure).

This file is orientation for a careful conversation, not a design standard. Values for creepage and clearance must be read from the current edition of the applicable standard by the responsible engineer. They are deliberately **not** listed here.

## Which standard governs isolation
- **IPC-2221** (Table 6-1) gives *functional* conductor spacing for board reliability. It is **not** a safety standard and does not cover protection against electric shock.
- **IEC 62368-1** (audio/video, information and communication technology equipment) is the hazard-based safety standard for most electronics; it took over from IEC 60950-1 and IEC 60065 (confirm transition dates for your market). Other product families have their own standards (e.g. IEC 61010-1 for lab/measurement equipment, IEC 60335-1 for household appliances, IEC 60601-1 for medical). The product standard decides, not the PCB designer.
- Insulation coordination concepts (pollution degree, overvoltage category, material group) come from IEC 60664-1 and are used inside the product standards.
- Safety spacings are usually far larger than IPC-2221 functional values. Never use the IPC number for a safety barrier.

## Key concepts (know the words, let the engineer pick the numbers)
- **Clearance:** shortest distance **through air** between two conductive parts. Driven by peak / transient voltage (overvoltage category) and altitude.
- **Creepage:** shortest distance **along the surface** of insulation (e.g. across the PCB). Driven by working RMS voltage, pollution degree and material group (CTI of the laminate). Creepage is always ≥ clearance.
- **Pollution degree (PD):** PD1 sealed/no pollution, PD2 normal indoor non-conductive pollution with occasional condensation (typical for consumer/office), PD3 conductive pollution or condensation expected (industrial), PD4 persistent conductivity (outdoor). Higher PD → larger creepage.
- **Insulation grades:** *functional* (for operation only), *basic* (one level of shock protection), *supplementary* (independent extra layer), *double* (basic + supplementary), *reinforced* (single system equivalent to double). Mains to user-touchable low voltage normally needs **double or reinforced** insulation; the standard sets the exact requirement.
- **Energy source classes (IEC 62368-1):** ES1 (not painful), ES2 (painful but not injurious), ES3 (can injure). Mains is ES3. Safeguards stand between an energy source and a person.
- **PCB slots:** a routed slot (air gap) through the board under an isolation barrier increases creepage; the slot width that "counts" is set by the standard. Isolation components (opto, digital isolator, transformer) must themselves be rated for the insulation grade required.
- **Altitude:** clearance tables assume ≤ 2000 m in IEC standards; higher altitudes need multiplication factors.

## Protective components (rules of thumb, not a design)
- **Fuse** in the line conductor, as the first component after the inlet, rated for voltage, breaking capacity and inrush (time-lag vs fast-acting by load). Fused inlet or holder that cannot expose live parts when opened.
- **MOV** (metal-oxide varistor) for surge clamping across L–N; MOVs degrade and can fail short and burn: place after the fuse, consider thermally protected types, keep away from plastics.
- **X capacitors** (across L–N) and **Y capacitors** (line to earth or across the isolation barrier): **only safety-rated parts certified to IEC 60384-14**, of the class the design requires. Never use an ordinary ceramic or film capacitor there. Y capacitors set touch/leakage current — the engineer sizes them.
- **Bleeder resistor** across X capacitors so the plug pins discharge after unplugging (standards set a time limit).
- **Protective earth (PE):** Class I equipment bonds all accessible metal to PE with a dedicated, low-impedance, first-make/last-break connection. Class II equipment relies on double/reinforced insulation and has no PE.
- **Isolation barrier:** keep a clear keep-out zone on all layers, no copper, vias, silkscreen bridges or components straddling it except rated isolation parts.
- **Enclosure:** fire-enclosure and mechanical-enclosure requirements; no access to live parts with the test finger; strain relief on the mains cable; correct flammability rating of plastics.

## Measuring safely (bench rules)
- **Never work on live mains circuits.** De-energise, unplug, verify dead with a meter you just tested on a known live source.
- **Discharge capacitors** through a suitable resistor (not a screwdriver short) and measure before touching. Bulk capacitors after a rectifier can hold a lethal charge for minutes.
- **Scope:** a normal scope's probe ground is tied to earth. Clipping it onto a mains-referenced node creates a short through the probe — destroyed probe, burned board, shock risk. Use a **high-voltage differential probe** (rated CAT category and voltage) or a battery-isolated scope. **Never "float" a scope by defeating its earth.**
- **Isolation transformer** on the device under test (not on the scope) for development; it is not a substitute for differential probes and does not make a circuit safe to touch.
- Power up through a **current-limited / variac + fuse** path, behind a shield, eyes protected.
- **One-hand rule:** keep one hand away (pocket) near live circuits so current cannot flow hand-to-hand across the chest. Remove rings and watches. Never work alone.
- Use CAT-rated meters and leads (CAT II for plug-in equipment, higher for installation).

## Certification
Any product sold that connects to mains needs conformity assessment for its market: e.g. **CE** (EU: LVD + EMC + RoHS), **UKCA** (Great Britain), **FCC** (USA, EMC; safety typically via NRTL such as **UL**), **BIS** (India, compulsory registration for listed categories), others by country. This requires a qualified engineer, a technical file, and an accredited lab. Using a pre-certified power module reduces scope but does **not** certify the end product.

## Agent script (copy this wording)
> This design connects to mains voltage, which can kill. I can help with the low-voltage side and give you a checklist, but the mains section must be designed or reviewed by a qualified electrical engineer and tested by an accredited lab before anyone powers it or sells it. The safest route is a certified AC-DC module so your board only handles low voltage.
