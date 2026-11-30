# ATS playbook: what actually filters you out

## What my own data showed

I tracked my own search (UK marketing roles, Sept-Nov 2026). Counts are approximate,
taken from confirmation and rejection emails.

**How fast rejections came (15 rejections):**

| Time to rejection | Count | What it means |
|---|---|---|
| 1-12 minutes | 2 | An automatic knock-out on the application form (years, salary, office days) |
| 1-3 days | 7 | A human or an AI ranking looked at the CV |
| 5-13 days | 6 | A batch rejection after the shortlist was picked |

**Conclusion: the "robot" didn't eat my CV.** The PDF parsed cleanly. People and AI rankings
(Workday HiredScore grades A-D, Ashby marks "meets / does not meet" per criterion) did the
filtering, plus the form questions.

**Which channels worked:** about 100 cold applications led to 4 conversations with a real person
(roughly 4%), all at small and mid-size companies. The strongest processes came from referrals or
from companies approaching me. Easy Apply to recruitment agencies: zero.

## What to do

1. **The form is the first filter.** An instant rejection means a form answer knocked you out.
   Answer honestly, but don't under-claim if you really match.
2. **Get a human to open the CV.** Within a day of applying, send the hiring manager or recruiter
   2-3 lines with one number and the job link (`/find-hiring-manager`). A referral is better still.
3. **Apply early**: in the first 48-96 hours, on the company's own site, not via Easy Apply.
4. **Exact job title** in your CV headline, and the JD's own phrases in summary and skills.
   Both the AI ranking and the recruiter compare against those words.
5. **Right-to-work line** next to your contacts, if it's a question in that market.
6. **Aim where you score 60+.** Stretch roles at 45-55 get cut at the ranking stage. That's not the ATS.
7. **Workday**: one profile per company; don't withdraw and re-apply to the same job.
8. **Never** hide white text or prompts for AI in the CV. Parsers show it to the recruiter as plain text.
9. **Referrals first, cold applications second.** Keep a `network.csv` and check it for every role.
10. **Public referral lists work, if you treat them like a CRM.** Verify the person still works
    there, respect their restrictions, ask one person per role, log every message (`/referral-scout`).

## PDF check before sending
- `pdftotext -layout cv.pdf -`: words intact, line order right, no boxes.
- The job title and 5 JD keywords are found in the text.
- `pdffonts cv.pdf`: every font shows `emb yes` and `uni yes`.
- One page, under 1 MB.
