# Methodology

The clean comparison uses the frozen 200-frame WEPDTOF sample from 16 clips and 14 scenes. Sampling was independent of detector outputs. The scorer uses confidence-ordered matching, a 300-detection cap and IoU 0.30 and 0.50. Thresholded metrics use confidence 0.25. AP uses a 101-point precision envelope with a score floor of 0.001.

The image-quality benchmark compares fixed blur, noise, brightness, contrast and compression conditions with an archived clean reference. Its identity checks, pilot repeat and full-run archive replay were verified in the original repository. Uncertainty uses 1,000 paired whole-clip bootstrap draws. Radial analysis covers the 172 circle-covered frames. Pointwise intervals leave multiplicity unadjusted.

The report describes the observed results and their limitations. [Sharing edition](../report/report.md)
