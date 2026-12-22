# Does Fisheye Distortion Add Adversarial Vulnerability Beyond Smaller Apparent Size? A Pre-registered Study with YOLO11n on Synthetic Fisheye Images

**Ashwin Lakshminarasimhan**, VIT Vellore

**Preprint (not peer-reviewed) · December 2026** · all confirmatory numbers come from the result files committed in archive commit [`05ab1b2`](https://github.com/Ashwin-Projects/yolo-reliability-shift-attacks/commit/05ab1b2b9efde158d8074f609cdc667a1ed5ca26)

## Abstract

People near the edge of an overhead fisheye image are both distorted and smaller than people near the center, so a higher adversarial vulnerability at the edge could come from either property. We separate the two with a controlled synthetic design: the same COCO val2017 person is rendered at the center of a synthetic equidistant fisheye, off-axis near the edge (about 42° from the axis, on one side; the canvas corners lie at 80°), and at the center shrunk to the edge box's width and height (center_shrunk). A white-box PGD attack on YOLO11n records the target's confidence over 50 steps, and the area under this curve (AUC; smaller means more vulnerable) is the primary metric. After an exploratory CPU pilot on 95 people, a confirmatory run on 772 eligible people, pre-registered after the pilot and before the run, was executed on a Kaggle Tesla T4 in a frozen, deterministic environment. The median paired AUC difference (edge − center_shrunk) was −0.0092 (95% bootstrap CI [−0.0115, −0.0052]; Holm-corrected Wilcoxon p = 5.53e-11), and the intercept of a regression that adjusts for clean confidence had a 95% CI of [−0.0247, −0.0082], so the pre-registered rule concluded "distortion adds vulnerability": edge targets were slightly more vulnerable than size-matched center targets, a comparison that changes position as well as distortion. The effect is small, the distortion is synthetic, and the study covers one detector and one white-box digital attack; it has not been tested on real fisheye cameras.

## 1 Introduction

Overhead fisheye cameras cover a whole room from the ceiling, which makes them useful for people counting and occupancy monitoring. Work on this view, such as the RAPiD detector [1] and the WEPDTOF benchmark [2], shows that people in these images appear rotated and more distorted the further they are off-axis. A counting system depends on a person detector. An adversarial attack that suppresses a detection removes that person from the count. It is therefore useful to know whether people at some image positions are easier to attack than others.

A comparison of people at the center and at the edge of a fisheye image is confounded. A person near the edge is warped by the lens. The same person also covers fewer pixels than at the center. Both properties could make the person easier to attack, and apparent size is known to matter: in an evaluation of attacks on object detectors, small objects lost more mAP under attack than bigger ones [8]. If edge people are easier to attack, the cause could therefore be the distortion, the smaller apparent size, or both. In real footage the two are hard to separate, because position, size, pose and occlusion vary together. Sobh et al. [9] attacked a fisheye perception model but did not compare vulnerability across image positions.

This paper asks one question: **does fisheye distortion add adversarial vulnerability beyond a person's smaller apparent size?** We study it for one detector, YOLO11n, and one white-box digital attack. The same COCO val2017 person is rendered in a synthetic fisheye at the center, off-axis near the edge, and at the center shrunk to the edge box's width and height, so that the edge and shrunk targets have the same box size and differ in off-axis distortion and position. The study was pre-registered after an exploratory pilot, before the confirmatory run. In that run, on 772 eligible people, the edge target was slightly more vulnerable than the shrunk center target (median paired AUC difference −0.0092), so the pre-registered decision rule concluded "distortion adds vulnerability"; the effect is small.

## 2 Related work

Michaelis et al. [3] showed that object detectors lose substantial accuracy under common image corruptions, which motivates testing detectors under controlled image changes such as the synthetic distortion used here. Adversarial attacks on person detection have been demonstrated [4]: Thys et al. hid people from a detector with printed adversarial patches. We use the projected gradient descent (PGD) attack of Madry et al. [5] in the digital domain. Athalye et al. [6] showed that attacks optimised over a distribution of transformations remain effective under those transformations; our attack is not optimised in this way, and it does not adapt to the fisheye geometry. For wide-angle imagery, Zhang et al. [7] craft distortion-aware adversarial perturbations for 360° images from perspective views. For overhead fisheye images, Duan et al. [1] introduced rotation-aware people detection, and Tezcan et al. [2] released the WEPDTOF dataset and benchmark for in-the-wild people detection and tracking from overhead fisheye cameras. Object size matters for adversarial vulnerability: in an evaluation of attacks on object detectors, Nguyen et al. [8] report larger mAP drops under attack for small objects than for medium or large ones, so a comparison between image positions has to control apparent size. Sobh et al. [9] applied white-box and black-box attacks to a multi-task perception network for surround-view fisheye cameras, including its object detection task. Kannala and Brandt [10] describe the common fisheye lens projections, including the equidistance projection used here.

## 3 Method

**Targets.** The targets come from COCO val2017 [11]; train2017 images are not used because YOLO11n was trained on them. Images are taken in ascending id order, and in each image the largest non-crowd person is the target if its box area is at least 96², the box is at least 1 px from every image border, and its area is at least twice that of every other person. val2017 contains 952 qualifying targets. Targets 1–100 formed the pilot, and the confirmatory run used all remaining targets, 101–952 (image ids 50811 to 581357), which share no image with the pilot. A target is eligible if YOLO11n detects it (confidence ≥ 0.25, IoU ≥ 0.5) on the clean canvas in all three conditions; ineligible targets are excluded without replacement.

**Rendering.** Each image is rendered onto a 640×640 canvas with an equidistant fisheye model [10] whose half-diagonal corresponds to θ_max = 80°; the canvas area outside the source image is gray (114). Three conditions place the same target:

- **center:** the target's box center on the optical axis, at its original scale;
- **edge:** the target's center at normalized radius 0.75 of the half canvas width, i.e. 240 px from the optical axis (θ ≈ 42°, against θ_max = 80° at the canvas corners), always to the right of the axis, at its original scale and upright (not rotated radially). "Edge" names this off-axis, near-edge position, not the rim of the image circle;
- **center_shrunk:** the target centered and scaled so that its box on the canvas has the edge box's width and height.

The edge and center_shrunk targets therefore have the same apparent box size. They differ in the off-axis distortion and also in their position on the canvas, so the paired comparison edge − center_shrunk compares edge rendering (distortion and position together) with a size-matched center target; it does not isolate the distortion, and the content inside the box is not matched (Section 5). edge − center and center_shrunk − center are secondary comparisons.

**Model and attack.** The detector is YOLO11n (`yolo11n.pt`) [12], person class only. The white-box attack [5] backpropagates through a differentiable letterbox and minimises a targeted loss, the sum of the top-20 person scores among predictions with IoU ≥ 0.3 to the target box (with a fallback to predictions whose center lies inside the box). Measure 1, which gives the primary metric, runs global PGD with ε = 1/255, step size 0.25/255 and 50 steps, with no random start and no best-iterate selection. After every step the image is rounded to 8 bits, passed through the normal inference path, and the target's matching confidence is recorded. Measure 2 (secondary) restricts PGD to the target box and tries ε ∈ {1, 2, 4, 8, 16}/255 in ascending order with 20 steps, step size ε/4 and best-iterate selection.

**Metrics.** The primary metric is the **AUC** of the confidence-versus-step curve: the trapezoidal area over steps 0–50, divided by 50. A smaller AUC means the target's confidence falls faster, that is, the target is more vulnerable. The pilot showed that AUC is the only one of the three metrics that is continuous and does not saturate; the two secondary metrics are steps-to-suppress (the first step at which the target is no longer detected; 51 if never) and the localized ε_min of Measure 2 (32/255 if never suppressed). The clean confidence is the step-0 value of Measure 1.

**Pre-registration and execution.** The pilot (targets 1–100, 95 eligible, CPU) was exploratory. After its results were known, the confirmatory design was written down and committed (pre-registered) before any confirmatory code or run. It fixed the targets, the conditions, the metrics and primary comparison, the statistics and the three criteria for "distortion adds vulnerability". Further commits, all made before any confirmatory data were collected, froze the exact statistical implementation, added the mirrored "distortion protects" outcome and specified the GPU protocol. One amendment in that period raised the sample from 300 targets to all 852 remaining targets, with a pre-specified fallback to targets 101–400 if a timing probe estimated more than 10 hours of runtime. The probe estimated 3.28 hours, so targets 101–952 were used. The probe also wrote an execution manifest (GPU, driver, CUDA and library versions, the SHA-256 of the weights and all determinism settings), which was committed before the run; the confirmatory stage aborted if the live environment differed from it. The whole confirmatory run used one Kaggle Tesla T4 in float32, with TF32 disabled, deterministic cuDNN and `torch.use_deterministic_algorithms(True)`, and no fallback to non-deterministic operations. Pilot (CPU) and confirmatory (GPU) results are never pooled.

**Statistics.** For each metric and comparison, the paired difference is first − second over eligible targets. We report the median paired difference with a 95% percentile bootstrap CI (10,000 resamples over targets, seed 0) and a two-sided Wilcoxon signed-rank test with zero differences dropped [13]. Within each metric, the three comparisons are corrected with the Holm step-down procedure [14]: with the raw p-values sorted as p(1) ≤ p(2) ≤ p(3), the adjusted values are min(1, 3·p(1)), min(1, max(p̃(1), 2·p(2))) and min(1, max(p̃(2), p(3))). Because clean confidence differs between conditions, a confidence control regresses the paired AUC difference on the paired clean-confidence difference by ordinary least squares; the intercept estimates the AUC difference at equal clean confidence, with a classical t-interval. A second control repeats the analysis on the pairs with |Δ clean confidence| < 0.02.

**Decision rule.** The confirmatory run concludes "distortion adds vulnerability" only if all three of the following hold for edge − center_shrunk: (1) the 95% bootstrap CI of the median paired AUC difference lies entirely below 0; (2) the Holm-corrected Wilcoxon p is below 0.05; (3) the 95% CI of the regression intercept lies entirely below 0. It concludes "distortion protects" only if the three mirrored conditions hold, and otherwise "does not support either direction". Secondary metrics, secondary comparisons and the matched subset are reported but do not enter the decision.

## 4 Results

**Sample.** Of the 852 selected targets, 772 were eligible and 80 were excluded because they were not detected on the clean canvas in at least one condition (32 in center, 69 in edge and 50 in center_shrunk; these sets overlap). The median AUC was 0.1066 at center, 0.0646 at edge and 0.082 in center_shrunk. Measure 1 did not suppress the target within 50 steps for 15 (center), 8 (edge) and 15 (center_shrunk) targets.

**Primary result.** The median paired AUC difference edge − center_shrunk was **−0.0092** (95% CI [−0.0115, −0.0052]; raw Wilcoxon p = 2.77e-11, Holm-corrected p = 5.53e-11, all 772 pairs nonzero). The edge target had the smaller AUC in 481 pairs and the larger in 291. The regression on the paired clean-confidence difference gave an intercept of −0.0165 (95% CI [−0.0247, −0.0082]) with a slope of 0.0582 (95% CI [−0.0275, 0.1439]). All three conditions of the decision rule held, so the pre-registered conclusion is **"distortion adds vulnerability"**. This label names the outcome of the decision rule, not an isolated mechanism: the edge targets were slightly more vulnerable than the size-matched center targets, which differ in position as well as in distortion. The mirrored rule for "distortion protects" failed on both of its CI criteria.

**The effect is small.** A median difference of −0.0092 is small next to the per-condition medians of 0.0646 (edge) and 0.082 (center_shrunk), and next to the spread of the per-target differences (Figure 1a). The median difference of the size-only comparison center_shrunk − center (−0.0123) was larger in magnitude than that of the distortion comparison edge − center_shrunk (−0.0092); these are descriptive point estimates, and the two comparisons were not tested against each other.

![Figure 1](figures/fig_auc_difference.svg)

*Figure 1. (a) Paired AUC differences edge − center_shrunk for the 772 eligible targets (bins of 0.02; the 12 differences outside ±0.4 are drawn in the end bins). The solid line is the median and the shaded band, barely wider than the line, its 95% bootstrap CI; the dashed line marks 0. (b) Median paired AUC differences with 95% bootstrap CIs for the three comparisons, and the confidence-adjusted regression intercept for edge − center_shrunk (blue: the quantities in the decision rule). Data: targets.csv, summary.csv and summary_confidence_control.csv of the confirmatory run.*

**Table 1.** Paired AUC comparisons (n = 772). Holm correction across the three comparisons. "Less / more": pairs in which the first condition had the smaller / larger AUC.

| Comparison | Median diff. | 95% CI | Wilcoxon p (raw) | Holm p | Less / more |
|---|---:|---:|---:|---:|---:|
| edge − center_shrunk (primary) | −0.0092 | [−0.0115, −0.0052] | 2.77e-11 | 5.53e-11 | 481 / 291 |
| edge − center | −0.019 | [−0.0256, −0.0147] | 2.48e-25 | 7.44e-25 | 530 / 242 |
| center_shrunk − center | −0.0123 | [−0.0149, −0.0082] | 2.25e-08 | 2.25e-08 | 484 / 288 |

**Secondary analyses** (not part of the decision). Clean confidence was lower at the edge than in center_shrunk (median paired difference −0.0157, 95% CI [−0.019, −0.0128]). On the 288 pairs with |Δ clean confidence| < 0.02, the median AUC difference edge − center_shrunk was −0.0083 (95% CI [−0.0163, −0.0001]; Holm p = 0.0362), in the same direction as the full sample. The discrete secondary metrics had median differences at the limit of their resolution: for edge − center_shrunk, steps-to-suppress gave 0 (95% CI [−1, 0]; Holm p = 4.64e-07) and localized ε_min gave 0 (95% CI [0, 0]; Holm p = 1.38e-06).

**Post hoc robustness check** (descriptive, not pre-registered). The edge box touched the canvas border for 56 of the 772 eligible targets; no center or center_shrunk box did. Excluding these 56 pairs left the median paired AUC difference edge − center_shrunk at −0.0092 (95% bootstrap CI [−0.0117, −0.0055], n = 716).

**Pilot, reported separately.** The exploratory CPU pilot (95 eligible targets) gave a median AUC difference edge − center_shrunk of −0.0125 (95% CI [−0.0303, −0.0042]; raw Wilcoxon p = 0.00127), in the same direction. It is not pooled with the confirmatory run.

**Interpretation.** The AUC is the target's mean confidence over the 50 attack steps (trapezoidal rule). In the median pair, the target's confidence during the attack was therefore on average about 0.009 lower at the edge than at the center with the same box size. The direction varied between people (481 pairs smaller, 291 larger), and steps-to-suppress, at its resolution of whole steps, showed no difference in the median pair (0 steps, 95% CI [−1, 0]). The difference remained after adjusting for clean confidence, but the effect is small. The median difference of the size-only comparison center_shrunk − center (−0.0123) was larger in magnitude than that of edge − center_shrunk (−0.0092). The two were not tested against each other, and medians of paired differences do not add, so the results do not divide the edge effect between size and distortion. The comparison is between edge rendering and a size-matched center target, so it does not separate the distortion from the position on the canvas, and the design does not explain why the edge rendering is easier to attack; the result applies only to synthetic equidistant distortion, YOLO11n and a white-box digital PGD attack.

## 5 Limitations

- **Synthetic distortion.** The fisheye is an equidistant remap of perspective COCO images, not footage from a real fisheye camera. Real overhead views also differ in viewpoint, pose and occlusion.
- **Matched box size, not matched content.** center_shrunk matches the edge target's box width and height, not the distribution of pixels inside the box. It is a bilinear, anisotropic rescaling of the source without pre-filtering, not a uniformly smaller copy.
- **Edge rendering, not distortion alone.** The edge and center_shrunk targets differ in position on the canvas as well as in distortion, and no control places an undistorted target off-axis. The edge box also touched the canvas border in 56 of 772 pairs, against none in the other conditions; the post hoc check in Section 4 shows that these pairs do not drive the median.
- **One detector.** Only YOLO11n was tested; other sizes and other detector families may behave differently.
- **One attacker.** The attack is white-box, digital and non-adaptive, with one ε for the primary metric. No physical, transfer or transformation-aware attack [6] was tested.
- **Small effect.** The primary difference is small next to the spread of per-target differences; its practical importance for a deployed system is not established.
- **No real-camera test.** The result has not been checked on real overhead fisheye images, such as WEPDTOF [2].
- **CPU pilot, GPU confirmatory run.** The pilot ran on CPU and the confirmatory run on a T4 GPU. Their results are reported separately and never mixed.
- **Design history.** The confirmatory design, including the choice of AUC as the primary metric, was written after the pilot results were known; in the pilot the three metrics were weighted equally. The pre-registration is a series of commits in the author's repository, now public, not an entry in an external registry.

## 6 Conclusion and next steps

In a study pre-registered after an exploratory pilot, before the confirmatory run, edge targets in a synthetic fisheye were slightly more vulnerable to a white-box PGD attack on YOLO11n than size-matched center targets: on 772 COCO val2017 people, the median paired AUC difference between edge and size-matched center targets was −0.0092 (95% bootstrap CI [−0.0115, −0.0052]). The effect is small, and it was measured with synthetic distortion, one detector and one digital attack, so it does not show how deployed fisheye systems behave. Next steps are to repeat the comparison on real overhead fisheye images such as WEPDTOF [2], where size and position can only be controlled statistically, and to test other YOLO11 sizes and other detectors, including RAPiD [1], under adaptive attacks optimised over transformations [6] and physical attacks [4].

## Reproducibility

Code, design documents and results are in the public [research archive](https://github.com/Ashwin-Projects/yolo-reliability-shift-attacks/tree/rapid-comparison-protocol) (branch `rapid-comparison-protocol`). The confirmatory design was first committed in [`afd9875`](https://github.com/Ashwin-Projects/yolo-reliability-shift-attacks/commit/afd987599d42e126e1e8fd2c3d032f5548e0a5fa), given its frozen statistics, mirrored outcome and GPU protocol in [`4e2aa06`](https://github.com/Ashwin-Projects/yolo-reliability-shift-attacks/commit/4e2aa06ca526489fd9faaf31239300f208d4bbc7), amended to targets 101–952 in [`299e16e`](https://github.com/Ashwin-Projects/yolo-reliability-shift-attacks/commit/299e16e82180db55a144e4dd7b58dca12c479e0a), and frozen in [`0e69ac1`](https://github.com/Ashwin-Projects/yolo-reliability-shift-attacks/blob/0e69ac13ce4e336e6f89ea17d4552469df233d2e/docs/CONFIRMATORY_DESIGN.md). The execution manifest was committed in [`30e58d1`](https://github.com/Ashwin-Projects/yolo-reliability-shift-attacks/commit/30e58d1f5782aa5e66fff2867543a8bbfced55b7) (its SHA-256 is recorded in every result file), and the confirmatory results in [`05ab1b2`](https://github.com/Ashwin-Projects/yolo-reliability-shift-attacks/commit/05ab1b2b9efde158d8074f609cdc667a1ed5ca26). All design commits precede the manifest and the results. The Kaggle run took 10,545.2 s (wall clock, as reported in the Kaggle version log; this value is not stored in the result files). The figure is drawn by `paper/make_figure.py` from the committed result CSVs, and `paper/build_paper.py` builds this paper. The [confirmatory results](https://github.com/Ashwin-Projects/yolo-reliability-shift-attacks/blob/rapid-comparison-protocol/docs/CONFIRMATORY_RESULTS.md) and the [pilot summary](https://github.com/Ashwin-Projects/yolo-reliability-shift-attacks/blob/rapid-comparison-protocol/docs/PILOT_SUMMARY.md) list every reported number with its source file.

## Acknowledgements

AI tools (Claude Code and OpenAI Codex) assisted with writing the code and with drafting and editing parts of the text. All design decisions, analyses and conclusions are the author's, and the author checked all code, text and results. The code, the results and this paper were audited by AI tools, each audit in a separate session from the work it reviewed. RESEARCH_LOG.md in the research archive is a summary of the problems found; the detailed per-problem log, through 5 November 2026, is in the repository history ([`b7758d5`](https://github.com/Ashwin-Projects/yolo-reliability-shift-attacks/blob/b7758d548a5aabe39622fb7c1ff4a16bca0b100c/RESEARCH_LOG.md)).

## References

[1] Duan et al. RAPiD: Rotation-Aware People Detection in Overhead Fisheye Images. CVPR Workshops, 2020.

[2] Tezcan, Duan, Cokbas, Ishwar and Konrad. [WEPDTOF: A Dataset and Benchmark Algorithms for In-the-Wild People Detection and Tracking from Overhead Fisheye Cameras](https://openaccess.thecvf.com/content/WACV2022/html/Tezcan_WEPDTOF_A_Dataset_and_Benchmark_Algorithms_for_In-the-Wild_People_Detection_WACV_2022_paper.html). WACV, 2022.

[3] Michaelis et al. Benchmarking Robustness in Object Detection: Autonomous Driving when Winter is Coming. arXiv:1907.07484, 2019.

[4] Thys et al. Fooling Automated Surveillance Cameras: Adversarial Patches to Attack Person Detection. CVPR Workshops, 2019.

[5] Madry et al. Towards Deep Learning Models Resistant to Adversarial Attacks. ICLR, 2018.

[6] Athalye et al. Synthesizing Robust Adversarial Examples. ICML, 2018.

[7] Zhang et al. 360-Attack: Distortion-Aware Perturbations from Perspective-Views. CVPR, 2022.

[8] Nguyen et al. [A Survey and Evaluation of Adversarial Attacks for Object Detection](https://arxiv.org/abs/2408.01934). arXiv:2408.01934, 2024; accepted for publication in IEEE Transactions on Neural Networks and Learning Systems.

[9] Sobh, Hamed, Ravi Kumar and Yogamani. [Adversarial Attacks on Multi-task Visual Perception for Autonomous Driving](https://doi.org/10.2352/J.ImagingSci.Technol.2021.65.6.060408). Journal of Imaging Science and Technology 65(6), 2021.

[10] Kannala and Brandt. [A Generic Camera Model and Calibration Method for Conventional, Wide-Angle, and Fish-Eye Lenses](https://doi.org/10.1109/TPAMI.2006.153). IEEE Transactions on Pattern Analysis and Machine Intelligence 28(8):1335–1340, 2006.

[11] Lin et al. [Microsoft COCO: Common Objects in Context](https://doi.org/10.1007/978-3-319-10602-1_48). ECCV, 2014.

[12] Jocher and Qiu. [Ultralytics YOLO11](https://github.com/ultralytics/ultralytics), version 11.0.0. Software, 2024.

[13] Wilcoxon. [Individual Comparisons by Ranking Methods](https://doi.org/10.2307/3001968). Biometrics Bulletin 1(6), 1945.

[14] Holm. [A Simple Sequentially Rejective Multiple Test Procedure](https://www.jstor.org/stable/4615733). Scandinavian Journal of Statistics 6(2):65–70, 1979.
