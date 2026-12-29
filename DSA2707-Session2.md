# DSA2707 – Information Security and Privacy (Slot D)
## Session 2 – Assignment 1 Discussion: How to Prepare Assignments

**Name:** A M RAKESH | **Register Number:** 192424393 | **Programme:** B.Tech AIDS (3rd Year), SIMATS | **Date:** 29-12-2026

**Session:** Session 2 – How to Prepare Assignments


## 1. Purpose of This Session

Session 2 discussed how to prepare assignments for DSA2707 so that the work earns marks for analysis and justification, not only for correct definitions. This note records the method I will use for Assignment 1 and future assignments: read the brief and rubric first, plan the structure, build evidence and calculations, write in a clear academic style, and submit professionally with a PDF and a GitHub link. A well-prepared assignment is reproducible — another student or the evaluator can follow every number back to its assumption and every recommendation back to its risk.


## 2. Step 1 – Read the Brief and Rubric Before Writing

The first step is to open the assignment brief and the rubric on the right side of the portal item before writing anything. The rubric tells us exactly where marks live: for example, completeness of the asset inventory, correctness of attack classification, quality of justification, and presentation. I list each rubric line as a checklist item and make sure every line has a visible section, table or calculation in my PDF. Most lost marks in student assignments are not from wrong knowledge but from missing a rubric item entirely — for instance, describing controls but never stating acceptance criteria.

- Note the task number, marks, scenario name and any required format (PDF, GitHub link, page expectation).
- Underline command words: compare needs similarities and differences; justify needs reasons; quantify needs numbers with formulae.
- Check whether values are given in the brief or must be assumed — assumed values must be labelled illustrative.

## 3. Step 2 – Plan the Structure

Before writing, I prepare a one-page outline: introduction and scenario, method or assumptions, main analysis with tables, calculations, limitations, conclusion and references. For a multi-task assignment like the NexaPay framework, I also fix shared facts once — asset names, user counts, transaction volumes — and reuse them in every task so the submission does not contradict itself. A consistent scenario is a quiet signal of quality that evaluators notice.

| Section | What it must contain | Common mistake avoided |
|---|---|---|
| Introduction | Scenario, aim, scope | Starting with textbook definitions |
| Assumptions | Given vs assumed values, labelled | Invented numbers presented as facts |
| Analysis | Tables, classification, comparison | Paragraphs with no structure |
| Calculations | Formula, substitution, result, meaning | Answer with no working |
| Limitations | What the model ignores | Claiming perfect security |
| Conclusion | Decision and next steps | Repeating the introduction |


## 4. Step 3 – Gather Evidence and Do the Calculations

Good assignments cite recognised sources — Stallings for security services and attacks, NIST for frameworks and risk management, ISO/IEC 27001 for management controls, and OWASP for application risks — instead of random websites. Where a task asks to quantify, I show the formula, substitute the values, give the result with units, and then interpret it: a password-cracking time or an ALE figure only earns full marks when I state what decision it changes. Calculations are checked twice, and spreadsheet-style tables are used so arithmetic can be verified at a glance.

Evidence also means honesty about simulation. If a number comes from my own small test or an assumed scenario value, I say so. Fabricated outputs — claiming a tool was run when it was not — are both unethical and easy for an evaluator to detect in a viva. Labelling illustrative values protects marks rather than losing them.


## 5. Step 4 – Write Clearly and Present Professionally

Each PDF carries a consistent header: department, course code and title, student name, register number, programme, session and date. Headings are numbered, tables have clear titles and column names, and every figure or table is referred to in the text. I write in short, direct sentences, define abbreviations at first use (MFA, ALE, ROSI), and keep one idea per paragraph. The target length is at least five pages for a full task, achieved by genuine analysis — extra tables, traces and justification — never by padding or repeated text.

- Use tables for classification and comparison; use numbered steps for procedures and traces.
- Keep terminology consistent: the same asset or control has the same name in every task.
- Proofread names, register number, course code and department on every page header and footer.

## 6. Step 5 – Upload to GitHub, Then Submit in VStudy

The submission workflow discussed is: finish the PDF, upload the PDF and a markdown version to the correct course repository on GitHub first — for this subject, DSA2707-INFORMATION-SECURITY-AND-PRIVACY under the account SR-0-7 — verify the files are listed in the repository, and only then submit in VStudy by attaching the same PDF, giving the GitHub repository link, and adding a small comment. Uploading to GitHub first guarantees the link in the portal points to real, finished work. After submitting, I verify the status shows SUBMITTED rather than assuming the click worked.

| Order | Action | Verification |
|---|---|---|
| 1 | Build PDF + markdown | Page count and header checked |
| 2 | Upload to DSA2707 GitHub repo | Files visible in repo, commit message clear |
| 3 | Attach PDF in VStudy + GitHub link + small comment | Attachment name shown before Submit |
| 4 | Press Submit | Status verified as SUBMITTED |


## 7. Academic Integrity and Viva Readiness

Assignments must be my own work: sources are cited, scenario values are labelled, and no other student's submission is copied or re-attributed. To be viva-ready, I keep a short list of the key numbers and decisions in each task — for example, why MFA was chosen over password-only login, and which control had the highest ROSI — so I can explain the reasoning without reading the PDF. If I cannot explain a number, it does not belong in the submission.


## 8. Conclusion

Preparing an assignment well is a repeatable process: rubric checklist, structured outline, cited evidence, shown calculations, honest labelling, consistent presentation, GitHub upload first, then verified portal submission. Following this method for the NexaPay framework tasks should convert knowledge into marks and make every submission defensible. This note itself follows the method it describes.


## 9. Worked Example – From Brief to Outline

To make the method concrete, consider Task 2 of this assignment: classify six incidents as passive or active and map them to security goals. Reading the rubric first shows marks for correct classification, correct goal mapping and justification. The outline therefore becomes: classification method in one paragraph, a six-row table with a justification column, a lookup test on unseen cases, one ambiguous case discussed, and a countermeasure summary. Notice that the outline already contains every rubric item before a single sentence of the final answer is written. This is the difference between writing and hoping, and planning and scoring.


## 10. Time Management and Drafting

Assignments are prepared in three passes. The first pass is the outline and shared facts. The second pass fills tables and calculations, because numbers take longest to verify. The third pass writes connecting paragraphs, the introduction and conclusion last, when the argument is known. Leaving submission to the final hour is avoided: GitHub upload and portal submission are done while there is still time to fix a wrong file or a failed upload. A draft saved only on one device is a risk, so the markdown version in the repository doubles as a backup.

| Pass | Output | Check before moving on |
|---|---|---|
| 1. Outline | Headings mapped to rubric | Every rubric line has a section |
| 2. Evidence | Tables, calculations, citations | Arithmetic verified, values labelled |
| 3. Writing | Full PDF with header/footer | Identity, pages, spelling, references |
| 4. Submission | GitHub upload, then VStudy | Files visible, status SUBMITTED |


## 11. Common Mistakes Discussed in Class

- Copying a template header with the wrong department, course code or register number.
- Giving a GitHub link to the wrong subject repository, or to a repository that does not exist yet.
- Submitting only a comment or link without attaching the PDF file.
- Presenting assumed scenario numbers as if they were measured facts.
- Writing definitions when the command word asked to compare, justify or quantify.
- Forgetting to verify the SUBMITTED status after pressing Submit.
Each of these mistakes is cheap to prevent with a final checklist and expensive to fix after grading. The checklist used for this subject is: correct header, correct repository, PDF attached, small comment, status verified.


## 12. Summary

Session 2 turned assignment preparation into a repeatable workflow with a worked example, drafting passes and a mistake checklist. Applying it to every DSA2707 task keeps quality consistent across the whole Assignment 1 framework.


## 13. Using Feedback and Improving the Next Assignment

Preparation does not end at submission. When marks and feedback return, I record which rubric lines lost marks and why — a missing justification, a calculation without interpretation, a table without a conclusion — and add that item to my checklist for the next task. Over a semester this feedback loop is worth more than any single assignment, because the same evaluator expectations repeat. For Assignment 1, feedback on Tasks 1-2 will directly improve Tasks 3-4, and so on, since the scenario and rubric style are shared.

I also keep every submitted PDF and markdown file in the course repository with a clear commit message. This creates a portfolio that shows progress, protects against lost files, and makes it easy to reuse consistent scenario facts. Version history on GitHub additionally proves the work developed over time, which supports academic integrity.


## 14. Final Checklist Before Submitting

- Header: department, course, name, register number, programme, session, date — all correct.
- Every rubric item has a section, table or calculation; command words obeyed.
- Assumed values labelled illustrative; sources cited; no fabricated outputs.
- PDF page count meets the expectation; markdown uploaded to the correct repository first.
- VStudy: PDF attached, GitHub link given, small comment, status verified SUBMITTED.

## References

[1] NIST SP 800-30, Guide for Conducting Risk Assessments. [2] W. Stallings, Cryptography and Network Security. [3] DSA2707 course material, Sessions 1–2 (Assignment 1 discussion and preparation). Scenario values are illustrative; no real organisation data was used.

