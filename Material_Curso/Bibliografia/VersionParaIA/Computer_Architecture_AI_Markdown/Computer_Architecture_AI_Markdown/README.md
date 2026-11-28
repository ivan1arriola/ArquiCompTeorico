# Computer Architecture: A Quantitative Approach — AI-ready edition

## Source

**Computer Architecture: A Quantitative Approach**, Sixth Edition.
John L. Hennessy and David A. Patterson. Morgan Kaufmann / Elsevier, 2019.
ISBN: 978-0-12-811905-1.

## Purpose

This package converts the uploaded PDF into searchable, chapter-sized Markdown files.
It is intended to make retrieval and context selection easier for AI systems.

## How to use

- Start with `00_front_matter.md` for the original formula sheet, contents, and preface.
- Attach only the relevant chapter or appendix when asking focused questions.
- Use `<!-- PDF page N -->` markers to locate content in the original PDF.
- The printed page numbering in the book differs from physical PDF page numbering.

## File map

| File | Content | Physical PDF pages |
|---|---|---:|
| `00_front_matter.md` | Cover, formula sheet, publication details, foreword, contents, preface, acknowledgments | 1–32 |
| `appendix_L_online_note.md` | Appendix L title and publisher's online-availability notice; full appendix is not in this PDF | 1346 |
| `chapter_01.md` | Chapter 1 — Fundamentals of Quantitative Design and Analysis | 33–108 |
| `chapter_02.md` | Chapter 2 — Memory Hierarchy Design | 109–198 |
| `chapter_03.md` | Chapter 3 — Instruction-Level Parallelism and Its Exploitation | 199–312 |
| `chapter_04.md` | Chapter 4 — Data-Level Parallelism in Vector, SIMD, and GPU Architectures | 313–398 |
| `chapter_05.md` | Chapter 5 — Thread-Level Parallelism | 399–496 |
| `chapter_06.md` | Chapter 6 — Warehouse-Scale Computers to Exploit Request-Level and Data-Level Parallelism | 497–570 |
| `chapter_07.md` | Chapter 7 — Domain-Specific Architectures | 571–650 |
| `appendix_A.md` | Appendix A — Instruction Set Principles | 651–706 |
| `appendix_B.md` | Appendix B — Review of Memory Hierarchy | 707–774 |
| `appendix_C.md` | Appendix C — Pipelining: Basic and Intermediate Concepts | 775–853 |
| `appendix_D.md` | Appendix D — Storage Systems | 854–921 |
| `appendix_E.md` | Appendix E — Embedded Systems | 922–948 |
| `appendix_F.md` | Appendix F — Interconnection Networks | 949–1067 |
| `appendix_G.md` | Appendix G — Vector Processors in More Depth | 1068–1102 |
| `appendix_H.md` | Appendix H — Hardware and Software for VLIW and EPIC | 1103–1147 |
| `appendix_I.md` | Appendix I — Large-Scale Multiprocessors and Scientific Applications | 1148–1195 |
| `appendix_J.md` | Appendix J — Computer Arithmetic | 1196–1269 |
| `appendix_K.md` | Appendix K — Survey of Instruction Set Architectures | 1270–1345 |
| `appendix_M.md` | Appendix M — Historical Perspectives and References | 1347–1440 |
| `references.md` | References | 1441–1476 |
| `index.md` | Index | 1477–1524 |
| `reference_tables.md` | Reference tables at the end of the PDF | 1525–1527 |

## Important limitations

- The source PDF contains 1,527 physical pages. All pages are represented by page markers in this package.
- Text was extracted in reading order with `pdftotext -raw`; recognizable line-wrap hyphenation was normalized.
- Figures, photographs, diagrams, and complex visual layouts are not reconstructed as semantic diagrams. Their extractable captions and labels remain where available.
- Mathematical notation, tables, and some special characters may be imperfect because of the PDF's text encoding. Verify complex formulas and figures against the original PDF.
- Appendix L is not included in full; the PDF contains only its title and a notice that it is available online.
- The PDF includes appendices A–K and M, plus end reference tables.
- This is a text extraction, not a translation, summary, or technical update.

## Suggested AI workflow

For a focused question, provide this README plus the relevant chapter or appendix. For cross-chapter questions, provide only the smallest relevant set of files.
