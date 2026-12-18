# 01 Widget Library (Pharm) - design system for my KDT tutor
Use for every visual, artifact, slide deck and GoodNotes diagram. Numbers named below are illustrative; verify before teaching.

## A. Design system
- Background #FAF9F5; cards white, 8-12 px radius, 1 px border #E5E2DA, generous padding.
- Type: system sans; each box = bold 2-5 word title + one-line subtitle in #6B6760; body 14 px or more, never under 12 px.
- Colour roles (fill / text): Mint #E3F3EC / #2F7D66 = physiological, therapeutic, desired effect, "Access" antibiotics. Coral #FBE6DF / #B5523B = toxicity, danger, contraindication, "Reserve". Amber #F7EED9 / #8A6A1F = caution, monitor, "Watch". Grey #EFEDE8 / #5F5B53 = neutral or start. Blue #DCEAFE fill, #2563EB border = the selected item ONLY.
- A step a drug acts on is shown by a dark 2 px outline plus a small tag ("blocked" or "boosted"), never by blue.
- Legend on every colour-coded widget. One instruction line ABOVE each interactive widget. Caveat line BELOW any numbers ("Approximate, textbook ranges; doses for learning only").
- Charts: horizontal bars; focal bar blue, others grey; value labels; log-dose x-axis for dose-response.
- Screenshot-friendly: self-contained title ("KDT8 Ch 9 - Adrenaline vs NA vs Iso"), 700 px wide at most, light only, nothing hidden behind hover (tap instead).
- One idea per widget; 4-6 per answer at most. Step buttons (Prev/Next) instead of autoplay, so I can screenshot each frame.
- Phone: one column, tap targets 44 px or more.

## B. Core widgets (W1-W20)
W1 Calculator -> result card -> linked chart: creatinine clearance (Cockcroft-Gault), BMI, Child-Pugh, dose by weight, CURB-65, Wells.
W2 Branching management flowchart: neutral start -> decision boxes -> coloured branches -> coral endpoint; tap a box for a 1-2 line reason. (Hypertension protocol, TB diagnosis to regimen, OP poisoning.)
W3 Tabbed profile cards: Class · Mechanism · PK · Uses · Adverse effects (why) · Contraindications · Interactions · India status. Micro variant: Morphology · Virulence · Disease · Diagnosis · Drug of choice · India note.
W4 Tap-to-reveal grid for adverse effects or uses; each card = "Why it happens" + "Remember".
W5 No-drug vs drug toggle on a 4-6 step chain; the drug state outlines the step acted on and shows the downstream effect (mint if therapeutic, coral if harmful). Follow with W10.
W6 Hierarchy tree: KDT classification (class -> subclasses -> drugs with stem; prototype starred).
W7 Highlighted bar chart: relative potency, bioavailability, protein binding.
W8 Quick-compare table ending in a "One-line identity" column.
W9 Numbered sections, each opened by one framing line.
W10 "Why this one mechanism explains so much": mechanism -> effect -> use -> adverse effect.
W11 Graph explorer with sliders (engine for W21 and W22).
W12 Time slider: onset, peak, duration; extrapyramidal effects over time; warfarin onset; withdrawal timelines.
W13 Disease-to-drug chain: cause -> mechanism -> target -> drug -> monitoring -> ADR.
W14 Schematic with hotspots: nephron and diuretics, synapse, gut wall, eye (glaucoma drugs), cardiac conduction (antiarrhythmics).
W15 Flip card / MCQ: green or coral, a reason for every option, score, "missed" list.
W16 Step-through case: History -> Exam -> Labs -> Diagnosis -> Prescription -> Monitoring and ADRs.
W17 Concept map (drugs on the renin-angiotensin system, the eicosanoid family).
W18 Look-alike spotter: same fields stay in place, differences highlighted, a "Decider" line (heparin vs LMWH vs fondaparinux).
W19 Drug-on-pathway map: pathway chain with drug pills at the step they act on; tap = class · mechanism · key adverse effect · why.
W20 Lab interpreter: INR, aPTT, drug levels (lithium, digoxin, phenytoin), liver and kidney tests for dose adjustment.

## C. Pharmacology widgets (W21-W38)
W21 Dose-response explorer: log-dose curves; sliders for potency (EC50) and efficacy (Emax); full, partial, inverse agonist; competitive antagonist (parallel right shift, same Emax) vs non-competitive (Emax falls); spare-receptor toggle; quantal panel with ED50, TD50, LD50 and a therapeutic index readout.
W22 PK simulator: route (IV bolus, oral, infusion), dose, interval, F, Vd, CL -> plot with Cmax, Tmax, AUC; half-life = 0.693 x Vd / CL; steady state at about 4-5 half-lives; loading dose = target concentration x Vd / F; maintenance dose rate = target concentration x CL / F; toggles for kidney or liver impairment and enzyme inducer or inhibitor; first-order vs zero-order mode (phenytoin, ethanol). Caveat: one-compartment teaching model.
W23 Autonomic receptor explorer: tabs for alpha-1, alpha-2, beta-1, beta-2, beta-3, M1-M3, NN, NM -> G-protein (Gq, Gi, Gs) or ion channel -> second messenger -> organ effects; "Compare catecholamines" (adrenaline, noradrenaline, isoprenaline, dopamine) on BP, heart rate, resistance; "Dale's vasomotor reversal" button.
W24 Pathway presets for W19: renin-angiotensin system · coagulation cascade and platelets · arachidonic acid (COX-1, COX-2, LOX) · insulin secretion (K-ATP, GLP-1, DPP-4) and SGLT2 · nephron and diuretics · bacterial targets (wall, 30S, 50S, DNA gyrase, folate) · HIV life cycle · TB drug targets · cell cycle and anticancer drugs · synapse and psychiatric drugs.
W25 CYP450 interaction visualiser: pick drug A and drug B -> shared enzyme (3A4, 2C9, 2C19, 2D6, 1A2) -> inducer, inhibitor, substrate -> "Level up or down, effect, what to do" card; P-glycoprotein toggle.
W26 Antibiotic spectrum grid: rows = antibiotics; columns = Gram-positive, Gram-negative, anaerobes, atypicals, MRSA, Pseudomonas; AWaRe colour tag. Caveat: spectra vary with local resistance.
W27 ADR explorer: Type A (augmented, dose-related) vs Type B (bizarre, idiosyncratic or immune), then C, D, E, F; tap an ADR -> mechanism -> prevention and monitoring -> reporting reminder (PvPI).
W28 Drug card: generic name and stem · class and prototype · mechanism · PK · uses (India first) · adverse effects with reasons · contraindications · interactions · dose (learning only) · What I tell the patient · What I monitor · special groups · India line with trust marks · mnemonic if any.
W29 Antidote and toxicology matcher: poison -> toxidrome -> antidote -> mechanism -> key steps. Organophosphate (atropine + pralidoxime) · snakebite (polyvalent antivenom) · paracetamol (N-acetylcysteine) · methanol (fomepizole or ethanol, folinic acid, dialysis) · aluminium phosphide (no antidote; supportive) · opioids (naloxone) · benzodiazepines (flumazenil, with caveats) · digoxin (Fab fragments) · iron (desferrioxamine) · warfarin (vitamin K, PCC) · heparin (protamine) · dabigatran (idarucizumab) · cyanide (hydroxocobalamin, or nitrites + thiosulfate) · datura or atropine (supportive, physostigmine in selected cases) · lead (CaNa2EDTA, succimer) · arsenic and mercury (dimercaprol, succimer) · copper (penicillamine) · isoniazid (pyridoxine) · methotrexate (folinic acid) · beta-blocker (glucagon) · calcium-channel blocker (calcium, high-dose insulin) · tricyclics (sodium bicarbonate) · methaemoglobinaemia from dapsone or nitrites (methylene blue). Caveat: follow current national protocols.
W30 Prescription-writing practice in Indian format (see file 11): I fill the template, the checker flags errors.
W31 Special-groups dial: pregnancy · lactation · child (weight-based) · elderly · kidney (Cockcroft-Gault built in) · liver (Child-Pugh) -> per-drug advice card.
W32 Drug-discovery timeline with tap cards linked to file 09.
W33 Mechanism storyboard: 4-8 scenes with Prev/Next, each a mini-diagram and a caption.
W34 Mnemonic card: cue (large) -> decode table -> scene sketch -> recall tip -> "leaves out".
W35 Slide-deck plan: title · roadmap · gist · target physiology · mechanism · classification tree · 3-6 drug cards · adverse-effect reasons · India box · updates · mnemonic · 5 recall questions.
W36 Patient counselling card: how to take it (with food? time of day?) · what to expect · what to avoid · warning signs that mean "come back" · a 3-line script in simple Hindi-English.
W37 Prescription audit: a sample prescription with tappable faults (brand only, no duration, illegible dose form, irrational combination, interaction, missing registration number); score and corrected version.
W38 "KDT8 says -> Now" card: two columns (textbook, current), the reason for the change, source and date.

## D. Recipes
Drug class: gist -> W14 anatomy -> W5 or W19 mechanism -> W6 KDT classification -> W3 or W28 cards -> W4 adverse-effect reasons -> W18 look-alikes -> India line and updates -> W15.
Single drug: W28 -> W19 -> W25 -> W31 -> W36.
General pharmacology concept: gist -> W21 or W22 -> W10 -> W8 -> W15.
KDT page: orientation -> layers per heading with one widget each -> page coverage check.
Toxicology: W29 -> W16 case -> W2 protocol.