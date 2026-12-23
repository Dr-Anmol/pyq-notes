# Writing micro with Gemini (Anmol, 23 Dec 2026)

Claude's safety check stopped the typhoid, TB, leprosy, diarrhoea/cholera and urinary infection sets, so Anmol writes the remaining micro sets with the Gemini app and brings the text here. Gemini has no access to this repo.

1. **Make the files:** `python3 tools/gemini_kit.py all -o DIR` (or `M2 M8 …`). One text file per PDF: brief, micro rules, tags, approved sample, exact questions, steps. A set that is already in questions/micro/ is left out.
2. **Anmol, on the iPad:** uploads `Gemini-M<n>.txt` to a new chat in the Gemini app (model Neon; his Jio plan doesn't give Neon in Antigravity), types "Write step 1", copies the code block, then "Write step 2" and so on. He compares the facts with his textbook and brings the replies back as text or a file.
3. **Bring it in:** `python3 tools/gemini_import.py M<n> REPLY.txt …` writes the set files and drawings and lists what is missing, not allowed, or marked [CHECK]. Fix or ask Gemini again until it is clean.
4. **Then the usual way:** `build.py … --placeholders` for the fit, photos, build, look at every page, progress line.

The importer checks the format only. Medical facts (treatment, doses, vaccines, cut-off values, test timing) must be checked by a person or by search before the PDF goes out. If a safety check stops the chat at any step, say so in the progress line and tell Anmol; don't try again in another chat.
