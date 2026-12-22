# Pharmacology progress

## Now
- **Next to write (Claude Duet):** redo, not new batches, unless Anmol says otherwise: Unit 1 is fully redone: all 103 Unit 1 answer files pass depth_check (22 Dec 2026). Next is the rest of the Needs redo list in plan order, starting with Unit 2 · Long questions · Batch 2, but only when Anmol says so. Unit 3 Long Batch 2 waits (CNS-A6, A7 drafts not pushed, written before the depth bar: redo them too).
- **Next to build (PHARMA project thread):** batches that pass depth_check and are ready: (1) DONE 20 Dec: Unit 1 · Long questions · Batch 1 rebuilt; next (2) REBUILD Unit 1 · Long questions · Batch 2 (ANS-A1, A2, A3, A4, A7): both old PDFs are the thin version, so replace them; (3) Unit 2 · Long questions · Batch 1 (CVS-A1 to A5); (4) Unit 1 · Long questions · Batch 3 (ANS-A8 to A15), redone 20 Dec 2026; (5) Unit 1 · Long questions · Batch 4 (RS-A1, A2, A4, A8), redone 20 Dec 2026; (6) Unit 1 · Explain why · Batch 1 (GEN-B1 to B7, ANS-B1 to B3), redone 21 Dec 2026; (7) Unit 1 · Explain why · Batch 2 (ANS-B4 to B15), redone 21 Dec 2026; (8) Unit 1 · Explain why · Batch 3 (ANS-B16, B17, RS-B1 to B8), redone 21 Dec 2026; (9) Unit 1 · Mechanism · Batch 1 (GEN-C1, ANS-C1 to C4, C6 to C8), redone 21 Dec 2026; (10) Unit 1 · Short notes · Batch 1 (GEN-D1 to D9), redone 22 Dec 2026; (11) Unit 1 · Short notes · Batch 2 (GEN-D10 to D18), redone 22 Dec 2026; (12) Unit 1 · Short notes · Batch 3 (GEN-D19 to D27), redone 22 Dec 2026; (13) Unit 1 · Short notes · Batch 4 (GEN-D28 to D35, D37), redone 22 Dec 2026; (14) Unit 1 · Short notes · Batch 5 (GEN-D38, ANS-D1 to D3, D5, RS-D1 to D3), redone 22 Dec 2026. Fill each batch's PHOTO NEEDED notes (keys in its Status line), build all files of the batch in one PDF and look at every page. Every other written batch is on the Needs redo list below: do not build those. Before any build, run `python3 tools/depth_check.py` on the batch's files: all must PASS.
- **B/C/D models APPROVED (Anmol, 20 Dec 2026: "this is the level that I want"):** GEN-B1 (explain why), GEN-C1 (mechanism) and GEN-D1 (short note), v2, are the models for every B, C and D file. Start each new or redone B/C/D file from its model, never from an older file: 5 pages plus the night page, a graph or chart on every page, 4–6 charts and 6–9 photos (docs/FORMAT.md, "Visual standard"). depth_check now holds B, C and D to these models (docs/DEPTH.md), so every other B/C/D file written so far is below the bar and on the Needs redo list. PDF: Samples-ExplainWhy-Mechanism-ShortNote-v2.pdf. Photos: Wikimedia refuses originals and odd thumbnail sizes (429/400); tools/photos.py fetches standard thumbnail widths.
- **Charts on long answers (answered by Anmol, 20 Dec 2026):** a chart on every page is **not a hard and fast rule for long questions**. His words: when more charts can help, add them; when they won't help, leave them out. Use a chart where it explains something; never add charts just to fill a page. The long bar in depth_check stays as it is. B, C and D keep their approved models (chart on every page). On 20 Dec the Build PDF thread reviewed the chartless pages of Unit 1 Long Batches 1–2 and Unit 2 Long Batch 1 on this basis and added 19 charts only where they explain something (listed in each batch's Status line); pages that read best as a table were left alone.
- **Depth first (Anmol, 20 Dec 2026):** no time or token limit; depth over batch count. Every file follows docs/DEPTH.md and must PASS `python3 tools/depth_check.py` before it is marked written. Reports list each question's counts next to GEN-A1/GEN-B1 (`--report`).
- **Depth redo:** on 20 Dec 2026 only 12 of 193 written files passed the bar. Later that day the B/C/D bar was raised to the approved models; now 19 of 191 pass (list under Needs redo). Redo in plan order, one batch when Anmol asks. Done so far: Unit 2 Long Batch 1, Unit 1 Long Batches 1, 2, 3 and 4 (20 Dec 2026), Unit 1 Explain why Batches 1, 2 and 3 and Unit 1 Mechanism Batch 1 (21 Dec 2026), Unit 1 Short notes Batches 1 to 5 (22 Dec 2026): Unit 1 complete. Each redone batch's Status line says "redone to depth".
- Anmol only says "write the next batch" (Duet) or "build the next batch" (PHARMA thread). Each reads this section, does that batch, then moves its marker to the next batch in the plan below and updates the batch's Status line. Tell Anmol the batch by its name and topics, not just the codes.
- Order: Pharma Unit 1 batches in the order below (long, explain why, mechanism, short notes). Patho and micro are paused until Anmol finalises their profiles (they will get the same kind of plan); until then, after Pharma Unit 1 ask Anmol what comes next.

Update this after every delivered PDF. IDs from banks/text/pharmacology_pyq.md.

## Plan (2026-12-19)
Unit by unit (bank blocks; Unit 1 = GEN + ANS + RS). Subject order: Pharma Unit 1 → Patho Unit 1 → Micro Unit 1, then next units. Restart Unit 1 from the beginning: **long questions (A) first**, 5 per PDF; then Explain why (B) from GEN-B1, Mechanism (C) from GEN-C1, Short notes (D) from GEN-D1 (the three approved models, 20 Dec 2026).

## Workflow (decided 2026-12-19)
- Claude Duet (no Chrome, no Wikipedia) WRITES question files, pushes them, and adds a progress row "question file only, PDF to build".
- The PHARMA project thread (Chrome + Wikipedia) BUILDS: renders the PDF, fixes layout, adds new photos, checks facts, pushes, sends the PDF to Anmol.
- Anmol just says "build" in the PHARMA thread; it reads this file to see what is waiting. Only one place works on a question at a time.


## Needs redo (below the depth bar, checked 20 Dec 2026)
Rule for the PHARMA build thread: **never build a batch on this list.** When a batch is redone and every file passes `python3 tools/depth_check.py`, the writer removes it from this list and sets its Status to "redone to depth, passes depth_check". If the batch was already built, the Status adds "REBUILD NEEDED: old PDF is the thin version".

Result of the check over every written batch (20 Dec 2026, after the B/C/D bar was raised to the approved models): only these pass: GEN-A1 to A4, A6, A7, ANS-A1 to A4, A7, CVS-A1 to A5, and the three models GEN-B1, GEN-C1, GEN-D1. GEN-B2 to B4, B7, ANS-B2 to B4 and B9 passed the old B bar but are below the new one (too few charts and photos, fewer than 5 pages).

Redo order (Anmol, 20 Dec): Unit 2 Long Batch 1 first (night of 19–20 Dec), then Unit 1 Long Batches 1 and 2 (already built), then the rest in plan order.

Redone on 20 Dec 2026 and now passing, but the PDFs Anmol has are the thin version, so REBUILD NEEDED (no longer on this list):
- Unit 1 · Long questions · Batch 1 (GEN-A4, A6, A7 rewritten; GEN-A2, A3 already passed)
- Unit 1 · Long questions · Batch 2 (ANS-A1, A2, A3, A4, A7 rewritten)

Written, not built, redo before building (plan order):
- Unit 2 · Long questions · Batches 2 to 5 (Batch 1 redone and passing, 20 Dec)
- Unit 2 · Explain why · Batches 1 to 3
- Unit 2 · Mechanism · Batches 1 to 3
- Unit 2 · Short notes · Batches 1 and 2
- Unit 3 · Long questions · Batch 1

## Batch plan (2026-12-19)
Batches follow the bank order inside each unit: long questions 5 per PDF (Unit 1 keeps its earlier 4-PDF split), the other groups up to 10 per PDF. Codes are lead questions; rewordings in brackets are covered on the lead's pages. Status: to write → written (not built) → built (date, PDF).

### Pharma Unit 1 (GEN + ANS + RS)

**Long questions** (20 to prepare, plus GEN-A1 done, 4 batches)
1. **Unit 1 · Long questions · Batch 1 of 4**: Clearance, half-life; Routes; Metabolism; Bioavailability  
   Codes: GEN-A2, GEN-A3 (+A5), GEN-A4 (+A8), GEN-A6, GEN-A7  
   Status: REBUILT 2026-12-20 (Build PDF thread) at full depth: Pharma-U1-Long-Batch1.pdf, 43 pages, replaces the thin version. 9 charts added where they help (GEN-A2 case flow; GEN-A3 routes tree, first pass; GEN-A4 paracetamol/NAC, metabolism outcomes, warfarin interaction bars; GEN-A6 factors, crossover study; GEN-A7 thrush case flow); all 4 photos filled (nac_tabs, chloramphenicol_pack, rifampicin_powder, levothyroxine_pack).
2. **Unit 1 · Long questions · Batch 2 of 4**: OP poisoning; Anaphylaxis; Glaucoma; Myasthenia gravis  
   Codes: ANS-A1 (+A5), ANS-A2 (+A6), ANS-A3, ANS-A4, ANS-A7  
   Status: redone to depth, all 5 pass depth_check (20 Dec 2026). REBUILD NEEDED: the old PDF (built 2026-12-20, Pharma-U1-Long-Batch2.pdf, 43 pages) is the thin version. Build prep done 20 Dec 2026 (Build PDF thread): 7 charts added where they help (ANS-A1 atropine titration, AChE recovery carbamate vs OP; ANS-A2 first 5 minutes, adrenaline vs noradrenaline; ANS-A3 glaucoma drops in asthma; ANS-A4 MG pathology flow; ANS-A7 OP treatment order); 9 photos filled. Still no free photo found for: punctal_occlusion (ANS-A3), ice_pack_test, pyridostigmine_strip (ANS-A4), neostigmine_amp (ANS-A7); those notes stay. Builds clean: 44 pages.
3. **Unit 1 · Long questions · Batch 3 of 4**: Glaucoma; Receptors, Alzheimer's; OP poisoning; Atropine; Beta blockers  
   Codes: ANS-A8 (+A11, A13), ANS-A9, ANS-A10, ANS-A12, ANS-A14, ANS-A15  
   Status: redone to depth, all 6 pass depth_check (20 Dec 2026), not built. 5–6 charts and 5–6 photo slots each (it happens to have a chart or sketch on every page; long answers don't need that). Photo needed: acute_glaucoma_eye, punctal_occlusion, latanoprost_lashes, glaucoma_field (ANS-A8); amanita_muscaria, tobacco_plant, nicotinic_receptor, tiotropium_inhaler (ANS-A9); atropine_amp, pam_vial, icu_ventilator (ANS-A10); dilated_pupil, atropine_amp (ANS-A12); datura_plant, datura_seeds, dilated_pupil, physostigmine_amp (ANS-A14); metoprolol_strip, bp_measure, raynaud_hands, glucometer (ANS-A15). Same keys as Batches 1–2 where they repeat. Checked: atropine doubling and pralidoxime (Eddleston, Lancet 2008), physostigmine dose (Quebec antidote guide), NLEM lines. Check page fit after filling photos.
4. **Unit 1 · Long questions · Batch 4 of 4**: Acute asthma; Asthma drugs  
   Codes: RS-A1 (+A3, A7), RS-A2, RS-A4 (+A5, A6), RS-A8  
   Status: redone to depth, all 4 pass depth_check (20 Dec 2026), not built. 4–5 charts and 5–6 photo slots each. Photo needed: peak_flow (RS-A1); theophylline_sr (RS-A2); nasal_polyps, hydrocortisone_vial, montelukast_chewable (RS-A4); hand_tremor, ecg_hypokalaemia, salbutamol_tablets (RS-A8). Library photos used: nebuliser, spacer_mdi, oral_thrush, cush_face, inhaler_cipla. New charts: asthma-action-plan, seasonal-asthma-timeline, asthma-route-map, saba-vs-laba, salbutamol-side-map. Checked: adult and child doses (MSF clinical guideline 2023), GINA 2019 (Respiratory Research 2019 review), NLEM 2022 lines. Check page fit after filling photos.

**Explain why** (30 to prepare, 3 batches)
1. **Unit 1 · Explain why · Batch 1 of 3**: Pharmacovigilance; Bioavailability; Clinical trials; Routes; Clearance, half-life; Modifying factors; Atropine; Anaphylaxis; Glaucoma  
   Codes: GEN-B1, GEN-B2, GEN-B3, GEN-B4, GEN-B5, GEN-B6, GEN-B7, ANS-B1, ANS-B2 (+B7), ANS-B3  
   Status: GEN-B1 done (approved model, 20 Dec 2026; in Samples-ExplainWhy-Mechanism-ShortNote-v2.pdf). The other 9 redone from GEN-B1 to depth, all pass depth_check (21 Dec 2026), not built: 5 pages + night page, 5–6 charts and 6–7 photo slots each. Photo needed: enteric_coated, generic_brands, tetracycline_milk (GEN-B2); consent_form, placebo_tablets, adr_form (GEN-B3); fingertip_unit (GEN-B4); lab_analyser (GEN-B5); thrombophlebitis, crash_cart (GEN-B6); paediatric_syringe, dispersible_tablet, neonatal_jaundice, tetracycline_teeth (GEN-B7); dilated_pupil, fundus_photo (ANS-B1); angioedema_lips, adrenaline_ampoule, anaphylaxis_kit (ANS-B2); pilocarpus_plant, acute_glaucoma_eye, laser_iridotomy (ANS-B3). New charts: ionisation-absorption, rct-design, rule-of-three, drug-dev-timeline, skin-absorption-sites, steroid-potency-ladder, lithium-level-raisers, iv-giving-modes, iv-hazards, neonate-disasters, paed-dose-methods, pupil-two-muscles, glaucoma-pilo-place. Checked: NLEM 2022 lines (mydriatics, glaucoma, anaphylaxis). Check page fit after filling photos.
2. **Unit 1 · Explain why · Batch 2 of 3**: Myasthenia gravis; Atropine; Glaucoma; Beta blockers; Dopamine; OP poisoning; Alpha blockers  
   Codes: ANS-B4, ANS-B5, ANS-B6, ANS-B8, ANS-B9 (+B10), ANS-B11, ANS-B12, ANS-B13, ANS-B14, ANS-B15  
   Status: redone from GEN-B1 to depth, all 10 pass depth_check (21 Dec 2026), not built: 5 pages + night page, 5 charts and 6 photo slots each. Photo needed: ventilator_icu, ice_pack_test, atropine_amp, edrophonium_amp (ANS-B4); hyoscine_patch_ear, inner_ear, hyoscine_tabs (ANS-B5); acute_glaucoma_eye, torch_angle_test, cold_tablets (ANS-B6); raynaud_hands, toe_gangrene, abi_doppler, propranolol_strip, smoking_cessation, raynaud_feet (ANS-B8); infusion_pump, cardiac_monitor, dopamine_vial, cath_lab (ANS-B9); pesticide_spraying, insecticide_label, household_insect_spray, atropine_amp, pam_vial (ANS-B11); adrenal_ct_pheo, pheo_specimen, postural_bp, phenoxybenzamine_caps, doxazosin_strip (ANS-B12); pyridostigmine_tabs, neostigmine_amp, calabar_bean (ANS-B13); glucometer, glucose_tablets, insulin_pen, metoprolol_strip, hypo_sweating (ANS-B14); tonometry, visual_field_loss, timolol_bottle, latanoprost_lashes (ANS-B15). New charts: edrophonium-test-steps, vomiting-pathways, motion-sickness-dos, claudication-path, shock-drug-compare, soap2-results, enzyme-recovery-race, pheo-prep-timeline, prescript-results, hypo-warning-signs. Checked: SOAP II (dopamine vs noradrenaline, AFP 2010 summary), PRESCRIPT (J Clin Endocrinol Metab 2019), NLEM 2022 lines. Check page fit after filling photos.
3. **Unit 1 · Explain why · Batch 3 of 3**: Alpha blockers; Receptors, Alzheimer's; Aspirin asthma; Acute asthma; Asthma drugs; Cough  
   Codes: ANS-B16, ANS-B17, RS-B1, RS-B2, RS-B3, RS-B4, RS-B5, RS-B6, RS-B7, RS-B8  
   Status: redone from GEN-B1 to depth, all 10 pass depth_check (21 Dec 2026), not built: 5 pages + night page, 6 charts and 8 photo slots each, about 910–950 words (GEN-B1: 984, 6, 9). Photo needed: adrenal_ct_pheo, pheo_triad, bp_monitor_high, phentolamine_amp, propranolol_strip, urine_24h, pheo_specimen (ANS-B16); alzheimer_brain, rivastigmine_patch, clock_drawing, donepezil_tabs, amyloid_pet (ANS-B17); nasal_polyps, nasal_polyps_endo, aspirin_strip, paracetamol_strip, nsaid_strips (RS-B1); child_spacer_mask, dose_counter, hand_tremor, exercise_asthma, peak_flow (RS-B2); nebuliser_respules, oxygen_flowmeter, pulse_oximeter, accessory_muscles, ecg_hypokalaemia (RS-B3); montelukast_chewable, allergic_rhinitis, exercise_asthma, pulse_oximeter, peak_flow (RS-B4); mast_cell_histology, cromoglycate_inhaler, cromoglycate_nasal, pollen, allergic_conjunctivitis (RS-B5); cough_syrup, poppy_capsule, honey_lemon, enalapril_strip, dextromethorphan_syrup, codeine_misuse_news (RS-B6); montelukast_chewable, eosinophils_smear, allergic_rhinitis, montelukast_granules, exercise_asthma, nasal_polyps_endo (RS-B7); theophylline_sr, coffee_tea, cigarette, aminophylline_amp, premature_incubator, ecg_svt (RS-B8). Checked: lecanemab and donanemab approvals (UW Memory and Brain Wellness Center), montelukast boxed warning (FDA, 4 Mar 2020), GINA 2019, NLEM 2022 lines. Check page fit after filling photos.

**Mechanism** (8 to prepare, 1 batch)
1. **Unit 1 · Mechanism · Batch 1 of 1**: Routes; OP poisoning; Glaucoma; Myasthenia gravis; Anaphylaxis; Atropine; Alpha blockers; Dopamine  
   Codes: GEN-C1, ANS-C1 (+C5), ANS-C2, ANS-C3, ANS-C4, ANS-C6, ANS-C7, ANS-C8  
   Status: GEN-C1 done (approved model, 20 Dec 2026). The other 7 redone from GEN-C1 to depth, all pass depth_check (21 Dec 2026), not built: 5 pages + night page, 1,057–1,128 words, 6–7 charts and 9 photo slots each (GEN-C1: 1,202 words, 6 charts, 9 photos). Photo needed (49): pesticide_spraying, pam_vial, atropine_amp, muscle_fasciculation, icu_ventilator, insecticide_label (ANS-C1); acute_glaucoma_eye, acetazolamide_tabs, tonometry, dorzolamide_bottle, mountain_altitude, kidney_stone_xray (ANS-C2); pyridostigmine_tabs, ice_pack_test, thymoma_ct, ventilator_icu, glycopyrrolate_amp, ivig_bags, mg_diplopia (ANS-C3); nasal_pack, epistaxis_first_aid, littles_area_diagram, adrenaline_ampoule, silver_nitrate_cautery, lignocaine_adrenaline, bp_monitor_high, nasal_decongestant_spray (ANS-C4); dilated_pupil, retinoscopy_child, iris_ciliary_diagram, cycloplegic_refraction_chart, atropine_ointment, child_spectacles, synechiae_slitlamp (ANS-C6); bph_diagram, tamsulosin_caps, prostate_histology, uroflowmetry, dizzy_standing, retrograde_diagram, cataract_surgery, prostate_ultrasound, turp_resectoscope (ANS-C7); dopamine_ampoule, mottled_skin, urine_bag_icu, icu_monitor, phentolamine_vial, extravasation_injury (ANS-C8). New charts: oxime-evidence, ca-inhibitor-sites, acetazolamide-adrs, pyrido-day-plan, mg-new-drugs, littles-area, alpha1-gq-chain, epistaxis-steps, decongestant-rebound, m3-eye-chain, atropine-eye-uses, lamp-results, atropine-drop-safety, bph-static-dynamic, alpha1-subtypes, bph-drug-steps, ifis-cataract, renal-shock-chain, d1-camp-chain, anzics-dopamine, dopamine-infusion-dos. Checked: Eddleston Lancet 2008 (oximes), efgartigimod FDA 2021, LAMP trial (Ophthalmology 2019), AUA BPH amendment 2023, ANZICS Lancet 2000, SOAP II, Surviving Sepsis 2021, NLEM 2022 lines (tamsulosin, finasteride, prazosin not listed). Check page fit after filling photos.

**Short notes** (44 to prepare, 5 batches)
1. **Unit 1 · Short notes · Batch 1 of 5**: Pharmacovigilance; Bioavailability; Antagonism; Distribution; Receptors; Essential drugs; Tolerance; Clearance, half-life  
   Codes: GEN-D1, GEN-D2, GEN-D3, GEN-D4, GEN-D5, GEN-D6, GEN-D7, GEN-D8 (+D36), GEN-D9  
   Status: GEN-D1 done (approved model, 20 Dec 2026). The other 8 redone from GEN-D1 to depth, all pass depth_check (22 Dec 2026), not built: 5 pages + night page, 1,056–1,100 words, 6–7 charts and 8 photo slots each (GEN-D1: 1,077 words, 6 charts, 6 photos). Photo needed (19): adr_form, pv_poster (GEN-D2); enteric_coated, milk_tablets, sublingual_tablet (GEN-D3); naloxone_amp, protamine_vial, activated_charcoal (GEN-D4); dialysis_machine, chloroquine_tabs, ascites_abdomen (GEN-D5); pharmacy_label_lithium (GEN-D6); who_good_prescribing, phc_pharmacy, prescription_pad (GEN-D7); nitrate_patch_chest, angina_patch_off (GEN-D8); lab_analyser, phenytoin_caps (GEN-D9). New charts: adr-types-abcde, causality-scale, pvpi-chain, withdrawn-drugs, chelation-pairs, food-and-absorption, route-absorption-speed, drc-comp-vs-noncomp, antidote-pairs, naloxone-wears-off, body-water-spaces, vd-small-large, dialysis-and-vd, quantal-ed50-td50, low-ti-drugs, margin-of-safety, p-drug-criteria, p-drug-htn-example, p-vs-essential, good-prescription, nitrate-free-interval, tolerance-vs-dependence, cross-tolerance-pairs, tdm-indications, trough-peak-timing, vanc-trough-to-auc. Checked: NLEM 2022 lines (naloxone 4.2.7, protamine 8.2.4, activated charcoal 4.1.1, lithium 23.2.2.1, phenytoin, gentamicin, vancomycin, ciclosporin, tacrolimus; flumazenil, theophylline, GTN patch not listed), PvPI (IPC pages: 2010 start, NCC at IPC 2011, 1,075 AMCs, 1800-180-3024), FDA OTC naloxone 29 Mar 2023, vancomycin AUC consensus (Clin Infect Dis 2020), NMC generic-prescribing rule on hold (Aug 2023). Check page fit after filling photos.
2. **Unit 1 · Short notes · Batch 2 of 5**: Sources, names; Metabolism; Antagonism; Essential drugs; Clinical trials; Clearance, half-life  
   Codes: GEN-D10, GEN-D11, GEN-D12, GEN-D13, GEN-D14, GEN-D15, GEN-D16, GEN-D17, GEN-D18  
   Status: redone from GEN-D1 to depth, all 9 pass depth_check (22 Dec 2026), not built: 5 pages + night page, 1,047–1,073 words, 6 charts and 8–9 photo slots each (GEN-D1: 1,077 words, 6 charts, 6 photos). Photo needed (37): cinchona_bark, opium_poppy, penicillium_plate, insulin_vial (GEN-D10); generic_brands, cold_combination, generic_rx (GEN-D11); sublingual_tablet, portal_vein_diagram, grapefruit, suppository, propranolol_strip (GEN-D12); glucagon_kit, hypoglycaemia_check, inhaler_in_wheeze (GEN-D13); rare_disease_day, enzyme_infusion, dna_helix, antidote_vial, genetic_counselling, gaucher_spleen (GEN-D14); nlem_cover, district_hospital_store, phc_pharmacy (GEN-D15); consent_form, placebo_tablets, lab_rats, ethics_committee, adr_form (GEN-D16); pill_timer, kidney_function_report, dialysis_machine (GEN-D17); magnesium_sulphate, af_ecg, syringe_pump, ecg_monitor, chloroquine_tabs (GEN-D18). New charts: plant-drug-pairs, microbe-drug-pairs, biotech-drugs, semi-synthetic-examples, drug-stem-clues, generic-vs-brand, lasa-names, bioequivalence-check, high-first-pass-drugs, routes-skip-liver, liver-disease-first-pass, insulin-glucagon, physio-vs-pharmaco-antag, rare-disease-thresholds, orphan-incentives, rare-disease-groups, orphan-path, orphan-examples-map, nlem-history, essential-uses, blinding-levels, trial-ethics, halflife-examples, steady-state-climb, loading-vs-maintenance, loading-dose-drugs. Checked: NLEM 2022 (PIB 13 Sept 2022: 384 medicines, 27 categories, 34 added, 26 dropped), first NLEM 1996 (PMC review), price control via DPCO/NPPA, NDCT Rules 19 Mar 2019 (orphan ≤5 lakh people, trial waivers, compensation), National Policy for Rare Diseases 2021 (₹50 lakh, 8 CoEs, 3 groups), FDA Casgevy 8 Dec 2023, NMC generic rule on hold Aug 2023. Check page fit after filling photos.
3. **Unit 1 · Short notes · Batch 3 of 5**: Distribution; Essential drugs; Receptors; Antagonism; Metabolism; Sources, names  
   Codes: GEN-D19, GEN-D20, GEN-D21, GEN-D22, GEN-D23, GEN-D24, GEN-D25, GEN-D26, GEN-D27  
   Status: redone from GEN-D1 to depth, all 9 pass depth_check (22 Dec 2026), not built: 5 pages + night page, 1,048–1,068 words, 120–137 exam-answer words, 6–7 charts and 8 photo slots each (GEN-D1: 1,077 words, 129 exam-answer words, 6 charts, 6 photos). Photo needed (34): albumin_bottle, neonatal_jaundice, nephrotic_face, liver_cirrhosis_abdomen (GEN-D19); enzyme_replacement_vial, who_eml_cover, gaucher_spleen, rare_disease_day (GEN-D20); buprenorphine_sl_tab, aripiprazole_strip, sinus_bradycardia_ecg, ost_clinic (GEN-D21); cotrimoxazole_strip, parkinson_tremor, fdc_cough_syrup (GEN-D22); hepatocyte_ser_em, succinylcholine_vial, enalapril_strip, paracetamol_strip (GEN-D23); st_johns_wort, carbamazepine_strip, neonatal_jaundice (GEN-D24); thiopentone_vial, anaesthesia_induction, recovery_room, propofol_ampoule (GEN-D25); pheochromocytoma_ct, propranolol_strip, naloxone_nasal_spray, cetirizine_strip (GEN-D26); barium_meal_xray, fluorescein_cornea, mantoux_test, ct_contrast_angio (GEN-D27). New charts: albumin-vs-aag, displacement-interactions, hypoalbumin-free-drug, ppb-consequences, essential-vs-orphan, intrinsic-activity-drc, buprenorphine-ceiling, partial-agonist-examples, inverse-agonist-concept, synergy-useful-pairs, synergy-harmful-pairs, cotrimoxazole-sequential, phase1-reactions, cyp-families, prodrug-activation, inducer-list, induction-interactions, inducer-vs-inhibitor, auto-induction, redistribution-curves, tissue-perfusion-order, repeated-dose-fat, receptor-blocker-classes, antagonist-terms, contrast-safety, function-tests, eye-diagnostic, contrast-media-types. Checked: India banned 156 fixed-dose combinations in Aug 2024 (Business Standard; AIR News); plus NLEM 2022, NDCT Rules 2019, rare disease policy 2021 and FDA OTC naloxone (29 Mar 2023) from earlier batches. GEN-D21 related-PYQ link fixed to GEN-D37 (GPCR). Check page fit after filling photos.
4. **Unit 1 · Short notes · Batch 4 of 5**: Receptors; Modifying factors; Metabolism; Clearance, half-life; Essential drugs; Routes; Tolerance  
   Codes: GEN-D28, GEN-D29, GEN-D30, GEN-D31, GEN-D32, GEN-D33, GEN-D34, GEN-D35, GEN-D37  
   Status: redone from GEN-D1 to depth, all 9 pass depth_check (22 Dec 2026), not built: 5 pages + night page, 1,036–1,060 words, 124–132 exam-answer words, 6 charts and 8 photo slots each (GEN-D1: 1,077 words, 129 exam-answer words, 6 charts, 6 photos). Photo needed (37): organ_bath, furosemide_inj, insulin_pen, hydrochlorothiazide_strip (GEN-D28); dna_helix, primaquine_tabs, dantrolene_vial, succinylcholine_vial, haemolysis_urine (GEN-D29); neonatal_jaundice, paracetamol_strip, chloramphenicol_vial, pyridoxine_tabs (GEN-D30); breathalyser, phenytoin_capsules, nystagmus_eye, gum_hyperplasia (GEN-D31); fdc_cough_syrup, hiv_fdc_tablet, levodopa_carbidopa_tabs, paracetamol_strip (GEN-D32); gtn_bottle, sublingual_tablet, gtn_spray, buprenorphine_sl_tab (GEN-D33); pk_blood_samples, pk_curve_lab, kidney_function_report, urine_sample (GEN-D34); ephedrine_amp, spinal_anaesthesia, nasal_spray, phenylephrine_amp (GEN-D35); gpcr_structure_model, cholera_rice_water, asthma_inhaler_use, peak_flow_meter (GEN-D37). New charts: potency-vs-efficacy, drc-log-vs-linear, drc-uses, acetylator-types, g6pd-drugs, pgx-examples, conjugation-reactions, enterohepatic-cycle, zero-order-drugs, first-vs-zero-compare, alcohol-clearance, rational-fdc-examples, irrational-fdc-signs, fdc-rules-check, sublingual-drugs, sl-dos-donts, gtn-chest-pain-steps, pk-vs-pd, pk-parameters, tachy-examples, tachy-mechanisms, receptor-families, gprotein-types, gpcr-drug-examples. Checked: India banned 328 FDCs Sept 2018 (PIB; Al Jazeera) and 156 FDCs Aug 2024; FDA Table of Pharmacogenetic Associations (2020; FDA, RAPS); FDA approval of oliceridine Aug 2020 (FDA; Healio); GTN 0.5 mg SL, phenytoin, gentamicin and hydrochlorothiazide on NLEM 2022. Fixed wrong related-PYQ links (GEN-A1 is tolerance, GEN-A6 bioavailability, GEN-D18 loading dose). Check page fit after filling photos.
5. **Unit 1 · Short notes · Batch 5 of 5**: Routes; Atropine; Myasthenia gravis; Glaucoma; Asthma drugs; Cough  
   Codes: GEN-D38, ANS-D1 (+D4), ANS-D2, ANS-D3, ANS-D5, RS-D1, RS-D2, RS-D3  
   Status: redone from GEN-D1 to depth, all 8 pass depth_check (22 Dec 2026), not built: 5 pages + night page, 1,039–1,052 words, 122–126 exam-answer words, 6 charts and 8 photo slots each (GEN-D1: 1,077 words, 129 exam-answer words, 6 charts, 6 photos). Photo needed (35): dry_powder_inhaler, child_spacer_mask, inhaler_dose_counter, peak_flow_meter (GEN-D38); glycopyrrolate_amp, dicyclomine_strip, slit_lamp_exam, oxybutynin_strip (ANS-D1); neostigmine_amp, nerve_stimulator, urinary_catheter, cobra_snake, myasthenia_ice_pack (ANS-D2); hyoscine_patch, bradycardia_monitor, parkinson_tremor (ANS-D3); tonometry, iris_darkening, latanoprost_lashes, laser_iridotomy, visual_field_chart (ANS-D5); theophylline_sr, aminophylline_amp, cipro_strip, copd_patient (RS-D1); montelukast_chewable, exercise_asthma, nasal_polyps, allergic_rhinitis, child_asleep_bed (RS-D2); cough_syrup, adhatoda_plant, steam_inhalation, sputum_container, bromhexine_tabs (RS-D3). New charts: mdi-vs-dpi, mdi-mistakes, glycopyrrolate-premed, nmb-reversal-steps, glaucoma-drug-classes, mucolytic-drugs, expectorant-vs-mucolytic, bromhexine-profile, anticholinergic-contra. Checked (earlier batches): FDA montelukast boxed warning 4 Mar 2020, GINA 2019, trospium + xanomeline 2024, Eddleston 2008 atropine doubling; theophylline not on NLEM 2022. ANS-D4 is answered inside ANS-D1. Check page fit after filling photos.

### Pharma Unit 2 (CVS + KID + BLD)

**Long questions** (24 to prepare, 5 batches)
1. **Unit 2 · Long questions · Batch 1 of 5**: Statins; Heart failure; ACE inhibitors, ARBs; Myocardial infarction  
   Codes: CVS-A1, CVS-A2, CVS-A3, CVS-A4, CVS-A5  
   Status: redone to depth, passes depth_check (20 Dec 2026), not built. Build prep done 20 Dec 2026 (Build PDF thread): 3 patient-case charts added (CVS-A1, A2, A3), raas-cascade note fixed, 12 photos filled. Still no free photo found for: statin_strip, lipid_report (CVS-A1); enalapril_strip, telmisartan_strip, urine_dipstick (CVS-A3); oxygen_sitting, arni_pack (CVS-A4); isdn_sl_tablet, gtn_spray_tongue (CVS-A5). Builds clean: 44 pages.
2. **Unit 2 · Long questions · Batch 2 of 5**: Heart failure; Nitrates; Antihypertensives  
   Codes: CVS-A6, CVS-A7 (+A10, A15), CVS-A8, CVS-A9, CVS-A11  
   Status: written 2026-12-19 (night run), not built
3. **Unit 2 · Long questions · Batch 3 of 5**: Heart failure; Myocardial infarction; Iron; Antihypertensives; Furosemide  
   Codes: CVS-A12 (+A13), CVS-A14, CVS-A16, CVS-A17, KID-A1  
   Status: written 2026-12-19 (night run), not built. Photo needed: pallor_conjunctiva (CVS-A16)
4. **Unit 2 · Long questions · Batch 4 of 5**: Spironolactone; ACE inhibitors, ARBs; Furosemide; Iron; Heparin  
   Codes: KID-A2, KID-A3, KID-A4, BLD-A1, BLD-A2  
   Status: written 2026-12-19 (night run), not built. Photo needed: ascites_abdomen (KID-A2), iron_tablets (BLD-A1)
5. **Unit 2 · Long questions · Batch 5 of 5**: Iron; Iron chelation; B12, folate  
   Codes: BLD-A3, BLD-A4, BLD-A5, BLD-A6  
   Status: written 2026-12-19 (night run), not built. Photo needed: thalassaemia_facies (BLD-A4), megaloblastic_smear (BLD-A5)

**Explain why** (24 to prepare, 3 batches)
1. **Unit 2 · Explain why · Batch 1 of 3**: PSVT; ACE inhibitors, ARBs; Statins; Beta blockers; Thiazides; Myocardial infarction  
   Codes: CVS-B1, CVS-B2, CVS-B3, CVS-B4, CVS-B5, CVS-B6, CVS-B7, CVS-B8  
   Status: written 2026-12-19 (night run), not built
2. **Unit 2 · Explain why · Batch 2 of 3**: Myocardial infarction; Nitrates; Beta blockers; Thiazides; Furosemide; Spironolactone; B12, folate  
   Codes: CVS-B9, CVS-B10, CVS-B11, KID-B1, KID-B2 (+B5), KID-B3, KID-B4, BLD-B1 (+B11)  
   Status: written 2026-12-19 (night run), not built
3. **Unit 2 · Explain why · Batch 3 of 3**: Antiplatelets; Iron chelation; Warfarin; Heparin; Iron  
   Codes: BLD-B2, BLD-B3, BLD-B4, BLD-B5 (+B6), BLD-B7 (+B10), BLD-B8, BLD-B9 (+B12), BLD-B13  
   Status: written 2026-12-19 (night run), not built

**Mechanism** (23 to prepare, 3 batches)
1. **Unit 2 · Mechanism · Batch 1 of 3**: Statins; Heart failure; Nitrates; ACE inhibitors, ARBs; Antihypertensives; PSVT; Digoxin  
   Codes: CVS-C1 (+C7), CVS-C2, CVS-C3, CVS-C4 (+C5, C11), CVS-C6, CVS-C8, CVS-C9, CVS-C10  
   Status: written 2026-12-19 (night run), not built
2. **Unit 2 · Mechanism · Batch 2 of 3**: PSVT; Overactive bladder; ACE inhibitors, ARBs; Thiazides; Spironolactone; Antiplatelets; Erythropoietin  
   Codes: CVS-C12, KID-C1 (+C2), KID-C3, KID-C4, KID-C5, KID-C6, BLD-C1, BLD-C2 (+C11)  
   Status: written 2026-12-19 (night run), not built (KID-C6 needs photo ascites_abdomen, same key as KID-A2)
3. **Unit 2 · Mechanism · Batch 3 of 3**: Warfarin; Antiplatelets; Heparin; B12, folate; Thrombolytics  
   Codes: BLD-C3, BLD-C4, BLD-C5, BLD-C6, BLD-C7, BLD-C8 (+C9), BLD-C10  
   Status: written 2026-12-19 (night run), not built

**Short notes** (12 to prepare, 2 batches)
1. **Unit 2 · Short notes · Batch 1 of 2**: Antihypertensives; ACE inhibitors, ARBs; Digoxin; Furosemide; Thrombolytics; Iron  
   Codes: CVS-D1, CVS-D2, CVS-D3, KID-D1, BLD-D1, BLD-D2  
   Status: written 2026-12-19 (night run), not built (BLD-D2 needs photo iron_tablets, same key as BLD-A1)
2. **Unit 2 · Short notes · Batch 2 of 2**: Thrombolytics; Heparin; Erythropoietin; Iron  
   Codes: BLD-D3, BLD-D4, BLD-D5, BLD-D6, BLD-D7, BLD-D8  
   Status: written 2026-12-19 (night run), not built (BLD-D7 needs photo iron_tablets)

### Pharma Unit 3 (CNS + PNS + AUT)

**Long questions** (19 to prepare, 4 batches)
1. **Unit 3 · Long questions · Batch 1 of 4**: Seizure case; Levodopa; Premedication; Morphine; Valproate  
   Codes: CNS-A1, CNS-A2 (+A16), CNS-A3, CNS-A4, CNS-A5  
   Status: written 2026-12-19 (night run), not built
2. **Unit 3 · Long questions · Batch 2 of 4**: Levodopa; Benzodiazepines; Phenytoin, carbamazepine; Valproate; Morphine  
   Codes: CNS-A6 (+A9), CNS-A7, CNS-A8 (+A10, A12), CNS-A11, CNS-A13  
   Status: to write
3. **Unit 3 · Long questions · Batch 3 of 4**: Benzodiazepines; Phenytoin, carbamazepine; Morphine; Antipsychotics  
   Codes: CNS-A14, CNS-A15, CNS-A17, CNS-A18, CNS-A19  
   Status: to write
4. **Unit 3 · Long questions · Batch 4 of 4**: Muscle relaxants; Gout; Rheumatoid arthritis  
   Codes: PNS-A1, AUT-A1, AUT-A2, AUT-A3  
   Status: to write

**Explain why** (27 to prepare, 3 batches)
1. **Unit 3 · Explain why · Batch 1 of 3**: Local anaesthetics; Antidepressants; Morphine; Valproate; Benzodiazepines; Drug-induced  
   Codes: CNS-B1, CNS-B2, CNS-B3, CNS-B4, CNS-B5, CNS-B6, CNS-B7, CNS-B8, CNS-B9  
   Status: to write
2. **Unit 3 · Explain why · Batch 2 of 3**: Naloxone, methadone; Morphine; Levodopa; IV anaesthetics; Phenytoin, carbamazepine; Antipsychotics; Benzodiazepines; Muscle relaxants  
   Codes: CNS-B10, CNS-B11, CNS-B12 (+B13), CNS-B14, CNS-B15, CNS-B16, CNS-B17, CNS-B18, CNS-B19  
   Status: to write
3. **Unit 3 · Explain why · Batch 3 of 3**: IV anaesthetics; Muscle relaxants; Local anaesthetics; Aspirin; Rheumatoid arthritis; Migraine; Paracetamol  
   Codes: CNS-B20, PNS-B1, PNS-B2, PNS-B3, PNS-B4, AUT-B1, AUT-B2 (+B3), AUT-B4, AUT-B5  
   Status: to write

**Mechanism** (22 to prepare, 3 batches)
1. **Unit 3 · Mechanism · Batch 1 of 3**: Lithium; IV anaesthetics; Antidepressants; Benzodiazepines; Premedication; Naloxone, methadone; Local anaesthetics; Morphine  
   Codes: CNS-C1, CNS-C2, CNS-C3, CNS-C4, CNS-C5, CNS-C6, CNS-C7 (+C10), CNS-C8  
   Status: to write
2. **Unit 3 · Mechanism · Batch 2 of 3**: Muscle relaxants; Premedication; Antihistamines; Prostaglandins; Aspirin; Paracetamol; Gout  
   Codes: CNS-C9, CNS-C11, AUT-C1, AUT-C2, AUT-C3, AUT-C4 (+C10), AUT-C5, AUT-C6  
   Status: to write
3. **Unit 3 · Mechanism · Batch 3 of 3**: Migraine; Gout; Rheumatoid arthritis; Aspirin  
   Codes: AUT-C7, AUT-C8, AUT-C9, AUT-C11, AUT-C12, AUT-C13  
   Status: to write

**Short notes** (21 to prepare, 3 batches)
1. **Unit 3 · Short notes · Batch 1 of 3**: Antipsychotics; IV anaesthetics; Prazosin; Premedication; Benzodiazepines; Muscle relaxants; Lithium  
   Codes: CNS-D1, CNS-D2, CNS-D3, CNS-D4, CNS-D5, CNS-D6, CNS-D7 (+D11)  
   Status: to write
2. **Unit 3 · Short notes · Batch 2 of 3**: Levodopa; IV anaesthetics; Phenytoin, carbamazepine; Valproate; Local anaesthetics; Antidepressants  
   Codes: CNS-D8, CNS-D9, CNS-D10, CNS-D12, CNS-D13, CNS-D14, PNS-D1  
   Status: to write
3. **Unit 3 · Short notes · Batch 3 of 3**: Rheumatoid arthritis; Prostaglandins; Gout; Antihistamines; Paracetamol  
   Codes: AUT-D1, AUT-D2, AUT-D3, AUT-D4, AUT-D5, AUT-D6, AUT-D7  
   Status: to write

### Pharma Unit 4 (HOR + GIT + MISC)

**Long questions** (16 to prepare, 4 batches)
1. **Unit 4 · Long questions · Batch 1 of 4**: Oral drugs; Glucocorticoids; Contraceptives; Ketoacidosis  
   Codes: HOR-A1, HOR-A2 (+A10), HOR-A3, HOR-A4  
   Status: to write
2. **Unit 4 · Long questions · Batch 2 of 4**: Hyperthyroidism; Insulin; Contraceptives; Oral drugs  
   Codes: HOR-A5, HOR-A6, HOR-A7, HOR-A8 (+A15)  
   Status: to write
3. **Unit 4 · Long questions · Batch 3 of 4**: Hypothyroidism; Ketoacidosis; Insulin; Glucocorticoids  
   Codes: HOR-A9, HOR-A11 (+A17), HOR-A12, HOR-A13  
   Status: to write
4. **Unit 4 · Long questions · Batch 4 of 4**: Insulin; Hyperthyroidism; Antiemetics; Peptic ulcer  
   Codes: HOR-A14, HOR-A16, GIT-A1, GIT-A2 (+A3, A4)  
   Status: to write

**Explain why** (22 to prepare, 3 batches)
1. **Unit 4 · Explain why · Batch 1 of 3**: SERMs; Oral drugs; Oxytocics; Long-term steroids; Osteoporosis; Hyperthyroidism  
   Codes: HOR-B1, HOR-B2, HOR-B3 (+B5, B9), HOR-B4 (+B18), HOR-B6 (+B14), HOR-B7, HOR-B8 (+B13), HOR-B10  
   Status: to write
2. **Unit 4 · Explain why · Batch 2 of 3**: Glucocorticoids; SERMs; Osteoporosis; Oxytocics; Sildenafil; Ketoacidosis; Contraceptives; Hypothyroidism  
   Codes: HOR-B11, HOR-B12, HOR-B15, HOR-B16, HOR-B17, HOR-B19, HOR-B20, HOR-B21  
   Status: to write
3. **Unit 4 · Explain why · Batch 3 of 3**: Transplant drugs; Glucocorticoids; Osteoporosis; Antiemetics; Prokinetics; Antidotes  
   Codes: HOR-B22, HOR-B23, HOR-B24, GIT-B1, GIT-B2, MISC-B1  
   Status: to write

**Mechanism** (25 to prepare, 3 batches)
1. **Unit 4 · Mechanism · Batch 1 of 3**: Hyperthyroidism; Osteoporosis; Oxytocics; Glucocorticoids; Oral drugs; SERMs; Contraceptives  
   Codes: HOR-C1, HOR-C2, HOR-C3, HOR-C4, HOR-C5, HOR-C6, HOR-C7, HOR-C8, HOR-C9  
   Status: to write
2. **Unit 4 · Mechanism · Batch 2 of 3**: Hyperthyroidism; Oxytocics; Antiemetics; Bowel, ORS; Peptic ulcer; Prokinetics  
   Codes: HOR-C10, HOR-C11, GIT-C1, GIT-C2, GIT-C3, GIT-C4, GIT-C5, GIT-C6, GIT-C7  
   Status: to write
3. **Unit 4 · Mechanism · Batch 3 of 3**: Prokinetics; Bowel, ORS; Peptic ulcer; Antiemetics  
   Codes: GIT-C8, GIT-C9, GIT-C10, GIT-C11, GIT-C12, GIT-C13, GIT-C14  
   Status: to write

**Short notes** (21 to prepare, 3 batches)
1. **Unit 4 · Short notes · Batch 1 of 3**: SERMs; Oral drugs; Ketoacidosis; Osteoporosis; Insulin; Contraceptives  
   Codes: HOR-D1, HOR-D2, HOR-D3, HOR-D4, HOR-D5, HOR-D6, HOR-D7 (+D12, D14)  
   Status: to write
2. **Unit 4 · Short notes · Batch 2 of 3**: Anabolic steroids; Oral drugs; Oxytocics; Hyperthyroidism; Glucocorticoids; Peptic ulcer; Antiemetics  
   Codes: HOR-D8, HOR-D9, HOR-D10, HOR-D11, HOR-D13, GIT-D1, GIT-D2  
   Status: to write
3. **Unit 4 · Short notes · Batch 3 of 3**: Bowel, ORS; Prokinetics; Interferons, toxoid; Antidotes  
   Codes: GIT-D3, GIT-D4, MISC-D1, MISC-D2, MISC-D3, MISC-D4, MISC-D5  
   Status: to write

### Pharma Unit 5 (AMA)

**Long questions** (11 to prepare, 3 batches)
1. **Unit 5 · Long questions · Batch 1 of 3**: Typhoid; Antimalarials; HIV; Prophylaxis  
   Codes: AMA-A1, AMA-A2 (+A6, A10), AMA-A3, AMA-A4  
   Status: to write
2. **Unit 5 · Long questions · Batch 2 of 3**: Antimalarials; HIV; Penicillin; TB drugs  
   Codes: AMA-A5, AMA-A7, AMA-A8, AMA-A9  
   Status: to write
3. **Unit 5 · Long questions · Batch 3 of 3**: Rifampicin; TB drugs; Leprosy  
   Codes: AMA-A11, AMA-A12, AMA-A13  
   Status: to write

**Explain why** (22 to prepare, 3 batches)
1. **Unit 5 · Explain why · Batch 1 of 3**: Antimalarials; Amoebiasis; Other beta-lactams; Cytotoxic drugs; TB drugs; Tetracyclines  
   Codes: AMA-B1 (+B13), AMA-B2, AMA-B3 (+B24), AMA-B4, AMA-B5, AMA-B6, AMA-B7, AMA-B8  
   Status: to write
2. **Unit 5 · Explain why · Batch 2 of 3**: Aminoglycosides; Leprosy; Primaquine; Amoebiasis; Cotrimoxazole; Fluoroquinolones  
   Codes: AMA-B9, AMA-B10, AMA-B11 (+B23), AMA-B12, AMA-B14, AMA-B15, AMA-B16, AMA-B17  
   Status: to write
3. **Unit 5 · Explain why · Batch 3 of 3**: Rifampicin; Tetracyclines; Chloroquine; Penicillin; Macrolides; Amoebiasis  
   Codes: AMA-B18, AMA-B19, AMA-B20, AMA-B21, AMA-B22, AMA-B25  
   Status: to write

**Mechanism** (14 to prepare, 2 batches)
1. **Unit 5 · Mechanism · Batch 1 of 2**: Monoclonal antibodies; Rifampicin; TB drugs; Cytotoxic drugs; Worms; Antifungals; Penicillin  
   Codes: AMA-C1, AMA-C2, AMA-C3, AMA-C4, AMA-C5, AMA-C6, AMA-C7  
   Status: to write
2. **Unit 5 · Mechanism · Batch 2 of 2**: Fluoroquinolones; Aminoglycosides; Antifungals; Herpes, interferon; Cytotoxic drugs  
   Codes: AMA-C8, AMA-C9, AMA-C10, AMA-C11, AMA-C12, AMA-C13, AMA-C14  
   Status: to write

**Short notes** (29 to prepare, 3 batches)
1. **Unit 5 · Short notes · Batch 1 of 3**: Herpes, interferon; Other beta-lactams; Chemoprophylaxis; HIV; Chloroquine; Monoclonal antibodies; Resistance, superinfection; Leprosy; Antifungals  
   Codes: AMA-D1, AMA-D2, AMA-D3, AMA-D4, AMA-D5, AMA-D6, AMA-D7, AMA-D8, AMA-D9, AMA-D10  
   Status: to write
2. **Unit 5 · Short notes · Batch 2 of 3**: Other beta-lactams; Amoebiasis; Rifampicin; HIV; Aminoglycosides; Resistance, superinfection; Antifungals; Macrolides; Worms  
   Codes: AMA-D11, AMA-D12, AMA-D13, AMA-D14, AMA-D15, AMA-D16, AMA-D17, AMA-D18, AMA-D19, AMA-D20  
   Status: to write
3. **Unit 5 · Short notes · Batch 3 of 3**: Fluoroquinolones; Resistance, superinfection; Worms; Other beta-lactams; Herpes, interferon; Tetracyclines; Cytotoxic drugs; Antifungals  
   Codes: AMA-D21, AMA-D22, AMA-D23, AMA-D24, AMA-D25, AMA-D26, AMA-D27, AMA-D28, AMA-D29  
   Status: to write

## Done
Starting fresh (Anmol, 2026-12-19): nothing counts as done yet. Earlier rounds (GEN-B1-B6) were in the old format and will be redone; their files are kept only as format examples in questions/_old-format/.

| Date | Questions | Output | Notes |
|---|---|---|---|
| 2026-12-19 | GEN-A1 | /mnt/project-files/pyq-pharma-unit1/GEN-A1-sample.pdf (8 pages) | Approved by Anmol; also the long-question template (docs/FORMAT.md). |
| 2026-12-20 | GEN-B1, GEN-C1, GEN-D1 (v2) | /mnt/project-files/pyq-pharma-unit1/Samples-ExplainWhy-Mechanism-ShortNote-v2.pdf (18 pages) | Approved by Anmol ("this is the level that I want"); the models for explain why, mechanism and short notes. 5 pages + night page each, 6 charts and 6–9 photos each, a chart on every page. v1 (13 pages, mostly text) was rejected. |
| 2026-12-19 | GEN-A2 | Question file only (questions/pharma/unit1/GEN-A2.html); PDF to be built where Chromium runs | Test question, written in Claude Duet (no Chromium there). 7 pages + night page; layout checked only with WeasyPrint, so build and check it in Chrome before calling it done. Photos from the library only (Wikipedia not reachable there). New charts: clearance-rate-vs-conc, clearance-organs, css-two-clearances; sketches: sketch-clearance-def, sketch-cl-halflife. Waiting for Anmol's OK. |
| 2026-12-19 | GEN-A3 (+A5), GEN-A4 (+A8), GEN-A6, GEN-A7 | Question files only; PDF to be built | Rest of Unit 1 · Long · Batch 1, written in Claude Duet; each 7 pages + night page on the backup printer (WeasyPrint), so check fit in Chrome. Library photos only; PHOTO NEEDED notes: nebuliser (GEN-A3, GEN-A7), spacer_mdi and oral_thrush (GEN-A7). New charts: inhaled-vs-oral-dose, biotransformation-phases, lipid-water-excretion, two-tablets-same-auc, inhalation-deposition; sketches: sketch-routes-tree, sketch-first-pass, sketch-biotrans-phases, sketch-prodrug, sketch-auc-iv-oral, sketch-oral-journey, sketch-airway-particles, sketch-inhaler-ics. Unchecked: GINA 2019 lines (memory), NLEM lines, India bioequivalence rule. |
| 2026-12-19 | ANS-A1 (+A5), ANS-A2 (+A6), ANS-A3, ANS-A4, ANS-A7 | Question files only; PDF to be built | Unit 1 · Long · Batch 2, written in Claude Duet; checked on the backup printer (WeasyPrint) only. ANS-A3 and ANS-A4 have long case titles, so page 1 holds only the key points, photos and cross-link, and the idea moves to page 2 (8 pages + night). PHOTO NEEDED notes: pinpoint_pupils, pesticide_spraying (ANS-A1), adrenaline_autoinjector, urticaria (ANS-A2), ptosis_mg (ANS-A4); ANS-A3 uses library photos glaucoma_disc, eyedrop. New charts: op-ache-ageing, adrenaline-anaphylaxis, aqueous-flow-glaucoma, nmj-myasthenia, mg-treatment-layers, neo-vs-physo, anticholinesterase-classes; sketches: sketch-op-ache, sketch-adrenaline-receptors, sketch-aqueous-flow, sketch-timolol-path, sketch-nmj, sketch-neo-physo, sketch-ache-classes. Unchecked: atropine doubling-dose line, NLEM lines, edrophonium availability and newer MG drugs in India, netarsudil in India. |
| 2026-12-19 | ANS-A8 (+A11, A13), ANS-A9, ANS-A10, ANS-A12, ANS-A14, ANS-A15 | Question files only; PDF to be built | Unit 1 · Long · Batch 3, written in Claude Duet; each 7 pages + night page on the backup printer (WeasyPrint) only. PHOTO NEEDED notes: nicotinic_receptor (ANS-A9), atropine_ampoule (ANS-A10), datura_plant (ANS-A14); others use library photos (glaucoma_disc, eyedrop, belladonna). New charts: pilocarpine-angle, cholinergic-receptors, atropine-titration, anticholinergic-effects, op-vs-datura, beta-blocker-bp; sketches: sketch-pilo-angle, sketch-chol-receptors, sketch-atropinisation, sketch-antichol-signs, sketch-datura-tx, sketch-beta-bp. Unchecked: ANS-A9 selective agonists/antagonists (from the KDT table as remembered), physostigmine dose and tannic-acid lavage in ANS-A14, atropine doubling-dose and infusion line in ANS-A10, NLEM lines, current Indian hypertension guideline on β blockers. |
| 2026-12-19 | RS-A1 (+A3, A7), RS-A2, RS-A4 (+A5, A6), RS-A8 | Question files only; PDF to be built | Unit 1 · Long · Batch 4, written in Claude Duet; each 7 pages + night page on the backup printer (WeasyPrint) only. PHOTO NEEDED notes: spacer_mdi (RS-A1), oral_thrush (RS-A2), nebuliser (RS-A4), same keys as in GEN-A3/A7; library photo inhaler_cipla used with fit="contain". New charts: acute-asthma-steps, bronchodilator-classes, salbutamol-camp, asthma-drug-map, cough-drugs; sketches: sketch-asthma-er, sketch-b2-camp, sketch-bronchodilators, sketch-asthma-map. Unchecked: child doses in RS-A1 (prednisolone 1–2 mg/kg, salbutamol 2.5–5 mg), adult MgSO₄ and hydrocortisone doses in RS-A4, GINA 2019 line (memory), NLEM lines. |
| 2026-12-19 | GEN-B1 to GEN-B7, ANS-B1, ANS-B2 (+B7), ANS-B3 | Question files only; PDF to be built | Unit 1 · Explain why · Batch 1, written in Claude Duet; each 4 pages + night page (idea, why-ladder + biology, facts + patient, pen exam answer with skeleton, sketch, top 3, lock, self-check), checked on the backup printer (WeasyPrint) only. PHOTO NEEDED notes: history_taking (GEN-B1), consent_form (GEN-B3), paediatric_syringe (GEN-B7), adrenaline_autoinjector (ANS-B2); others use library photos. New charts: history-checklist, bioavailability-factors, trial-phases, topical-vs-systemic-steroid, tdm-narrow-window, iv-onset, child-vs-adult, tropicamide-vs-atropine, adr-vs-nor; sketches: sketch-history, sketch-ba-factors, sketch-trial-phases, sketch-topical-steroid, sketch-ther-window, sketch-child-adult, sketch-tropicamide. Unchecked: mydriatic durations (KDT table as remembered), Indian trial rules and registry, NLEM lines. |
| 2026-12-19 | ANS-B4, B5, B6, B8, B9 (+B10), B11, B12, B13, B14, B15 | Question files only; PDF to be built | Unit 1 · Explain why · Batch 2, night run; 4 pages + night page each, backup printer only. PHOTO NEEDED: ventilator_icu (ANS-B4), raynaud_hands (B8), pesticide_spraying (B11), adrenal_ct_pheo (B12), ptosis_mg (B13), glucometer (B14). New charts: mg-crisis-test, hyoscine-motion, atropine-angle-closure, bb-pvd, dopamine-dose, pheo-alpha-block, metoprolol-diabetes; sketches: sketch-crisis-test, sketch-hyoscine, sketch-atropine-angle, sketch-bb-pvd, sketch-dopamine-doses, sketch-pheo, sketch-cardioselective. Unchecked: dopamine dose bands (as usually taught), edrophonium and phenoxybenzamine availability, current guidance on dopamine, β blockers in PVD and doxazosin for phaeochromocytoma, NLEM lines. |
| 2026-12-19 | ANS-B16, ANS-B17, RS-B1 to RS-B8 | Question files only; PDF to be built | Unit 1 · Explain why · Batch 3, night run; 4 pages + night page each, backup printer only. PHOTO NEEDED: adrenal_ct_pheo (ANS-B16), alzheimer_brain (B17), nasal_polyps (RS-B1), nebuliser (RS-B3), montelukast_chewable (RS-B4, B7), mast_cell_histology (RS-B5), cough_syrup (RS-B6), theophylline_sr (RS-B8). New charts: alzheimer-ach, aspirin-lt-shift, leukotriene-pathway, mast-cell-stabiliser, codeine-cough, theophylline-actions; sketches: sketch-alzheimer, sketch-aspirin-asthma, sketch-montelukast, sketch-cromoglycate, sketch-codeine, sketch-theophylline. Unchecked: theophylline range (as usually taught), montelukast boxed-warning year, lecanemab India status, codeine syrup rules in India, NLEM lines. |
| 2026-12-19 | GEN-C1, ANS-C1 (+C5), ANS-C2, ANS-C3, ANS-C4, ANS-C6, ANS-C7, ANS-C8 | Question files only; PDF to be built | Unit 1 · Mechanism · Batch 1, night run; 3 pages + night page each (idea, why-ladder + KDT facts + bedside + India, pen exam answer), backup printer only. PHOTO NEEDED: pesticide_spraying (ANS-C1), ptosis_mg (C3), nasal_pack (C4), bph_diagram (C7). New charts: tdds-layers, acetazolamide-aqueous, adrenaline-epistaxis, tamsulosin-bph, pyridostigmine-mg; sketches: sketch-tdds, sketch-acetazolamide, sketch-epistaxis, sketch-tamsulosin, sketch-atropine-eye, sketch-pyridostigmine. Several older charts had text shortened to fit their boxes. Unchecked: adrenaline strength on nasal packs, oxime outcome trials, renal-dose dopamine evidence (memory), NLEM lines. |
| 2026-12-19 | Unit 1 · Short notes · Batch 1 of 5 written (GEN-D1 to D9: adherence, pharmacovigilance, absorption, antagonism, Vd, therapeutic index, P-drug, tolerance, TDM) · not built |
| 2026-12-19 | GEN-D10 to GEN-D18 | Question files only; PDF to be built | Unit 1 · Short notes · Batch 2, night run; 4 pages each, backup printer only. No new photos needed (uses belladonna, digoxin_tab, nitro_forms). New charts: drug-sources, drug-names, first-pass-path, physio-antag, orphan-drugs, essential-criteria, halflife-steps, loading-dose; sketches: sketch-sources, sketch-names, sketch-physio-antag, sketch-orphan, sketch-essential, sketch-halflife, sketch-loading. Unchecked: trial subject numbers and half-life examples (as usually taught), CDSCO 2019 rules, rare disease policy, NLEM edition, generic-prescribing rules. |
| 2026-12-19 | GEN-D19 to GEN-D27 | Question files only; PDF to be built | Unit 1 · Short notes · Batch 3, night run; 4 pages each, backup printer only. PHOTO NEEDED: barium_meal_xray (GEN-D27). New charts: ppb-binding, agonist-spectrum, synergism-types, enzyme-induction, redistribution, receptor-antagonists, diagnostic-drugs; sketches: sketch-ppb, sketch-agonists, sketch-synergism, sketch-induction, sketch-redistribution, sketch-ess-orphan, sketch-diagnostic. Unchecked: inverse agonist examples and redistribution drug list (as usually taught), edrophonium availability, KDT chapter for diagnostic agents, NLEM edition. |
| 2026-12-19 | GEN-D28 to GEN-D35, GEN-D37 | Question files only; PDF to be built | Unit 1 · Short notes · Batch 4, night run; 4 pages each, backup printer only. No new photos needed (GEN-D33 uses nitro_forms). New charts: graded-drc, pharmacogenetics, phase2-conjugation, kinetics-orders, fdc-pros-cons, sublingual-route, pk-adme, gpcr-pathways; sketches: sketch-graded-drc, sketch-pgx, sketch-phase2, sketch-orders, sketch-fdc, sketch-sublingual, sketch-adme, sketch-gpcr, sketch-tachy. Unchecked: G6PD testing in the malaria programme, irrational-FDC ban details, desensitisation examples (as usually taught). |
| 2026-12-19 | GEN-D38, ANS-D1 (+D4), ANS-D2, ANS-D3, ANS-D5, RS-D1, RS-D2, RS-D3 | Question files only; PDF to be built | Unit 1 · Short notes · Batch 5, night run; 4 pages each, backup printer only. PHOTO NEEDED: theophylline_sr (RS-D1), cough_syrup (RS-D3) (same keys as in Explain why Batch 3). New charts: mdi-steps, atropine-substitutes, neostigmine-uses, antichol-uses, mucolytic-action; sketches: sketch-mdi, sketch-atropine-subs, sketch-neostigmine, sketch-antichol-uses, sketch-glaucoma, sketch-mucolytic. Also: footer lines of 9 older night-run charts shortened (they were cut off at the edges); GEN-D27 cross-subject note now names micro RS-B7, RS-C12 (tuberculin test). Unchecked: theophylline range (two versions given), KDT chapter numbers for inhalers and glaucoma, MDI lung-deposition figure, mydriasis duration of atropine. |
| 2026-12-19 | CVS-A1, CVS-A2, CVS-A3, CVS-A4, CVS-A5 | Question files only; PDF to be built | Unit 2 · Long questions · Batch 1, night run; first Unit 2 files (questions/pharma/unit2/), 7 pages + night page (CVS-A2, A4, A5 are long cases: page 1 keywords, page 2 the idea, so 8 + night page), backup printer only. PHOTO NEEDED: xanthelasma (CVS-A1), angioedema_lips (CVS-A3), pitting_oedema (CVS-A4). New charts: lipid-drug-classes, statin-mechanism, hf-drug-map, digoxin-action, raas-drug-sites, acute-hf-steps, mi-drug-plan; sketches: sketch-lipid-classes, sketch-statin, sketch-hf-pillars, sketch-digoxin, sketch-raas, sketch-acute-hf, sketch-mi-plan. Cross-subject: CVS-A1 ↔ patho CVS-A1 (familial hypercholesterolaemia) and atherosclerosis; CVS-A5 ↔ patho CVS-A2 (MI). Unchecked: KDT chapter numbers, statin LDL % fall, SL GTN/ISDN and aspirin doses, IV furosemide dose, PARADIGM-HF and 36-hour gap, NLEM lines. |
| 2026-12-19 | CVS-A6, CVS-A7 (+A10, A15), CVS-A8, CVS-A9, CVS-A11 | Question files only; PDF to be built | Unit 2 · Long questions · Batch 2, night run; 7 pages + night page each, backup printer only. No new photos needed (CVS-A7 uses nitro_forms). New charts: angina-drug-classes, nitrate-mechanism, antihtn-classes, htn-diabetes, htn-emergency, diuretics-hf; sketches: sketch-nitrate, sketch-antihtn, sketch-htn-dm, sketch-htn-emerg, sketch-diuretic-hf. Unchecked: KDT chapter numbers, nitrate-free interval hours, emergency BP-lowering targets and dissection target, IV furosemide dose, BP target in diabetes, captopril-specific ADRs, NLEM lines. |
| 2026-12-19 | CVS-A12 (+A13), CVS-A14, CVS-A16, CVS-A17, KID-A1 | Question files only; PDF to be built | Unit 2 · Long questions · Batch 3, second night run; 7 pages + night page each, backup printer only. PHOTO NEEDED: pallor_conjunctiva (CVS-A16). New charts: digoxin-toxicity, mi-drug-moa, anaemia-pregnancy, ccb-types, diuretic-classes, furosemide-hf; sketches: sketch-dig-toxicity, sketch-mi-moa, sketch-anaemia-preg, sketch-ccb, sketch-diuretic-sites, sketch-furosemide. Cross-subject: CVS-A14 ↔ patho CVS-A2 (MI); CVS-A16 ↔ patho HAEM-A5, HAEM-C17 (iron deficiency), HAEM-A3, HAEM-B2 (megaloblastic). Unchecked: KDT chapters, digoxin half-life, DIG trial, necrosis timing, DAPT duration, pregnancy iron need and Hb rise, Anaemia Mukt Bharat doses, nephron Na⁺ percentages, thiazide dose, nifedipine in pregnancy. |
| 2026-12-19 | KID-A2, KID-A3, KID-A4, BLD-A1, BLD-A2 | Question files only; PDF to be built | Unit 2 · Long questions · Batch 4, second night run; 7 pages + night page each (KID-A2 is a long case: 8 + night page), backup printer only. PHOTO NEEDED: ascites_abdomen (KID-A2), iron_tablets (BLD-A1). New charts: cirrhosis-oedema, diuretic-uses, iron-preparations, heparin-mechanism, lmwh-vs-ufh; sketches: sketch-cirrhosis-oedema, sketch-ras-three, sketch-diuretic-uses, sketch-iron-forms, sketch-heparin. Cross-subject: KID-A2 ↔ patho GP-A1 and oedema; BLD-A1 ↔ HAEM-A5, HAEM-C17; BLD-A2 ↔ GP-A2 thrombosis, HAEM-C2, C24 (DIC). Unchecked: KDT chapters, spironolactone:furosemide ratio, ascites weight-loss target, elemental iron %, desferrioxamine rate, iron poisoning stages, protamine dose, aPTT target, NLEM lines (KID-A3 asks for an opinion on NLEM). |
| 2026-12-19 | BLD-A3, BLD-A4, BLD-A5, BLD-A6 | Question files only; PDF to be built | Unit 2 · Long questions · Batch 5, second night run; 7 pages + night page each (BLD-A4 is a long case: 8 + night page), backup printer only. PHOTO NEEDED: thalassaemia_facies (BLD-A4), megaloblastic_smear (BLD-A5). New charts: parenteral-iron, iron-chelators, b12-folate-trap, pernicious-regimen, iron-adrs; sketches: sketch-parenteral-iron, sketch-chelators, sketch-b12-folate, sketch-pernicious, sketch-iron-adrs. Cross-subject: BLD-A3, A6 ↔ HAEM-A5, C17; BLD-A4 ↔ HAEM-A4 (thalassaemia); BLD-A5 ↔ HAEM-A3 (B12 case). Unchecked: Ganzoni formula, iron per blood unit, chelation start thresholds and regimens, deferiprone count frequency, folic acid dose, B12 loading/maintenance schedule, response timings, alternate-day iron, NLEM lines. |
| 2026-12-19 | CVS-B1 to CVS-B8 | Question files only; PDF to be built | Unit 2 · Explain why · Batch 1, second night run; 4 pages + night page each, backup printer only. No new photos needed. New charts: adenosine-psvt, ras-stenosis, ezetimibe-statin, bb-cv-uses, variant-angina-bb, telmisartan, thiazide-di, alteplase-vs-sk; sketches: sketch-adenosine, sketch-ras-stenosis, sketch-ezetimibe, sketch-bb-uses, sketch-variant-bb, sketch-telmisartan, sketch-thiazide-di, sketch-alteplase. Cross-subject: CVS-B3 ↔ patho CVS-A1 and atherosclerosis; CVS-B8 ↔ patho CVS-A2 (MI). Unchecked: KDT chapters, adenosine dose and success rate, creatinine-rise cut-off, ezetimibe LDL % and IMPROVE-IT, telmisartan t½ and PPAR-γ, thiazide urine reduction, NLEM lines. |
| 2026-12-19 | CVS-B9, CVS-B10, CVS-B11, KID-B1, KID-B2 (+B5), KID-B3, KID-B4, BLD-B1 (+B11) | Question files only; PDF to be built | Unit 2 · Explain why · Batch 2, second night run; 4 pages + night page each, backup printer only. No new photo keys (KID-B3 reuses ascites_abdomen). New charts: aspirin-low-dose, verapamil-atenolol, thiazide-complications, furo-spiro; sketches: sketch-low-aspirin, sketch-verapamil-bb, sketch-thiazide-adrs, sketch-furo-spiro. Also fixed GEN-D23: removed levodopa as a reduction example (same error the build caught in GEN-A4). Unchecked: aspirin doses, ISDN dose and onset, furosemide IV dose and venodilation timing, spironolactone dose, 100:40 ratio, NLEM lines. |
| 2026-12-19 | BLD-B2, BLD-B3, BLD-B4, BLD-B5 (+B6), BLD-B7 (+B10), BLD-B8, BLD-B9 (+B12), BLD-B13 | Question files only; PDF to be built | Unit 2 · Explain why · Batch 3, second night run; 4 pages + night page each, backup printer only. No new photos needed. New charts: clopi-omeprazole, ticagrelor-clopi, dfo-thalassaemia, vitk-warfarin, iron-thalassaemia, pregnancy-iron-folate, dapt-acs; sketches: sketch-clopi-ppi, sketch-ticagrelor, sketch-dfo, sketch-vitk, sketch-iron-thal, sketch-preg-supp, sketch-dapt. Cross-subject: thalassaemia ↔ HAEM-A4; iron ↔ HAEM-A5; LMWH ↔ GP-A2; DAPT ↔ patho CVS-A2. Unchecked: pantoprazole advice, PLATO and CURE trials, ticagrelor dyspnoea mechanism, DFO regimen, iron per unit, vitamin K timing and dose steps, LMWH kDa and ratios, pregnancy iron need and folate doses, DAPT doses and duration, NLEM lines. |
| 2026-12-19 | Unit 2 Mechanism B1 written (Claude Duet): CVS-C1 (+C7) atorvastatin, C2 ramipril in CCF, C3 frusemide in LVF, C4 (+C5, C11) nitrates in angina, C6 olmesartan, C8 nifedipine in hypertension, C9 verapamil in arrhythmia, C10 digoxin in CCF. 8 files, 3 pages + night page each. Photos from library: nitro_forms, digoxin_tab. Not checked: KDT chapter numbers, doses and levels 'as usually taught', NLEM lines |
| 2026-12-19 | Unit 2 Mechanism B2 written (Claude Duet): CVS-C12 adenosine in PSVT, KID-C1 (+C2) solifenacin in overactive bladder, KID-C3 ACEi cough, KID-C4 thiazides in hypertension, KID-C5 ACEi in hypertension, KID-C6 K⁺-sparing diuretics in hepatic oedema, BLD-C1 ticagrelor, BLD-C2 (+C11) erythropoietin. 8 files, 3 pages + night page each. PHOTO NEEDED: ascites_abdomen (KID-C6). Not checked: KDT chapter numbers, doses and percentages 'as usually taught' (ACEi cough rate, solifenacin half-life, spironolactone:furosemide ratio, ticagrelor dyspnoea cause), NLEM lines |
| 2026-12-19 | Unit 2 Mechanism B3 written (Claude Duet): BLD-C3 warfarin, C4 clopidogrel, C5 heparin, C6 cyanocobalamin, C7 vitamin K, C8 (+C9) LMWH in DVT, C10 streptokinase in AMI. 7 files, 3 pages + night page each. No photos needed. Cross-links to patho thrombosis (GP-B20, C22, C30, D8), megaloblastic (HAEM-A3, B2), MI (CVS-A2, C1). Not checked: KDT chapter numbers, doses and INR/aPTT ranges 'as usually taught', India lines |
| 2026-12-19 | Unit 2 Short notes B1 written (Claude Duet): CVS-D1 amlodipine, CVS-D2 losartan, CVS-D3 cardiac glycosides, KID-D1 furosemide, BLD-D1 alteplase, BLD-D2 parenteral iron therapy. 6 files, 3 pages + night page each. Photos from library: dig_ecg (CVS-D3). PHOTO NEEDED: iron_tablets (BLD-D2). Not checked: KDT chapter numbers, half-lives and doses 'as usually taught' (amlodipine t½, digoxin kinetics, alteplase stroke window and fibrin selectivity figure, FCM dose), NLEM and India lines (Anaemia Mukt Bharat) |
| 2026-12-19 | Unit 2 Short notes B2 written (Claude Duet): BLD-D3 thrombolytic drugs, D4 LMWH, D5 erythropoietin, D6 streptokinase, D7 oral iron preparation, D8 whole human blood. 6 files, 3 pages + night page each. PHOTO NEEDED: iron_tablets (BLD-D7). Unit 2 now fully written. Not checked: KDT chapter numbers, doses, storage time, elemental-iron percentages and response times 'as usually taught', India lines |
| 2026-12-19 | Unit 3 Long B1 written (Claude Duet): CNS-A1 seizure case (status epilepticus, antiepileptics, newer drugs), CNS-A2 (+A16) antiparkinsonian drugs, levodopa + carbidopa, CNS-A3 preanaesthetic medication (case), CNS-A4 morphine in cancer pain, head injury, naloxone (case), CNS-A5 absence seizures: valproate, fosphenytoin, febrile convulsion (case). 5 files in questions/pharma/unit3/, 8 pages + night page each. Photo from library: morphine_vial. Not checked: KDT chapter numbers, doses and figures 'as usually taught' (lorazepam/fosphenytoin doses, levodopa fraction reaching brain and dose cut, aspiration pH/volume, naloxone dose, clobazam prophylaxis), India lines |

## Next
See **Now** at the top.
