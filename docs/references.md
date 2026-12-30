# Sources and attribution

* *Foreground Recovery in Volumetric Brain Segmentation: An Audit of a 3D U-Net Baseline*. Author-designated manuscript, sections II–IV, Figure 1 and Tables I–II. Publication status unverified. The original document is excluded.
* Author-held experiment records. Primary saved training summaries, history floats, checkpoint messages and evaluation displays. Later conversion evidence is separate from the manuscript review.
* M. Rahmouni-Hassani, M. Ouanan and B. Aksasse. *MaskTally: An Open-Source Python Toolkit for Segmentation Evaluation, Foreground Recovery and Mathematical Consistency Auditing*, v1.0.0. [Version DOI](https://doi.org/10.5281/zenodo.25801466). Used retrospectively through masktally.audit. The original run did not require this analysis.

[MaskTally 1.0.0 on PyPI](https://pypi.org/project/masktally/1.0.0/) supplies the observation, scenario and integer feasibility API. It checked six rounding and denominator scenarios. The separate fraction solver constructs witnesses and derives paired accuracy differences. Neither program estimated new model predictions.

Mateusz Buda, [Brain MRI segmentation](https://www.kaggle.com/datasets/mateuszbuda/lgg-mri-segmentation), listed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). This collection describes the source used for the later local comparison. The files came from a local archive. No source images, annotations or converted volumes are redistributed. The comparison does not identify the historical training files.
