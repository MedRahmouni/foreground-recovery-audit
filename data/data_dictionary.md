# Aggregate fields

One row per completed epoch, numbered from one. The six named measurements are final four-decimal displays from the saved training output. Loss is binary cross-entropy, accuracy is voxel classification accuracy, and dice_coefficient_metric is continuous batch overlap. The val_ prefix marks reused validation. raw_ fields are companion history floats in the same order, checked at display precision. They supply Figure 1. An empty checkpoint_loss means no improvement message with a new loss. Saved losses have five decimals. Event retains the save decision or restoration. No epoch values were imputed.

Evaluation rows preserve four-place strings. Dice is an unweighted mean across volumes. Sensitivity is recall. All other fields pool grid sites. See the [protocol](../docs/methods.md). The configuration records array counts, split settings, tensor dimensions in depth-height-width order, optimizer, selection rule and scorer constants. No subject-level keys are included.
