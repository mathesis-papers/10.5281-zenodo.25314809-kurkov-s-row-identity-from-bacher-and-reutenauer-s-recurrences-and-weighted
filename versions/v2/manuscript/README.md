# Kurkov's row identity from Bacher and Reutenauer's recurrences and weighted Dyck paths

Build with `tectonic note.tex` using Tectonic 0.17.0, or run `pdflatex note.tex` twice. The bibliography is included in the TeX source.

Run `python3 verify.py` with Python 3.10 or later. The checker constructs the matrix and polynomial rows independently. It compares both recurrences, the signed Bacher–Reutenauer evaluations, the companion triangle, the column generating functions and the in-place algorithm through row 30. It enumerates weighted Dyck paths through row 8 for three integer weight lists, including negative and zero weights.

The pinned Lean declaration `result` proves existence and the integer row identity with weights \(w_i=i+1\). The same file contains `polynomial_unique`, `triangle_unique` and `shift_table` for the integer tables. Squee451's `OMA.solution` proves the row identity for the concrete integer tables. The Lean sources are linked in the note. The weighted path identities, corollaries and the Bacher–Reutenauer specialization have written proofs.

The note and source are licensed under CC BY 4.0.
