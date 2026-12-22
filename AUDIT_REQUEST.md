# Audit request: paper — claims, statistics wording, limitations and citations in paper/paper.md
Date: 2026-12-20   Stage: write-up (paper review; the code and the confirmatory run were audited earlier)
Auditor: independent audit by Claude Code in a separate session with a different model. Its response is `AUDIT_REPORT.md`.

## What was built

`paper/paper.md` reports a confirmatory study, pre-registered after an exploratory pilot, before the confirmatory run. The study asks whether synthetic fisheye distortion makes YOLO11n more vulnerable to a white-box PGD attack beyond a person's smaller apparent size. The primary comparison is edge − center_shrunk on the AUC of the confidence-versus-step curve (n = 772, Kaggle Tesla T4). Since the last commit before this stage (95a3c24), the five draft paragraphs have been rewritten (three introduction paragraphs, the Interpretation paragraph in Section 4, and the conclusion) and the acknowledgement has been updated. Further wording fixes came from a pre-registration check, a numbers check and a consistency read, and the HTML and PDF were rebuilt. No result, number, figure or reference was added or changed. Please review the **paper text only**, not the code.

## What to review

- Commits 95a3c24..85a27ae:
  - 1ecce6f Rewrite the introduction, interpretation and conclusion paragraphs of the paper and remove the draft markers
  - e8289e4 State in the acknowledgements that AI tools assisted with code and with drafting and editing text, checked by the author
  - b2267fe Describe all pre-data design commits in the method and reproducibility sections, and state that Measure 2 keeps the best iterate
  - 76bb2a1 Correct the interpretation of the median steps-to-suppress difference, which most pairs do not share
  - e82ccba Describe the median AUC difference as the median pair rather than the median person
  - d1632b9 Replace 'isolates' with a description that matches the box-size-only control in the method
  - 07a3375 Tighten the wording of the interpretation and conclusion paragraphs without changing their claims
  - 1da519a Rebuild the paper HTML and PDF from the revised text (5 pages)
  - 52396c6 Add an audit request for an independent review of the paper's claims, statistics wording, limitations and citations
  - ef760cd Replace the Draft label in the paper header with Preprint (not peer-reviewed), December 2026
  - 67597a9 Attribute the 10,545.2 s run time to the Kaggle version log in the reproducibility paragraph
  - b68be9e Reword the related-work claim on attacks against person detection so it does not overstate one citation
  - 545ba5f Describe the size-only and distortion median differences identically in the results and interpretation, as untested point estimates
  - 432f4a9 List AUDIT_REQUEST.md in the review allowlist
  - 85a27ae Rebuild the paper HTML and PDF after the final wording fixes (5 pages)
- Files, most important first:
  - `paper/paper.md`: the paper source; all claims are here.
  - `paper/paper.pdf`: the rendered edition (5 A4 pages); check layout and that it matches the source.
  - Sources in the public research archive (branch `rapid-comparison-protocol`), read-only:
    - `docs/CONFIRMATORY_DESIGN.md` at `0e69ac1`: the frozen pre-registration (design, analysis, decision rule).
    - `results_confirmatory/results/confirmatory/{summary.csv, summary_confidence_control.csv, decision.csv, selected.csv, targets.csv}` at `05ab1b2`: the confirmatory result files every confirmatory number should trace to.
    - `results/phase1b/summary.csv`: pilot numbers.
    - `docs/CONFIRMATORY_RESULTS.md`, `docs/PILOT_SUMMARY.md`: generated summaries (prose, not primary sources).

## How to run it

- Rebuild the paper (run on Windows at 85a27ae, CPU, about 10 s; requires Microsoft Edge or Chrome):
  `C:\research\.venv\Scripts\python.exe paper/build_paper.py`
  Prints `Wrote ...paper.html and ...paper.pdf (5 pages)`.
- Number recomputation: the author recomputed the confirmatory numbers from `targets.csv` at `05ab1b2`, following the frozen recipe in the design document (pivot by image id, `default_rng(0)` per metric in the order edge − center, edge − center_shrunk, center_shrunk − center, 10,000 resamples, `scipy.stats.wilcoxon` defaults, Holm with m = 3, `linregress` with a t-interval). That script is not in this repository; reproducing it is optional.

## Expected outputs

- 5-page PDF. Primary result: median paired AUC difference edge − center_shrunk −0.0092, 95% bootstrap CI [−0.0115, −0.0052], raw Wilcoxon p 2.77e-11, Holm p 5.53e-11; regression intercept −0.0165, 95% CI [−0.0247, −0.0082]; pre-registered conclusion "distortion adds vulnerability". All other numbers in Section 4 and Table 1 should match `summary.csv` and `summary_confidence_control.csv` at the precision shown.

## Known risks

- **Citation support not checked against the full texts in this stage.** The new sentence "Prior attacks on fisheye perception (e.g. Sobh et al. [9]) did not compare vulnerability across image positions." (Section 1, paragraph 2) is a claim about what [9] did not do; it was written from the author's reading and was not re-checked against the paper here. The Nguyen et al. [8] small-object claim is reused from Section 2.
- **Interpretation of the AUC as mean confidence.** Section 4 Interpretation states that the AUC is the target's mean confidence over the 50 steps (trapezoidal rule) and translates −0.0092 into "about 0.009 lower confidence in the median pair". The code computes `np.trapezoid(confs) / 50` over 51 values, so this holds as a trapezoidal mean; please check that the wording is not misleading.
- **Size vs distortion comparison.** The draft said smaller size "accounts for a substantial part of the edge effect"; this was replaced because no test compares the two comparisons and medians of paired differences do not add. Section 4 "The effect is small" and the Interpretation now both say that the median difference of center_shrunk − center (−0.0123) was larger in magnitude than that of edge − center_shrunk (−0.0092), as untested point estimates (the CIs overlap).
- **Runtime 10,545.2 s** (Reproducibility) comes from the Kaggle version log and is not stored in any result file; the paper now says so.
- **Layout.** References [9]–[14] continue onto page 5; the author accepted this (5 pages, within the 6-page limit).

## Questions for the auditor

1. **Claim strength across sections.** Do the abstract (line 9), introduction paragraph 3 (line 17), the Interpretation paragraph (line 69) and the conclusion (line 84) state the primary result at the same strength? Does any of them say more than the decision rule and Table 1 support (for example, "slightly more vulnerable", "targets this distortion with box size held fixed")?
2. **Statistics wording.** Is the Interpretation paragraph's reading of the median paired AUC difference ("in the median pair, the target's confidence during the attack was on average about 0.009 lower") and of the steps-to-suppress median ("no difference in the median pair (0 steps, 95% CI [−1, 0])") correct for a median of paired differences with a percentile bootstrap CI? Should the Holm p-values or the matched-subset result be worded differently anywhere?
3. **Size vs distortion.** "The effect is small" (line 51) and the Interpretation (line 69) both say the median difference of center_shrunk − center (−0.0123) was larger in magnitude than that of edge − center_shrunk (−0.0092), as untested point estimates, and the Interpretation adds that medians of paired differences do not add, so the results do not divide the edge effect between size and distortion. Is this purely descriptive, and is it enough to stop a reader from inferring that size explains more of the edge effect than distortion?
4. **Citation support.** Does Sobh et al. [9] support "did not compare vulnerability across image positions" (line 15)? Does Nguyen et al. [8] support "small objects lost more mAP under attack than bigger ones" (lines 15 and 21)? Is any claim about prior work left without a citation?
5. **Pre-registration description.** Do Section 3 "Pre-registration and execution" (line 39) and the Reproducibility paragraph (line 88) describe the design history (afd9875 → 4e2aa06 → 299e16e → … → 0e69ac1, all before the manifest 30e58d1 and the results 05ab1b2) accurately? Is "pre-registered after an exploratory pilot, before the confirmatory run" a fair label, given that the design is a series of repository commits rather than an external registry entry?
6. **Limitations and acknowledgement.** Are any limitations missing that a reviewer would expect (for example: the attack uses ε = 1/255 only for the primary metric, center_shrunk matches box size but not content, the eligibility filter excludes 80 targets unevenly across conditions)? Does the acknowledgement (line 92) disclose the AI assistance with code and text adequately?
