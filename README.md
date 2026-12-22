# Person Detection Reliability Under Image Shift and Overhead Fisheye Distortion

Ashwin Lakshminarasimhan · VIT, India

Missed people produce no confidence score to inspect. This work asks how detector choice, position in a fisheye view and fixed image-quality changes affect person detection.

## Completed research

- Compared RAPiD and YOLO11n on a frozen 200-frame WEPDTOF sample using shared scoring and paired clip-level uncertainty.
- Measured radial recall on the 172 frames with estimated lens circles.
- Ran a separate YOLO11n benchmark with eleven fixed conditions and 2,200 completed frame-condition pairs, with zero failures and skips.

At IoU 0.30, RAPiD recall was **54.12%** and YOLO11n 1024 recall was **18.61%**. The paired gain was **35.51 percentage points** (95% interval 27.38–44.01). Both blur recall intervals included zero while AP30 declined at both tested blur levels. The intervals are pointwise and the results apply to the evaluated checkpoints and sample. RAPiD robustness and WEPDTOF white-box evaluation remain open.

### Synthetic fisheye position and adversarial vulnerability (pre-registered via timestamped git commits)

- **Question.** Does fisheye distortion add adversarial vulnerability beyond a person's smaller apparent size?
- **Design.** The same COCO val2017 person was rendered at the fisheye center, at the edge, and shrunk at the center to the edge box size and shape. White-box PGD was run on YOLO11n. A pilot (95 people, CPU) preceded the confirmatory run (targets 101–952, 772 eligible, Kaggle Tesla T4, deterministic settings in a frozen environment). The confirmatory design was pre-registered via timestamped git commits after the exploratory pilot, before the confirmatory run (not an external registry).
- **Result.** Under the pre-registered rule, **"distortion adds vulnerability"**. Primary AUC difference (edge − center_shrunk) **−0.0092**, 95% CI [−0.0115, −0.0052]; Holm-corrected p 5.53e-11; confidence-adjusted intercept 95% CI [−0.0247, −0.0082].
- **Scope.** The effect is small. Distortion is synthetic, with one detector and a white-box digital attack. It has not yet been tested on real fisheye cameras.
- [Full confirmatory results](https://github.com/Ashwin-Projects/yolo-reliability-shift-attacks/blob/rapid-comparison-protocol/docs/CONFIRMATORY_RESULTS.md) · [Pre-registered design](https://github.com/Ashwin-Projects/yolo-reliability-shift-attacks/blob/rapid-comparison-protocol/docs/CONFIRMATORY_DESIGN.md)

## Paper and results

- [Paper (in preparation): Does Fisheye Distortion Add Adversarial Vulnerability Beyond Smaller Apparent Size? (PDF)](paper/paper.pdf) · [Markdown](paper/paper.md) · [HTML](paper/paper.html)
- [Research report, sharing edition (PDF)](report/report.pdf) · [Markdown](report/report.md) · [HTML](report/report.html)
- [Clean comparison and radial recall](report/figures/fig_rapid_clean_recall.svg)
- [Paired image-quality effects](report/figures/fig_yolo11n_image_quality.svg)
- [Aggregate JSON](report/data/yolo11n_v1.json) · [Metrics CSV](report/data/yolo11n_v1_metrics.csv) · [Paired contrasts CSV](report/data/yolo11n_v1_comparisons.csv)

To rebuild the paper, run `pip install -r paper/requirements.txt` and then `python paper/build_paper.py`; Microsoft Edge or Chrome prints the PDF, and `--figure` also redraws the figure from the archive's `results_confirmatory/` results.

The benchmark uses confidence-ordered one-to-one matching, shared upright scoring and paired resampling of whole clips. The repository groups the report and aggregate exports under `report/` and methodology, availability and review records under `docs/`. [Methodology](docs/METHODOLOGY.md)

WEPDTOF contains footage of people. The review package uses aggregate findings and plots. Independent-camera generalization and possible training-footage overlap remain unresolved. Source code is in the public [research archive](https://github.com/Ashwin-Projects/yolo-reliability-shift-attacks). Exact packet-level inputs and checkpoints remain with their providers. The included exports support inspection of the reported results. [Availability, ethics and rights](docs/DATA_AVAILABILITY.md)

## Citation

Cite the paper: Ashwin Lakshminarasimhan, *Does Fisheye Distortion Add Adversarial Vulnerability Beyond Smaller Apparent Size? YOLO11n on Synthetic Fisheye Images*, 2026, in preparation, [paper/paper.pdf](paper/paper.pdf). The research report is a secondary reference: Ashwin Lakshminarasimhan, *Person Detection Reliability Under Image Shift and Overhead Fisheye Distortion*, research report, 2026. See the paper and report references for the dataset and model papers. [Citation metadata](CITATION.cff)
