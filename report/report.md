# Person Detection Reliability Under Image Shift and Overhead Fisheye Distortion

Ashwin Lakshminarasimhan · VIT, India

## Abstract

This edition reports three completed studies of person detection in overhead fisheye imagery. On a frozen 200-frame WEPDTOF sample, RAPiD reached 54.12% clean recall at IoU 0.30 against 18.61% for YOLO11n at 1024 pixels (paired gain 35.51 percentage points, 95% interval 27.38 to 44.01), but the interval for RAPiD recall spans 50% and possible training-footage overlap has not been ruled out. Within the 172-frame circle-covered subset, RAPiD recall fell from 83.16% in the inner radial band to 41.69% in the outer band; these differences are descriptive, and scene composition, person size, pose and occlusion may vary with position. In a separate benchmark of ten fixed image-quality changes on the same frames, YOLO11n recall at IoU 0.30 changed by −1.77 to +2.09 percentage points; of the ten pointwise intervals, which carry no multiplicity adjustment, 2 lay wholly below zero, 1 wholly above and 7 included zero. In a study pre-registered via timestamped git commits after an exploratory pilot, before the confirmatory run (not an external registry), the same COCO val2017 person was rendered at the edge of a synthetic fisheye and shrunk at its center to the edge size, then attacked with white-box PGD on YOLO11n; across 772 eligible people the median paired AUC difference (edge − center_shrunk) was −0.0092 (95% CI [−0.0115, −0.0052]), and the pre-registered rule concluded that distortion adds vulnerability. That effect is small, the distortion is synthetic, and the study covers one detector and a white-box digital attack, with no test on real fisheye cameras.

**Sharing edition.** Completed WEPDTOF studies excerpted from the archived research report. The original report and earlier experimental sections are retained in the research archive.

## Real overhead fisheye evaluation

**Research question.** Does a fisheye-specific detector improve clean-image person detection on a fixed WEPDTOF sample, and how does recall vary with radial position? The study compares RAPiD at 1024 pixels with YOLO11n at 1024 and 640 pixels on the same 200 ordered frames from 14 scenes and 16 clips [1]. Sampling used seed 0, balanced scene and clip quotas, and one random frame per temporal stratum, independent of detections. RAPiD predicts rotated boxes. Its locally verified checkpoint is `pL1_MWHB1024_Mar11_4000.ckpt` from release v0.1, evaluated on CPU using upstream revision `3e55294e0e419166bf152a15271c6b2fbd75b5cd` [2]. See the [frozen comparison protocol](../docs/METHODOLOGY.md) for the checkpoint and manifest hashes.

**Evaluation.** The shared scorer uses clipped upright enclosing boxes, the frozen ROI rules, confidence-ordered one-to-one matching and a 300-detection cap applied before ROI exclusion. Precision and recall use confidence 0.25. The 101-point AP uses a score floor of 0.001. The intervals in brackets are percentile 95% intervals from 1,000 clip bootstrap resamples. The two columns of thresholded counts refer to matched true positives and unmatched false positives.

*Table 1. Clean detector comparison on the full frozen sample.*

| Model | IoU | Eligible GT | TP | FP | Recall (%) | Precision (%) | AP (%) |
|---|---:|---:|---:|---:|---:|---:|---:|
| RAPiD 1024 | 0.3 | 1918 | 1038 | 68 | 54.12 [44.43, 65.55] | 93.85 [88.63, 98.36] | 76.66 [68.69, 83.01] |
| YOLO11n 1024 | 0.3 | 1918 | 357 | 45 | 18.61 [11.79, 26.91] | 88.81 [78.83, 96.46] | 44.30 [37.29, 52.79] |
| YOLO11n 640 | 0.3 | 1918 | 216 | 22 | 11.26 [6.00, 17.78] | 90.76 [85.03, 95.31] | 37.63 [28.43, 45.41] |
| RAPiD 1024 | 0.5 | 1918 | 989 | 117 | 51.56 [42.13, 62.83] | 89.42 [84.86, 93.77] | 67.47 [60.09, 74.15] |
| YOLO11n 1024 | 0.5 | 1918 | 290 | 112 | 15.12 [9.67, 22.65] | 72.14 [63.66, 80.94] | 29.23 [24.05, 36.54] |
| YOLO11n 640 | 0.5 | 1918 | 182 | 56 | 9.49 [5.05, 15.16] | 76.47 [67.04, 85.35] | 24.15 [18.42, 29.68] |

**Main result.** At IoU 0.30, RAPiD recall exceeded YOLO11n 1024 by 35.51 percentage points (paired 95% interval 27.38 to 44.01). RAPiD met the frozen 50% point-estimate rule (mechanical decision **ACCEPT**). The interval for RAPiD recall spans 50%, so the study does not establish recall above that threshold on unseen clips. The clean logs record 0 failures and 842.08 seconds of summed frame processing, excluding model setup and aggregation.

**Radial position.** On the 172 frames with fixed fisheye circle estimates, RAPiD recall at IoU 0.30 decreased from the inner to the outer band. These are descriptive group differences. Scene composition, person size, pose, and occlusion may vary with position.

*Table 2. RAPiD recall at IoU 0.30 within the circle-covered subset.*

| Radial band | Eligible GT | TP | Recall (%) |
|---|---:|---:|---:|
| Inner ([0,0.33)) | 95 | 79 | 83.16 [59.08, 96.97] |
| Middle ([0.33,0.66)) | 808 | 557 | 68.94 [57.94, 76.43] |
| Outer ([0.66,1]) | 854 | 356 | 41.69 [30.43, 59.14] |

![Clean recall with clip bootstrap intervals by model and radial band](figures/fig_rapid_clean_recall.svg)

*Figure 1. Recall at confidence 0.25 and IoU 0.30. Points are pooled estimates and bars are 95% clip bootstrap intervals. Panel A uses all 200 frames. Panel B uses the 172-frame radial subset.*

**Scope and limitations.** The results cover one frozen sample, one RAPiD checkpoint and CPU inference. Possible training or source-footage overlap has not been ruled out. The comparison is distinct from the published WEPDTOF benchmark. The researcher approved the non-adaptive robustness design on 29 November 2026. Real-data readiness, pilot and full robustness evaluation remain pending because checkpoint usage terms for the exact asset could not be verified. White-box PGD remains a separate unresolved question. The clean comparison establishes no robustness outcome.

**Reproducibility.** See the [availability and reproduction notes](../docs/DATA_AVAILABILITY.md).

## Clean-study discussion

The COCO study shows why detection confidence alone cannot account for missed people. The completed WEPDTOF comparison shows higher pooled clean recall for RAPiD than for YOLO11n on the same archived sample. The radial differences show where recall varied in this dataset. The models differ in training data, architecture and box representation, so this comparison cannot isolate the contribution of rotation-aware prediction.

**Ethics and licensing.** WEPDTOF contains people recorded in overhead views. The published dataset terms limit use to non-commercial research, with attribution. This report reproduces aggregate data only. The exact RAPiD checkpoint terms remain unresolved. See the [approval record](../docs/METHODOLOGY.md) for the evidence and execution decision.

**Future work.** The next section reports the separate YOLO11n image-quality benchmark on the same frames. Its outcomes apply to that detector and protocol. Fit-for-purpose validation on independent cameras and source footage is also needed. The approved RAPiD image-quality study awaits the checkpoint usage terms, and RAPiD white-box PGD remains unresolved.

## Separate YOLO11n image-quality benchmark

**Objective and provenance.** Test whether fixed changes in image quality alter the performance of the frozen COCO-pretrained YOLO11n Detect checkpoint on real overhead fisheye footage. The working hypothesis concerns loss of spatial detail under blur. The existing 1024-pixel rectangular CPU pipeline used unchanged weights with SHA-256 `0ebbc80d4a7680d14987a577cd21342b65ecfd94632bd9a8da63ae6417644ee1` and eight CPU threads. The [protocol v1](../docs/METHODOLOGY.md) binds the ordered 200-frame WEPDTOF sample, the 172-frame radial subset, all eleven conditions and the transform seed.

**Method.** Compare each modified condition with the paired archived clean YOLO11n predictions after validating the fresh identity controls. Use the frozen upright matching and ROI rules, confidence 0.25 for pooled recall and precision, and 101-point AP with the frozen score floor. The primary endpoint is recall change at IoU 0.30. Intervals use 1,000 shared clip bootstrap draws. These are pointwise intervals without multiplicity adjustment. Scene, clip and radial summaries are exploratory. Relative change is undefined at a zero clean denominator.

**Completion.** The first-frame readiness check and both independent 16-frame pilot passes met their acceptance criteria. The full run accepted 2,200 of 2,200 pairs, with 0 failed and 0 skipped. All 200 identity controls matched the archived predictions within the frozen tolerances. A verification resume accepted all 2,200 packets without changing them. The clean reference at IoU 0.30 matched 357 of 1,918 eligible ground-truth annotations.

*Table 3. Pooled YOLO11n performance by condition. The clean reference uses the same 200 frames.*

| Condition | Recall 0.30 (%) | Precision 0.30 (%) | AP30 (%) | Recall 0.50 (%) | Precision 0.50 (%) | AP50 (%) |
|---|---:|---:|---:|---:|---:|---:|
| Archived clean | 18.61 | 88.81 | 44.30 | 15.12 | 72.14 | 29.23 |
| Gaussian noise SD 2 | 18.61 | 91.07 | 44.59 | 15.22 | 74.49 | 29.32 |
| Gaussian noise SD 8 | 18.04 | 91.05 | 43.56 | 14.70 | 74.21 | 29.24 |
| Gaussian blur sigma 1 | 19.76 | 86.73 | 43.73 | 15.75 | 69.11 | 28.35 |
| Gaussian blur sigma 2 | 18.72 | 82.34 | 39.57 | 14.65 | 64.45 | 25.44 |
| Brightness x0.8 | 18.93 | 89.19 | 44.52 | 15.48 | 72.97 | 29.26 |
| Brightness x1.2 | 18.77 | 88.02 | 43.91 | 14.96 | 70.17 | 29.04 |
| Contrast x0.8 | 17.73 | 90.67 | 42.74 | 14.34 | 73.33 | 28.59 |
| Contrast x1.2 | 20.70 | 87.44 | 46.04 | 16.53 | 69.82 | 30.53 |
| JPEG quality 90 | 18.77 | 88.24 | 43.88 | 15.12 | 71.08 | 28.63 |
| JPEG quality 50 | 16.84 | 89.23 | 41.94 | 13.71 | 72.65 | 27.77 |

*Table 4. Primary paired recall comparisons at IoU 0.30. Counts use confidence 0.25. Recall divides TP by 1,918 eligible annotations. Precision divides TP by TP + FP. Intervals and absolute changes are in percentage points (pp).*

| Condition | TP | FP | Recall change (pp) | Paired 95% interval (pp) | Relative change (%) |
|---|---:|---:|---:|---:|---:|
| Gaussian noise SD 2 | 357 | 35 | 0.00 | [-0.51, +0.51] | 0.00 |
| Gaussian noise SD 8 | 346 | 34 | -0.57 | [-2.09, +0.77] | -3.08 |
| Gaussian blur sigma 1 | 379 | 58 | +1.15 | [-1.04, +3.44] | +6.16 |
| Gaussian blur sigma 2 | 359 | 77 | +0.10 | [-4.19, +3.89] | +0.56 |
| Brightness x0.8 | 363 | 44 | +0.31 | [-0.67, +1.44] | +1.68 |
| Brightness x1.2 | 360 | 49 | +0.16 | [-0.52, +0.90] | +0.84 |
| Contrast x0.8 | 340 | 35 | -0.89 | [-1.88, -0.32] | -4.76 |
| Contrast x1.2 | 397 | 57 | +2.09 | [+0.77, +3.68] | +11.20 |
| JPEG quality 90 | 360 | 48 | +0.16 | [-0.50, +0.79] | +0.84 |
| JPEG quality 50 | 323 | 39 | -1.77 | [-3.96, -0.21] | -9.52 |

![Paired recall and precision changes at IoU 0.30](figures/fig_yolo11n_image_quality.svg)

*Figure 2. Modified minus archived clean at IoU 0.30 and confidence 0.25. Markers show pooled differences. Horizontal lines show pointwise 95% paired clip intervals. Axes are labeled separately to preserve readability.*

**Discussion.** At blur sigma 1 and 2, paired recall changed by +1.15 and +0.10 percentage points, while AP30 changed by -0.58 and -4.73 points. This separates thresholded detection from performance across confidence levels. Of the 10 primary pointwise intervals, 2 were wholly below zero, 1 wholly above zero and 7 included zero. The magnitudes describe these fixed transformations. The blur intervals allow both gains and losses in recall. Sixteen clips from 14 scenes provide limited independent information, particularly where clips share a scene. Relative changes are sensitive to the low clean recall. The findings concern one checkpoint, upright geometry and this sample. RAPiD robustness remains unmeasured, and white-box PGD remains a separate unresolved question.

**Resource use and reproduction.** The validated invocation took 16.86 minutes wall time and 59.16 process CPU minutes. Processing used 12.72 minutes wall time, peak working set was 732.8 MiB, and local run artifacts occupied 74.91 MiB. The archive-only build uses the tracked [aggregate JSON](data/yolo11n_v1.json) and regenerates the [metrics CSV](data/yolo11n_v1_metrics.csv), [paired CSV](data/yolo11n_v1_comparisons.csv) and figure. See the [README](../README.md) for the repository scope and aggregate verification options.

**Research scope.** Individual offline non-commercial evaluation used the documented AGPL-3.0 YOLO11n asset and attributed WEPDTOF research data. The report and aggregate exports contain no images or individual predictions. A future study should use independent sites and pre-register additional conditions before evaluation.

## Synthetic fisheye position and adversarial vulnerability (pre-registered via timestamped git commits)

**Question and design.** Does fisheye distortion add adversarial vulnerability beyond a person's smaller apparent size? The same COCO val2017 person was rendered at the fisheye center, at the edge, and shrunk at the center to the edge box size and shape, then attacked with white-box PGD on YOLO11n. An exploratory pilot (95 people, CPU) preceded a confirmatory run on targets 101–952 (772 eligible) on a Kaggle Tesla T4 in a frozen deterministic environment. The confirmatory design was pre-registered via timestamped git commits after the pilot, before the confirmatory run; this is not an external registry.

**Result and scope.** The pre-registered rule concluded **"distortion adds vulnerability"**. The primary median paired AUC difference (edge − center_shrunk) was −0.0092 (95% CI [−0.0115, −0.0052]; Holm-corrected Wilcoxon p 5.53e-11), and the confidence-adjusted regression intercept had a 95% CI of [−0.0247, −0.0082]. The effect is small. The distortion is synthetic, and the study covers one detector and a white-box digital attack; it has not yet been tested on real fisheye cameras. See the [confirmatory results](https://github.com/Ashwin-Projects/yolo-reliability-shift-attacks/blob/rapid-comparison-protocol/docs/CONFIRMATORY_RESULTS.md) and the [pre-registered design](https://github.com/Ashwin-Projects/yolo-reliability-shift-attacks/blob/rapid-comparison-protocol/docs/CONFIRMATORY_DESIGN.md).


## References

[1] Tezcan, Duan, Cokbas, Ishwar and Konrad. [WEPDTOF: A Dataset and Benchmark Algorithms for In-the-Wild People Detection and Tracking from Overhead Fisheye Cameras](https://openaccess.thecvf.com/content/WACV2022/html/Tezcan_WEPDTOF_A_Dataset_and_Benchmark_Algorithms_for_In-the-Wild_People_Detection_WACV_2022_paper.html). WACV, 2022.

[2] Duan et al. RAPiD: Rotation-Aware People Detection in Overhead Fisheye Images. CVPR Workshops, 2020.
