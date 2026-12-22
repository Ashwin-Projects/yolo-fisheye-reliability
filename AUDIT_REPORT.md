# Independent audit report: paper/paper.md and paper/paper.pdf

Scope: the paper text (`paper/paper.md`, line numbers below refer to it) and the rendered `paper/paper.pdf`, checked against the frozen design, the confirmatory result files, the pilot files and `confirmatory.py`. Read only; nothing in the sources was changed.
Repository state audited: `yolo-fisheye-reliability` at `5e6483c` (clean tree, `git pull --ff-only origin main` was already up to date).
Sources used (research archive, local checkout and a throwaway bare clone of the public branch):
`docs/CONFIRMATORY_DESIGN.md` @ `0e69ac1` (and its six earlier versions), `results_confirmatory/results/confirmatory/{targets,selected,summary,summary_confidence_control,decision}.csv` @ `05ab1b2`, `results/phase1b/summary.csv`, `docs/PILOT_SUMMARY.md`, `docs/CONFIRMATORY_RESULTS.md`, `docs/EXECUTION_MANIFEST.json` @ `30e58d1`, `confirmatory.py`, `phase1.py`, `phase1b.py`, `config.py`, `RESEARCH_LOG.md` (tip and history).

## Verdict

**No P1 finding.** Every number in the abstract, Section 4 and Table 1 reproduces from the raw `targets.csv` (I re-ran the frozen recipe; the bootstrap CIs agree to full precision), the decision rule was applied as pre-registered, and the paper's description of the design history is accurate in substance. The weaknesses are in interpretation and completeness: the paper attributes the edge effect to "distortion" although the design also changes position, border contact and the resampling of the person (F1); "edge" is not the edge of the image circle (F2); one claim about prior work is an unsupported universal negative (F3); the AI-assistance/audit paragraph does not match the state of the cited log (F4); and several limitations a reviewer would expect are missing (F6). There are 6 P2 and 9 P3 findings.

## Findings

### P2 (real error or gap; the pre-registered conclusion stands)

**F1. "Distortion" is confounded with position, border contact and resampling; the conclusion words this causally.**
Location: Title; abstract (line 9); Section 3 (line 33: "only the edge target is shaped by the off-axis distortion"); conclusion (line 84: "synthetic fisheye distortion made YOLO11n slightly more vulnerable ... than the person's smaller apparent size alone"); Limitations (lines 73–80).
Evidence: edge − center_shrunk differs in more than lens distortion.
(a) Position: the edge target sits 240 px right of the optical axis in the detector's input; center_shrunk sits at the middle. The paper never discusses position in the 640×640 input (letterbox, stride grid, gray padding, any position prior of the detector) as an alternative explanation. No planar-translation control (same position, no fisheye) exists.
(b) Border contact: in the cached per-target records, 56 of 772 edge boxes touch the canvas border (box clipped); 0 of 772 center_shrunk and 0 center boxes do. (Descriptive check: excluding those 56 pairs leaves the primary median at −0.0092, 95% CI [−0.0117, −0.0055], n = 716, so this is not driving the result, but it is a difference between the arms that the paper does not mention.)
(c) Resampling: center_shrunk is a bilinear `cv2.remap` of the source at a median scale of 0.61 horizontally and 0.90 vertically (`phase1.shrunk_placement`, `phase1.render`), with no pre-filter. It is an anisotropic squash with possible aliasing, not a uniform "smaller" copy. The Limitations bullet "matched box size, not matched content" covers only part of this.
Suggested fix: add a Limitations bullet for position, border contact and anisotropic resampling; change "made ... more vulnerable" to "was more vulnerable at the edge position than ... in this synthetic design" (the pre-registered label "distortion adds vulnerability" can stay, with one sentence saying it names the decision rule, not an isolated mechanism); optionally report the border-excluded result as a labelled post hoc sensitivity analysis.

**F2. "Edge" is at 53% of the half-diagonal (θ ≈ 42°), on one azimuth; the text suggests the edge of the image circle.**
Location: abstract (line 9: "at the edge"), line 13 ("towards the edge of the image circle"), line 29 ("normalized radius 0.75"), line 33.
Evidence: `config.PHASE1["edge_radius"] = 0.75` is a fraction of the half canvas *width* (320 px), so r_d = 240 px. With f = 324.1 px (half-diagonal 452.5 px ↔ 80°), this is θ = 42.4°, i.e. 53% of the half-diagonal and about half of θ_max. It is always placed to the right of the axis. Persons are upright (not rotated radially as in the overhead views motivating the introduction).
Suggested fix: state in Section 3 "normalized radius 0.75 of the half canvas width (240 px, θ ≈ 42° of θ_max = 80°), always to the right of the axis, people upright", and avoid "edge of the image circle" for this condition. Add the single azimuth and no radial rotation to Limitations.

**F3. "Prior attacks on fisheye perception (e.g. Sobh et al. [9]) did not compare vulnerability across image positions" is an unsupported universal negative.**
Location: Section 1, line 15.
Evidence: I read the full text of Sobh et al. (arXiv 2107.07449, HTML version). It attacks an OmniDet-based multi-task network on WoodScape fisheye images (FGSM-style white-box attack, 50 steps; evolution-strategy black-box attack; tasks: distance, segmentation, motion, detection), reports aggregate numbers on 100 test images, and contains no position, region, radial or object-size analysis. So the sentence is true *for [9]*. But the plural "Prior attacks on fisheye perception" claims more than one citation can support, and no systematic search is described.
Suggested fix: "To our knowledge, none of the attacks on fisheye perception we found, e.g. Sobh et al. [9], compares vulnerability across image positions." Or restrict it to [9] only.

**F4. The acknowledgement says every result was "independently re-audited" and "all problems found are documented in RESEARCH_LOG.md"; the cited log does not support this as written.**
Location: line 92.
Evidence: (a) `RESEARCH_LOG.md` at the tip of `rapid-comparison-protocol` (36 lines) is a thematic summary written on 2026-11-29 (`dc8a94b`); the 690-line per-problem log survives only in history (`git show 17fe1d6:RESEARCH_LOG.md`), a pointer the log itself gives. (b) Commit `17fe1d6` (2026-11-28, "Remove tool attribution from research records") deleted every "Found by <tool>" line and the tool names from audit headings, so the public record no longer shows which tool or person produced each audit. (c) "Independently" can be read as a human or third-party audit; per the earlier log the audits were done with an AI tool, which the paragraph does not say.
This bears on the disclosure (question 6): the AI use for code and drafting is stated, but the audit trail the reader is sent to has had the same information removed.
Suggested fix: say who audited (for example "audited by an AI code-review tool and by the author") and link the history version of the log (`17fe1d6`, or `17fe1d6^` if the original attribution should be shown) rather than the tip; or restore the detailed log. This is the author's decision; I only report the mismatch.

**F5. "Pre-registered" in the title and abstract is stronger than the evidence of registration.**
Location: title; abstract (line 9); line 17; line 84; Limitations line 80.
Evidence: all design commits are dated 2026-11-04 (15:26–17:42 +0530, author dates) in the author's own repository; the confirmatory results commit is 22:26 the same day. The public archive tip is dated 2026-12-19, and I found no external timestamp. Author dates can be set freely, and the repository was not public at the time. Limitations line 80 discloses this correctly, but the title and abstract do not.
Answer to audit question 5: "pre-registered after an exploratory pilot, before the confirmatory run" is a fair description of a *time-stamped design commit series*; it should not be read as a registry entry.
Suggested fix: title "A Pre-specified Study" or "... with a Committed Analysis Plan", or add "(design committed to the author's repository; no external registry)" to the abstract.

**F6. Missing limitations.**
Location: Section 5.
Evidence and suggested additions:
- *Eligibility filter.* 80 of 852 targets were excluded unevenly: undetected on the clean canvas in 32 (center), 69 (edge) and 50 (center_shrunk) cases. The analysis conditions on being detected in all three arms, so it says nothing about targets lost at the edge. Low-confidence edge targets, plausibly the easier ones to attack, are removed more often (direction of the resulting bias not tested; likely conservative). Not in Limitations.
- *Prominent, large people only.* Targets need box area ≥ 96² px and ≥ 2× every other person; the median edge box is about 30,700 px² (about 175²), 57% of the center area; none is below 32². The size effect cited from [8] concerns small objects, so the paper's size manipulation covers a different range.
- *Single azimuth/radius, upright people* (F2); *position and border contact* (F1).
- *One ε for the primary metric* is listed; add that the attack runs 50 steps *after* suppression, so the AUC mixes time-to-suppress with post-suppression confidence.
- *Pilot informed the design*: listed (line 80), fine.

### P3 (clarity, wording, small inaccuracies)

**F7. Interpretation of the median paired difference ("in the median pair").** Line 69, audit question 2. The median of paired differences is a point of the distribution of per-target differences, not a property of a typical pair; here 291 of 772 pairs go the other way. "In the median pair, the target's confidence ... was on average about 0.009 lower" is acceptable as shorthand but invites a reading as a typical effect. Suggested: "Half of the pairs had a mean-over-steps confidence difference of −0.0092 or lower (95% bootstrap CI for the population median [−0.0115, −0.0052])". Also say "AUC is the trapezoidal mean of the matching confidence over steps 0–50 (51 values, including steps after suppression, confidences down to 0.001)": `EVAL_CONF = 0.001`, and `np.trapezoid(confs)/50` gives half weight to the two end points. With that qualification the "mean confidence" reading is correct and not misleading.

**F8. Steps-to-suppress "showed no difference in the median pair".** Line 69 (and line 65). The median paired difference is 0 (CI [−1, 0]), but 611 of 772 pairs differ (369 edge earlier, 242 edge later, 161 tied), the mean paired difference is −1.27 steps, the per-condition medians are 4 (edge) and 5 (center_shrunk), and the Holm p is 4.64e-07 (reported in line 65). "No difference" is therefore too strong for a reader who skips line 65. Suggested: report the pair counts and say "the median paired difference was 0 steps (CI [−1, 0]), at the resolution of whole steps; 369 pairs were suppressed earlier at the edge, 242 later and 161 tied". This also supplies the missing pair counts for the secondary metrics.

**F9. "The effect is small" has no stated criterion; the size-vs-distortion sentence has no role there.** Lines 51 and 69, audit question 3.
Evidence: −0.0092 is 11% of the center_shrunk median AUC (0.082) and 14% of the edge median (0.0646). The difference of the per-condition medians is −0.0173, and the mean paired difference is −0.0180. The matched-pairs rank-biserial correlation is 0.28 (edge lower in 62% of pairs; sign test p = 8e-12). "Small next to the per-condition medians" holds only loosely.
For size vs distortion: the sentence comparing −0.0123 with −0.0092 is correctly caveated (untested; medians do not add). But the ordering is an artifact of using medians: per-target differences *do* add for means, and the mean paired differences are −0.0180 (edge − center_shrunk) and −0.0190 (center_shrunk − center), about equal (total −0.0370). So the juxtaposition overstates an imbalance of 1.34:1 that is 1.05:1 on means. A reader can still infer "size explains more" despite the caveat. Suggested: delete the comparison from "The effect is small" (it does not support smallness), and either delete it from Interpretation too or replace it by the additive mean decomposition with bootstrap CIs, labelled post hoc. Add the relative size (11–14%) and the 481/772 fraction to justify "small".
Answer to question 3: it is descriptive, but the median ordering alone is not enough to stop the inference; the changes above do.

**F10. Claim strength across sections (audit question 1).** Abstract, line 17, line 69 and line 84 all say the same thing at the same strength ("small", "slightly", the rule's label). None says more than the decision rule and Table 1 support *numerically*. The two words that go beyond are "made" (line 84, F1) and "targets this distortion with box size held fixed" (line 33; F1/F2). "Slightly more vulnerable" is supported by the median CI, Holm p, intercept CI and the matched subset (whose CI upper bound is −0.0001, so the subset result is borderline; line 65 says "in the same direction", which is fair).

**F11. "frozen, deterministic environment" (abstract).** Determinism settings were applied (manifest verified) but no repeat run showing bit-identical results is reported. Suggested: "run with deterministic settings in a frozen environment".

**F12. Design-history completeness.** Lines 39 and 88. The design file changed in seven commits; the paper names `afd9875`, `4e2aa06`, `299e16e`, `0e69ac1` and describes them accurately: one-sided rule → mirrored outcome and frozen statistics (`4e2aa06`, which also made the probe unable to run attacks, later relaxed), 300 → 852 targets with fallback (`299e16e`), device allow-list (`0e69ac1`). Not named: `84cc4dc` (image-id wording), `6b3f63d` (probe warm-up, exactly 2 eligible probe targets, protocol check), `e56cbb6` (require `warm_up = true`). Line 88 says "All design commits precede the manifest", which is true, but lists four of seven. Also, a CPU `--limit` code test on the first confirmatory targets (labelled TEST ONLY, separate caches) occurred before the freeze per the log (`--limit 2`; `run_confirmatory` takes `targets[:limit]` from the confirmatory list), so "before any confirmatory data were collected" (line 39) is true of the production run but not literally of code tests. Suggested: "before the production run" and a half-sentence on the code tests. Nothing here affects the analysis; the probe itself used pilot targets only.

**F13. Selection-rule wording.** Line 25: "at least twice that of every other person". The code compares with every other *person annotation including crowd regions* (`phase1.select_targets`, `others` built from all person annotations). Suggested: "every other person annotation, including crowd regions".

**F14. Unsourced / mismatched software statements.** Line 25 ("train2017 ... YOLO11n was trained on them") has no citation; cite the Ultralytics documentation. Reference [12] gives "version 11.0.0", while the run used package `ultralytics 8.4.200`, `torch 2.11.0+cu130`, Python 3.13.16 (manifest). State the package versions in the paper or Reproducibility. Line 13 (use of overhead fisheye cameras for people counting) has no citation; [1] and [2] could be cited if they say so.

**F15. Figure and PDF.** The PDF text matches `paper.md`; the figure is readable. Minor: in Figure 1b the dashed zero line sits on the right axis boundary (x-axis ends at 0.00) so it is half clipped, and the row labels sit inside the plotting area; in 1a the median line and the zero line almost coincide at this scale (the caption says so). References [1] and [3]–[7] have no link while the others do; [1] gives "Duan et al." only. Pages 1–2 end with unused space and references [9]–[14] spill to page 5 (accepted by the author).

## Direct answers to the audit-request questions

1. **Claim strength:** consistent across the four places (F10); only "made" and "targets this distortion" overreach.
2. **Statistics wording:** the median of paired differences, percentile bootstrap CI, two-sided Wilcoxon (zeros dropped, `method="auto"` → asymptotic at n = 772) and Holm (m = 3) are described correctly, and the Holm arithmetic checks (3·2.48e-25 = 7.44e-25; 2·2.77e-11 = 5.53e-11; max with 2.25e-08). The Wilcoxon test is described as a test, not as a test of the median, which is right; do not describe it as one. "In the median pair" and "no difference in the median pair" need rewording (F7, F8). The matched-subset result is worded fairly. Robustness of the intercept criterion: the classical t-interval assumes homoscedastic, roughly normal residuals, and the residuals are heavy-tailed (excess kurtosis 7.1), but HC3 robust SE gives [−0.0248, −0.0081] and a case bootstrap [−0.0249, −0.0081], so criterion 3 holds under both.
3. **Size vs distortion:** descriptive, but not sufficient to prevent the inference (F9).
4. **Citations:** [9] supports the narrow claim, not the plural one (F3). [8] supports "small objects lost more mAP than medium or large" (the paper reports this for mainly traditional detectors, 10–20 points more for small objects; for DETR/RTMDet/GLIP/Grounding DINO the gap is "smaller yet remains significant"); it concerns ensemble transfer attacks on COCO val, not YOLO11, so keep the wording "in an evaluation of attacks on object detectors". Uncited claims: F14.
5. **Pre-registration description:** accurate (F12 for completeness, F5 for the label).
6. **Limitations and acknowledgement:** F6 and F4. The three examples you listed: ε = 1/255 is covered, center_shrunk content is covered (but see F1c), the uneven exclusion is not covered.

## Checked and found correct

Numbers (paper-numbers-check; all MATCH against `summary.csv`, `summary_confidence_control.csv`, `decision.csv`, `selected.csv`, `results/phase1b/summary.csv`, and recomputed from `targets.csv` with `default_rng(0)` per metric, 10,000 resamples, `scipy.stats.wilcoxon` defaults, Holm m = 3, `linregress` with a t-interval; numpy 2.5.4 / scipy 1.18.1 as pinned):

| Number | Location | Source | Status |
|---|---|---|---|
| 852 selected, 772 eligible, 80 excluded (32/69/50) | l.47 | `selected.csv` NaN counts; no ineligible row has all three detected | MATCH |
| 952 qualifying targets; targets 101–952, ids 50811–581357; no pilot overlap | l.25 | `confirmatory_targets.json` (852 targets), `phase1_targets.json` (100), overlap 0 | MATCH |
| medians 0.1066 / 0.0646 / 0.082 | l.47 | `summary.csv` auc medians (0.10658 / 0.06464 / 0.08195) | MATCH |
| censored 15 / 8 / 15 | l.47 | `summary.csv` n_censored | MATCH |
| primary −0.0092, CI [−0.0115, −0.0052], raw p 2.77e-11, Holm 5.53e-11, 772 nonzero, 481/291 | abstract, l.49, Table 1 | `summary.csv` | MATCH |
| intercept −0.0165 [−0.0247, −0.0082]; slope 0.0582 [−0.0275, 0.1439] | l.49 | `summary_confidence_control.csv` | MATCH |
| "protects" fails on both CI criteria | l.49 | `decision.csv` | MATCH |
| edge − center −0.019 [−0.0256, −0.0147], 2.48e-25, 7.44e-25, 530/242 | Table 1 | `summary.csv` | MATCH |
| center_shrunk − center −0.0123 [−0.0149, −0.0082], 2.25e-08, 484/288 | Table 1 | `summary.csv` | MATCH |
| clean confidence −0.0157 [−0.019, −0.0128] | l.65 | `summary_confidence_control.csv` a_clean_conf | MATCH |
| matched subset n = 288, −0.0083 [−0.0163, −0.0001], Holm 0.0362 | l.65 | b_auc rows | MATCH |
| steps 0 [−1, 0] Holm 4.64e-07; ε_min 0 [0, 0] Holm 1.38e-06 | l.65 | `summary.csv` | MATCH |
| pilot 95 eligible, −0.0125 [−0.0303, −0.0042], p 0.00127 | l.67 | `results/phase1b/summary.csv` | MATCH |
| figure: 12 differences outside ±0.4, bins of 0.02, panel (b) values | Figure 1 | recomputed from `targets.csv` | MATCH |
| probe estimate 3.28 h; manifest SHA-256 in every result file | l.39, 88 | manifest (3.2756 h); `30e58d1` blob hash = `2b8c7756…` = `manifest_sha256` column | MATCH |
| 10,545.2 s | l.88 | only in prose `CONFIRMATORY_RESULTS.md` (Kaggle log not in the repository) | CANNOT RECOMPUTE; the paper states this itself |

Pre-registration check (`CONFIRMATORY_DESIGN.md` @ `0e69ac1`; unchanged at the public tip; the code files used for the run are identical to `05ab1b2` apart from CRLF; `run.py` later only gained unrelated stages):
Matches: targets, selection rule, eligibility, conditions and rendering, Measure 1 and 2 settings, AUC definition, primary metric/comparison, bootstrap (percentile, 10,000, seed 0), Wilcoxon, Holm (m = 3, formula), regression control, matched subset (|Δ| < 0.02), three-condition decision rule and its mirror, runtime fallback and its outcome, GPU/determinism protocol, manifest committed before run (`30e58d1` precedes `05ab1b2`).
Deviations: none in the run. Wording gaps only (F12).
Device consistency: OK. Pilot on CPU, confirmatory all on one Tesla T4, never pooled.

Citations (verified on the web where possible):
- [1], [2], [3], [4], [5], [6], [10], [11], [13], [14]: bibliographic details agree with what I know of these works; their roles in the sentences are standard (RAPiD, WEPDTOF, Michaelis benchmark, Thys printed patches, Madry PGD, Athalye EOT, Kannala–Brandt equidistance, COCO, Wilcoxon, Holm). I did not re-read their full texts.
- [7] Zhang et al., 360-Attack, CVPR 2022: confirmed (authors, venue, content: perturbations crafted in perspective views for spherical images). Page numbers differ between sources, but the paper gives none. "Wide-angle imagery" is a loose label for 360° images.
- [8] Nguyen et al., arXiv:2408.01934: exists, comment field says "Accepted for publication in the IEEE TNNLS"; small-object claim supported (see question 4). The size passage was read through a summarized fetch plus search snippets, not verbatim.
- [9] Sobh et al.: confirmed (F3).
- [12] Ultralytics citation form is the publisher's recommended one, but see F14.
- The public archive exists, and `afd9875`, `4e2aa06`, `299e16e`, `0e69ac1`, `30e58d1`, `05ab1b2` exist there with the same hashes; the design file and result CSVs at its tip are unchanged since freeze. (Local and public `rapid-comparison-protocol` have diverged after these commits; this does not affect the cited hashes.)

## Limits of this audit

I did not re-run the attack or the GPU run, and did not verify the Kaggle runtime. I did not open the full texts of [1]–[6], [10]–[14]. The check of [8] rests partly on a summarized page. The author-date timestamps cannot be verified independently. The border-contact and size figures were computed from the committed per-target caches, and the sensitivity checks (border exclusion, rank-biserial, mean decomposition, robust intercept CIs) are my own post hoc descriptive calculations, not pre-registered analyses.
