---
name: tailor-cv
description: Build a one-page CV for a specific job that passes the recruiter's screening rubric and AI ranking, using only true facts from profile.md and the master CV. Use when the user shares a job link or description and says "tailor my CV", "make a CV for this", "adapt my resume".
---

# Tailor a CV to one role

A CV has three readers, in order:
1. **The screen**: an ATS ranking (e.g. Workday HiredScore, Ashby criteria) or a recruiter
   ticking a rubric built from the job's basic qualifications and keywords.
2. **The hiring manager**, skimming for proof they've seen this problem solved before.
3. **The interview**, where every line can be questioned. So nothing can be invented.

## Steps

1. **Get the job description.** Fetch the link or use the pasted text. Save it to
   `applications/<company>-<role>/jd.md`.
2. **Build the rubric.** List the basic and preferred qualifications as a checklist, plus the
   10-15 keywords and phrases the JD repeats (tools, channels, functions, outcomes).
3. **Map evidence.** For each rubric line, find the true evidence in `profile.md` and
   `cv/master-cv.*`. Show the user a table: requirement | evidence | wording in the JD's own terms.
   Mark anything with no evidence and **ask the user** if they have done it. Never fill a gap
   with invented wording.
4. **Write the CV** in the format of the user's master CV (LaTeX, Word, Google Doc or Markdown):
   - Headline uses the **exact job title** from the posting.
   - Summary (2-3 lines) uses the JD's top phrases and the user's strongest matching numbers.
   - Bullets: action + what + measurable result, reordered so the rubric's top items come first.
   - Skills line repeats the JD's tool and channel names that the user really uses.
   - Right-to-work line next to contacts if relevant in that country.
   - Exactly one page, and fill it: no empty space at the bottom. Add another real case before
     shrinking fonts.
5. **ATS check** (if exported to PDF):
   - `pdftotext -layout cv.pdf -`: words intact, reading order correct, no boxes or broken ligatures.
   - The job title and at least 5 JD keywords are found in the extracted text.
   - `pdffonts cv.pdf`: every font shows `emb yes` and `uni yes`.
   - One page, under 1 MB.
   - **Never** hidden white text or "AI instructions": parsers show them to the recruiter.
6. **Report**: rubric coverage (e.g. 9/11 met), the remaining gaps, and the file path.
   Suggest `/find-hiring-manager` as the next step.

Save the result to `applications/<company>-<role>/`. Never submit the application.
