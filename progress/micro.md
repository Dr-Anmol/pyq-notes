# Microbiology progress

IDs are from banks/text/microbiology_pyq.md. Rules, sizes and answer style: subjects/micro/PROFILE.md (decided with Anmol, 23 Dec 2026).

## Now (23 Dec 2026)
353 to prepare; 20 done in the sample. They are grouped by disease into 23 PDFs, about 420 pages in all (an estimate: about 160 of explanation, 240 of exam answers, 23 last-look pages).

- **M1 (malaria + culture media) is APPROVED by Anmol, 23 Dec 2026 ("this is good work, approved"), and is the official sample for every micro PDF.** 19 pages, files in questions/micro/M1/. Copy its structure, page plan, length and level.
- **M2 is off hold: micro was asked for on 23 Dec 2026 ("micro write").** M3 to M23 stay on hold until he asks for micro again; then the next one in the table comes first and the usual split applies (START.md, "How the work is split").
- Order: must-know diseases first, exam-only topics last. If Anmol names a disease, that comes first.
- The builder makes disease sets (added with M1): docs/FORMAT.md, "Disease sets (microbiology)". Copy the structure of questions/micro/M1/. Build: `python3 build.py questions/micro/M<n>/*.html -o out/Micro-M<n>.pdf --preview`.

## PDF plan
🔴 must-know · 🟡 less common · ⚪ exam-only. Codes are lead questions; rewordings in brackets are answered with the lead. Every one of the 353 lead questions is here exactly once. Status: WAIT · to write · READY TO BUILD · IN PROGRESS (write or build, date) · BUILT (date, PDF, pages).

| PDF | Diseases and questions | Questions | Pages (about) | Status |
|---|---|---|---|---|
| M1 | 🔴 **Malaria**: BSI-A1 (+A8, A19, A20, A21, A22, A30), BSI-A7, BSI-A23, BSI-C4, BSI-C5, BSI-C10, BSI-C18, BSI-C19 (+C20, C21), BSI-C22, BSI-D2 (+D4), BSI-D3<br>⚪ **Culture media**: GM-B6, GM-B7, GM-B8, GM-B14, GM-C3, GM-C8, GM-C25, GM-D12, IMM-C22 | 20 | 19 | BUILT (23 Dec 2026, Micro-M1.pdf, 19 pages): **APPROVED SAMPLE** |
| M2 | 🔴 **Dengue, arboviruses, Zika**: BSI-A16 (+A17, A18), BSI-B4, BSI-C9, BSI-C16, BSI-C17 (+C31), MISC-B3<br>🔴 **Enteric fever (typhoid)**: BSI-A5 (+A11, A12, A13, A27, A28, A29), BSI-C8 (+C14, C15), BSI-C11, BSI-D1, BSI-D9<br>🟡 **Scrub typhus**: BSI-B3 | 12 | 19 | IN PROGRESS (write, 23 Dec 2026): dengue set written (M2/1-dengue.html, 9 pages, 6 photos to find); **enteric fever and scrub typhus still to write**. Don't build yet |
| M3 | 🔴 **HIV/AIDS, opportunistic infections**: BSI-A9 (+A14, A15, A31), BSI-B2, BSI-B5, BSI-C1, BSI-C3, BSI-C30, HEP-A2, ANX-C3<br>🟡 **TORCH, toxoplasmosis**: MISC-B1, MISC-C1 | 10 | 14 | WAIT: on hold until Anmol asks |
| M4 | 🔴 **Tuberculosis**: RS-A4, RS-A6 (+A7, A8, A11, A12, A15), RS-B7, RS-C8, RS-C12<br>🟡 **Atypical mycobacteria**: RS-B1 (+B2), RS-C4, RS-D2<br>🟡 **Leprosy**: SST-A2, SST-A5 (+A6) | 10 | 18 | WAIT: on hold until Anmol asks |
| M5 | 🔴 **Viral hepatitis, blood safety**: HEP-A3 (+A4, A5, A7), HEP-A6, HEP-B1, HEP-B5, HEP-C1, HEP-C3, BSI-A10, ANX-C5<br>🟡 **Hydatid cyst**: HEP-A1 (+A8), HEP-B2, HEP-C2 | 11 | 16 | WAIT: on hold until Anmol asks |
| M6 | 🔴 **Syphilis, yaws**: UGT-A1 (+A7, A8, A9, A11), UGT-A12, UGT-B2, UGT-C6, UGT-C7 (+C8, C11), UGT-C14, UGT-D1, UGT-D2, GM-C4, SST-B4<br>🔴 **Gonorrhoea, NGU, other STIs**: UGT-A2, UGT-A3, UGT-A10, UGT-B1, UGT-B3, UGT-B5, UGT-C9 | 17 | 22 | WAIT: on hold until Anmol asks |
| M7 | 🔴 **Watery diarrhoea, cholera, food poisoning**: GIT-A3, GIT-A4 (+A5, A8, A9), GIT-A12, GIT-B1, GIT-B2, GIT-B3, GIT-C2 (+C7), GIT-C6, GIT-C8, GIT-C13, GIT-D1, GIT-D2<br>🔴 **Urinary tract infection**: UGT-A4, UGT-A5 (+A6), UGT-B4, UGT-C1 (+C4, C13), UGT-C2 (+C5), UGT-C10 (+C12) | 18 | 23 | WAIT: on hold until Anmol asks |
| M8 | 🔴 **Dysentery: bacillary and amoebic**: GIT-A1, GIT-A2, GIT-A6, GIT-C1, GIT-C4, GIT-C9 (+C15), GIT-D3 (+D4), HEP-C4<br>🟡 **Amoebic meningoencephalitis**: CNS-A5, CNS-B9, CNS-C11 | 11 | 16 | WAIT: on hold until Anmol asks |
| M9 | 🔴 **Rabies**: CNS-A4 (+A12), CNS-B4, CNS-B5, CNS-C6, CNS-C7, CNS-C8, CNS-D3, CNS-D4<br>🔴 **Polio**: CNS-A11 (+A20), CNS-D1 (+D2)<br>🔴 **Vaccines and immunisation**: IMM-C14, IMM-C15, IMM-D1, IMM-D8, CNS-C1 | 15 | 22 | WAIT: on hold until Anmol asks |
| M10 | 🔴 **Bacterial meningitis, H. influenzae**: CNS-A1 (+A9, A16, A17), CNS-A2, CNS-A7, CNS-A8 (+A10), RS-B5, RS-C7<br>🟡 **Japanese encephalitis**: CNS-A18 (+A21, A22, A23), CNS-B2 (+B3)<br>🔴 **Tetanus**: CNS-A3 (+A6, A15), CNS-B1, CNS-C2, CNS-C5 | 12 | 23 | WAIT: on hold until Anmol asks |
| M11 | 🔴 **Influenza**: RS-A1, RS-A5, RS-C9, RS-C10, RS-C11, RS-D3, RS-D4<br>🟡 **Diphtheria**: RS-A10 (+A13, A14), RS-C2 (+C6), RS-C5<br>🟡 **Pneumococcal pneumonia**: RS-A2, RS-D1 | 12 | 19 | WAIT: on hold until Anmol asks |
| M12 | 🔴 **Streptococcal sore throat, rheumatic fever**: BSI-A4, BSI-C6, BSI-C7, BSI-C13, RS-A9, RS-C1, RS-C3 (+C15), RS-C13<br>🟡 **Staphylococci, toxic shock, endocarditis**: SST-B2, SST-C6, RS-B6, BSI-C2, BSI-C12, GM-D7<br>🟡 **Gas gangrene**: SST-A3 (+A4, A7), SST-B3, SST-C2, SST-C5 (+C7) | 18 | 21 | WAIT: on hold until Anmol asks |
| M13 | 🔴 **Hypersensitivity, anaphylaxis**: IMM-A4, IMM-A5, IMM-B1 (+B14), IMM-B11, IMM-B12, IMM-C2, IMM-C8 (+C17), IMM-C12, IMM-C16, IMM-C20, IMM-D7, IMM-D10<br>🔴 **Drug resistance, stewardship**: GM-C6, GM-C18, IMM-C19 | 15 | 18 | WAIT: on hold until Anmol asks |
| M14 | 🔴 **Hospital infections, needle-stick injury**: HIC-A1, HIC-A3, HIC-A5, HIC-C2, HIC-C3, HIC-C4, HIC-C8, RS-A3<br>⚪ **Biomedical waste**: HIC-A2, HIC-C7<br>⚪ **Disinfectants**: HIC-A4, HIC-B2, HIC-B3 (+B4), HIC-B5, HIC-C1, HIC-D2 | 16 | 20 | WAIT: on hold until Anmol asks |
| M15 | 🟡 **Kala-azar, PKDL, sand fly**: BSI-A2, BSI-A6 (+A24, A25), BSI-B6, BSI-C23, BSI-C24, BSI-D5, BSI-D11, ANX-C4<br>🟡 **Filariasis**: BSI-A3 (+A26), BSI-C25, BSI-C26, BSI-C27, BSI-D6, RS-B3<br>🟡 **Larva migrans, NIH swab**: HEP-B3, GIT-B4 | 16 | 18 | WAIT: on hold until Anmol asks |
| M16 | 🟡 **Ascaris**: GIT-C3, GIT-C5 (+C11), GIT-D7<br>🟡 **Hookworm**: GIT-A7 (+A11), GIT-B5, GIT-C12, GIT-C14<br>🟡 **Taenia, cysticercosis**: GIT-A10, GIT-C10, GIT-D5, GIT-D6, BSI-C28, CNS-B7, CNS-C12<br>⚪ **Parasite basics**: GM-C24, GM-D9, GM-D10, GM-D11 | 18 | 19 | WAIT: on hold until Anmol asks |
| M17 | 🟡 **Candida, Cryptococcus, fungal meningitis**: BSI-B1 (+B7), BSI-D7, BSI-D8, CNS-A13 (+A14, A19), CNS-B8, CNS-C4, CNS-D5, UGT-C3, GM-B19, GM-C11<br>🟡 **Dimorphic fungi, histoplasmosis**: BSI-B8, BSI-C29, BSI-D10<br>🟡 **Aspergillus, Mucor, opportunistic mycoses**: RS-B4, RS-C14, GM-B13 | 16 | 16 | WAIT: on hold until Anmol asks |
| M18 | 🟡 **Dermatophytes**: SST-B6 (+B7), SST-C3, SST-C4 (+C11), SST-C14, SST-D2, SST-D3, SST-D4<br>🟡 **Mycetoma, Nocardia**: SST-A1 (+A8), SST-B1 (+B8), SST-C9, SST-C12, SST-C13, SST-D5<br>🟡 **Anthrax, bioterrorism, zoonoses**: SST-C1, SST-C8, SST-D1, ANX-C1, ANX-C2, CNS-C3 | 19 | 18 | WAIT: on hold until Anmol asks |
| M19 | 🟡 **Herpesviruses, zoster, oncogenic viruses**: MISC-B2, MISC-C2 (+C3), MISC-C4, MISC-C5, MISC-C6, SST-C10<br>🟡 **Measles, rubella**: SST-B5, CNS-C10<br>🟡 **Prions**: CNS-B6, CNS-C9, CNS-D6<br>⚪ **Growing viruses, cytopathic effect**: GM-B12, GM-C20 (+C21), GM-C22<br>⚪ **Inclusion bodies**: GM-B11<br>⚪ **Interferons**: GM-C23, IMM-C23, HEP-B4 | 18 | 18 | WAIT: on hold until Anmol asks |
| M20 | ⚪ **Prokaryote, eukaryote, virus**: GM-D1, GM-D8<br>⚪ **Cell wall**: GM-B2, GM-C1, GM-C7 (+C10), GM-D2<br>⚪ **Capsule**: GM-B3, GM-C2<br>⚪ **Flagella, fimbriae, motility**: GM-A1 (+A3), GM-B4, GM-B15, GM-C26, GM-D3<br>⚪ **Spore**: GM-B5<br>⚪ **Growth curve**: GM-B16, GM-D4<br>⚪ **Exotoxin, endotoxin**: GM-D6<br>⚪ **Koch's postulates**: GM-B1, GM-C9 | 19 | 18 | WAIT: on hold until Anmol asks |
| M21 | ⚪ **Gene transfer, conjugation**: GM-A2, GM-B18, GM-C14<br>⚪ **Bacteriophage**: GM-C15, GM-C16 (+C17)<br>⚪ **Plasmid**: GM-B10, GM-C19<br>⚪ **Mutation, transcription**: GM-B9, GM-C5, GM-D5<br>⚪ **Anaerobic culture, rapid methods**: GM-C12 (+C13), GM-C27<br>⚪ **Sterilisation**: GM-B17, HIC-B1, HIC-C5, HIC-C6, HIC-C9, HIC-D1, HIC-D3, HIC-D4 | 20 | 16 | WAIT: on hold until Anmol asks |
| M22 | ⚪ **Innate and adaptive immunity**: IMM-A2, IMM-A3, IMM-B13<br>⚪ **Antigens**: IMM-B3, IMM-C1, IMM-C6 (+C7), IMM-C13, IMM-D9<br>⚪ **T cells, B cells, cytokines**: IMM-B10, IMM-C10, IMM-C11, IMM-D5, IMM-D6<br>⚪ **Primary and secondary response**: IMM-B2, IMM-C4, IMM-C5, IMM-D2 | 17 | 14 | WAIT: on hold until Anmol asks |
| M23 | ⚪ **Immunoglobulins**: IMM-B4, IMM-B5, IMM-B6<br>⚪ **Monoclonal antibody**: IMM-B7<br>⚪ **Complement**: IMM-A1, IMM-C3, IMM-C9, IMM-C21<br>⚪ **Antigen-antibody tests**: IMM-B8, IMM-B9, IMM-C18, IMM-D3, IMM-D4 | 13 | 12 | WAIT: on hold until Anmol asks |

## Done
| Date | PDF | Pages | Notes |
|---|---|---|---|
| 23 Dec 2026 | Micro-M1.pdf: malaria (11) + culture media (9) | 19 | Approved by Anmol as the sample, 23 Dec 2026. BSI-A20 is filed under malaria but fits kala-azar as well (flagged on page 9; teach it again in M15). GM-C3: the exact method the examiner wanted for MacConkey medium is uncertain (flagged on page 17). |
