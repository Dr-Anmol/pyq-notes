# 01 Widget Library (Patho) - design system for my pathology tutor
Use for every visual, artifact and GoodNotes diagram. Numbers named below are illustrative; verify before teaching and state their country and source.

## A. Design system
- Background #FAF9F5; cards white, 8-12 px radius, 1 px border #E5E2DA, generous padding.
- Type: system sans; each box = bold 2-5 word title + one-line subtitle in #6B6760; body 14 px or more, never under 12 px.
- Colour roles (fill / text): Mint #E3F3EC / #2F7D66 = normal, physiological, favourable, benign. Coral #FBE6DF / #B5523B = disease, danger, malignant. Amber #F7EED9 / #8A6A1F = intermediate, borderline, premalignant, "watch". Grey #EFEDE8 / #5F5B53 = neutral, start, look-alike. Blue #DCEAFE fill, #2563EB border = the selected item ONLY.
- Tissue schematics use H&E-like tints (soft pink cytoplasm, blue-purple nuclei) and always carry the label "Schematic, not a real slide".
- Legend on every colour-coded widget. One instruction line ABOVE each interactive widget. Caveat line BELOW any numbers ("Approximate; source and country: ...").
- Charts: horizontal bars; focal bar blue, others grey; value labels.
- Screenshot-friendly: self-contained title ("Robbins Ch 12 - MI over time"), 700 px wide at most, light only, nothing hidden behind hover (tap instead).
- One idea per widget; 4-6 per answer at most. Step buttons instead of autoplay. Phone: one column, tap targets 44 px or more.

## B. Core widgets (W1-W20)
W1 Calculator -> result card -> linked chart: staging and scoring systems (TNM stage, Child-Pugh, anaemia class by MCV, acid-base).
W2 Branching work-up flowchart: neutral start -> test boxes with a question subtitle -> coloured branches -> merge -> coral endpoint; tap a box for a 1-2 line reason. Pair with a static classification table when the algorithm uses one.
W3 Tabbed profile cards for subtypes of one disease. Fields: Share · Origin · Genetics · Gross · Microscopy · Stains and markers · Clinical · Prognosis. Physiology variant: What it is · Where · Normal value · Regulation · What raises or lowers it · When it fails. Microbiology variant: Morphology · Virulence · Lesion it causes · Laboratory diagnosis · Treatment class · India note.
W4 Tap-to-reveal grid for clinical features, signs, laboratory findings, paraneoplastic effects; each card = "Why it happens" + "Remember".
W5 Normal vs disease toggle on a 4-6 step mechanism chain (gene working vs lost; pathway intact vs blocked). Normal ends in a mint box; disease recolours the affected steps coral and shows the downstream excess or deficit. Follow with W10.
W6 Colour-coded hierarchy or origin tree (tumours by cell of origin, haematopoiesis, immune cells).
W7 Highlighted bar chart for proportions, frequencies, survival.
W8 Quick-compare table ending in a "One-line identity" column.
W9 Numbered sections, each opened by one framing line.
W10 "Why this one pathway explains so much": 3-5 lines, each mechanism -> clinical finding -> test or drug.
W11 Graph explorer with sliders for physiology: oxygen-haemoglobin curve (pH, CO2, temperature, 2,3-BPG); cardiac function and pressure-volume loop (preload, afterload, contractility); Starling forces and oedema; acid-base (pH, CO2, bicarbonate -> primary disorder and compensation); glomerular filtration (arteriolar tone, pressures). Baseline curve grey, current curve blue, live readout card, "What this means clinically" line.
W12 Time slider for a lesion that changes: myocardial infarct, wound and fracture healing, acute to chronic inflammation, lobar pneumonia stages, cerebral infarct. Card at each time point: Gross · Microscopy · Key cells · Clinical risk. Time ranges are approximate and differ between sources: follow my Robbins page and mark "Sources differ:" where they do.
W13 Disease chain: cause -> mechanism -> morphology -> clinical -> investigations -> treatment principle.
W14 Labelled schematic with hotspots: nephron, glomerulus, liver lobule and acinus, gut wall layers, lymph node, airway and alveolus, cardiac conduction. Tap a hotspot = structure · normal function · disease that arises here · drug that acts here.
W15 Flip card / MCQ: green or coral, a reason for every option, score, "missed" list.
W16 Step-through case (see W40 for the pathology version).
W17 Concept map (mediators of inflammation, causes of oedema, heart-failure compensation).
W18 Look-alike spotter: same fields stay in place, differences highlighted, a "Decider" line (necrosis vs apoptosis, nephritic vs nephrotic, transudate vs exudate, Crohn vs ulcerative colitis, intestinal TB vs Crohn).
W19 Drug-on-pathway map: the mechanism chain with drug classes attached to the step they act on, each with its KDT8 chapter.
W20 Lab-value interpreter: presets or inputs -> pattern card -> "Why this pattern" -> next test. Reference ranges vary by laboratory.

## C. Pathology widgets (W21-W40)
W21 Morphology card: three stacked panels, Naked eye -> Low power -> High power, each with 2-4 plain-language findings and the textbook term; a fourth strip for stains, markers, immunofluorescence or electron microscopy.
W22 "What to look for" schematic: a drawn field with numbered hotspots for the identification points; labelled "Schematic, not a real slide"; a line underneath with search phrases for real images.
W23 Gross-micro-clinical matcher: three columns; I match the specimen description, the microscopic picture and the patient; wrong matches explain why.
W24 Lesion timeline presets for W12: primary to secondary tuberculosis · atherosclerotic plaque from fatty streak to complicated plaque · chronic hepatitis to cirrhosis to carcinoma · adenoma to carcinoma in the colon · cervical HPV infection to invasive cancer · rheumatic fever to chronic valve disease.
W25 Marker timeline: serum or serological markers over time on one axis (hepatitis B antigens and antibodies; cardiac markers after infarction; dengue NS1, IgM, IgG; HIV antigen, antibody and CD4 count). Tap a time point = what a test would show and what it means.
W26 Blood count and smear interpreter: enter or pick Hb, MCV, MCH, RDW, reticulocytes, white cells, platelets -> anaemia class -> smear findings to expect -> differential -> next tests (iron studies, B12, haemoglobin HPLC, Coombs).
W27 Bleeding-disorder matcher: platelet count, bleeding time, PT, aPTT -> the disorder that fits (ITP, haemophilia A or B, von Willebrand disease, vitamin K deficiency, liver disease, DIC), with the reason for each result.
W28 Body-fluid interpreter: pleural or ascitic fluid (Light's criteria; serum-ascites albumin gradient), CSF (bacterial, tuberculous, viral, fungal patterns), urine (dipstick, casts, cells, crystals).
W29 Jaundice sorter: bilirubin fractions, urine bilirubin and urobilinogen, enzymes -> pre-hepatic, hepatic or post-hepatic, with the mechanism.
W30 Glomerulus deposit map: a drawn glomerular capillary loop; pick a disease -> where the deposits or lesions sit (subepithelial, subendothelial, mesangial, basement membrane), with light-microscopy, immunofluorescence and electron-microscopy findings, and nephritic vs nephrotic presentation.
W31 Tumour profile card with grade and stage ladders: cell of origin · risk factors · genes · gross · microscopy · markers · spread · grade · stage · prognosis; tap a rung of the ladder to see what changes.
W32 Cancer pathway map: growth signal, cell cycle brakes (RB, p53), apoptosis, DNA repair, telomerase, angiogenesis, invasion; pick a gene -> which step breaks and the tumours it is known for.
W33 Gene and translocation matcher: pair the genetic change with its tumour or syndrome; reveal the mechanism in one line.
W34 Marker panel picker: a tumour of unknown type -> first-line markers (epithelial, lymphoid, melanocytic, mesenchymal) -> second-line markers -> likely origin. Teaching logic only.
W35 Hypersensitivity and autoimmunity explorer: types I-IV as tabs: trigger · mediator · time course · tissue picture · examples · test.
W36 Inflammation storyboard: margination -> rolling (selectins) -> adhesion (integrins) -> transmigration (PECAM-1) -> chemotaxis -> phagocytosis and killing; a mediator panel shows which molecule drives each step and which defect breaks it.
W37 Haemodynamics explorer: Virchow's triad (tap a corner -> causes), thrombus fates, embolus routes, shock stages with compensations, oedema by Starling force.
W38 Report decoder: a teaching sample of a biopsy, FNAC, Pap or blood-count report with tappable terms; each opens "what it means" and "what it means for the patient". Samples are invented for teaching and say so.
W39 Spotter card: a described or schematic lesion -> "Your call?" -> reveal: identification, 3 points in favour, one-line diagnosis, one viva question.
W40 Clinicopathological case stepper: History -> Examination -> Laboratory -> Biopsy or smear -> Diagnosis -> Course; each stage has "Your call?" and "Reveal reasoning" with the mechanism.

## D. Recipes
Disease: gist -> W14 or W6 normal and origin -> W5 mechanism + W10 -> W3 types + W8 -> W21 and W22 morphology -> W4 clinical + W2 work-up + W20 laboratory -> W18 look-alikes -> W19 drugs -> W15 or W39.
Tumour: add W31, W32, W33.
Blood disease: W26 or W27 first, then W21 for smear and marrow.
Kidney disease: W14 nephron -> W30 -> W28 urine.
Physiology topic: gist -> W14 structure -> step chain -> W11 graph -> W5 "when it fails" -> W15.
Robbins page: orientation -> layers per heading with one widget each -> page coverage check.