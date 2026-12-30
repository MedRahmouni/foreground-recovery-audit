# Foreground Recovery in Volumetric Brain Segmentation: Archived Experimental Data, Mathematical Audits and Reproducibility Materials

**Dataset · Version 1.0.0**

Version 1.0.0 [![DOI 10.5281/zenodo.25810474](https://zenodo.org/badge/DOI/10.5281/zenodo.25810474.svg)](https://doi.org/10.5281/zenodo.25810474)  
All versions [![DOI 10.5281/zenodo.25810473](https://zenodo.org/badge/DOI/10.5281/zenodo.25810473.svg)](https://doi.org/10.5281/zenodo.25810473)

This experimental results dataset contains 17 archived training epochs with 102 verified measurements, aggregate segmentation evaluation metrics and experimental configuration records. The measurements cover loss, accuracy and soft Dice for training and validation at each epoch.

The retrospective analysis provides mathematical feasibility bounds, derived analytical tables and reproducible scientific figures. Supporting Python scripts and an executable notebook regenerate the analysis from the aggregate records.

No raw medical images, patient information, segmentation masks or model weights are distributed.

## Reproduce the analysis

```sh
python -m venv .venv
# Activate the environment as described in docs/reproduction.md
python -m pip install -r requirements.txt
python reproduce.py
python -m unittest discover -s tests
```

The lowest validation loss selected epoch 12. Validation soft Dice peaked four epochs later. Thresholding left no true-positive voxels under the recorded rounding and pooling assumptions. Pooled accuracy of 0.9970 still permits 0 to 10,108 false positives. Empty predictions remain possible.

![Training and validation loss and soft Dice over 17 epochs. Epoch 12 minimized validation loss and epoch 16 maximized validation soft Dice.](figures/figure1.png)

[Protocol and provenance](docs/methods.md) · [Exact bounds](docs/math.md) · [Run and verify](docs/reproduction.md) · [Notebook](notebooks/reproduce_results.ipynb) · [Metric displays](tables/II_metrics.csv)

The saved validation set also guided selection. These results cannot establish independent performance, patient identity or modality of the historical inputs. Attribution follows the [source record](docs/references.md).

## Cite the dataset

Rahmouni-Hassani, M., Ouanan, M., & Aksasse, B. (2026). *Foreground recovery in volumetric brain segmentation: Archived experimental data, mathematical audits and reproducibility materials* (Version 1.0.0) [Dataset]. Zenodo. https://doi.org/10.5281/zenodo.25810474

## Attribution

Mohammed Rahmouni-Hassani, Mohammed Ouanan and Brahim Aksasse  
Faculty of Sciences, Moulay Ismail University, Meknes, Morocco  
Corresponding author for the dataset — Mohammed Rahmouni-Hassani

[Citation formats](docs/citations.md) · [Machine-readable citation](CITATION.cff) · [License scope](LICENSE) · [Notices](NOTICE)

OpenAI Codex assisted with evidence extraction, local array comparisons, analysis and test code, mathematical checks, figure and table generation, documentation, metadata and packaging. The historical training run preceded this work. No model was trained or used for inference in this reconstruction.
