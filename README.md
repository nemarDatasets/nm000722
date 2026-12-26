# DT_Data: fNIRS cognitive-motor dual-task dataset (OU, 2023)

This BIDS-NIRS conversion contains 240 raw continuous-wave fNIRS recordings from 40 young adults. Each participant completed six conditions. The recordings total 11.923 hours.

## Source

Zitong OU (2023). *DT_Data*, Figshare, version 1. https://doi.org/10.6084/m9.figshare.24566443.v1

The source and this conversion use CC-BY-4.0. See LICENSE for the terms. Please cite the dataset and the associated paper, https://doi.org/10.1111/ejn.16333.

All 240 Homer recordings in the source archive were converted to SNIRF. The current tree omits the original ZIP, the behavioural workbook and operating system files. Auxiliary channels and processed haemoglobin estimates from the Homer files were excluded. The raw intensity samples were neither filtered nor resampled.

## Participants and privacy

The participant table contains only participant_id. Each study code identifies one participant across all six tasks. The earlier two-column code list held the same 40 anonymous study codes in both columns, unchanged and without the BIDS prefix. It linked to no other identifier and contained no names, initials or dates. That list remains in Git history and is absent from the current tree. The SNIRF headers use the study codes and mark the measurement date and time as unknown.

## Ethics

The Participants section of the paper states, “Ethical clearance was obtained from the Guangdong Provincial People's Hospital. All participants signed the informed consent.”

## Acquisition and channel counts

The paper identifies the instrument as a BS-3000 from Wuhan Znion Technology Co. Acquisition and deposited sampling rates are both 11 Hz. The 23 sources and 15 detectors form 49 measured pairs. Each pair has two wavelengths, yielding 98 intensity channels per recording. All 240 SNIRF probe tables and channel tables specify 730 and 850 nm. The paper reports 760 and 850 nm. The conversion retains the file values. The optode tables give two-dimensional layout coordinates with z unavailable.

## Tasks and events

Each task label occurs in 40 recordings. The labels follow the source filenames.

| Label | Condition |
| --- | --- |
| resting | Rest |
| walking | Walking alone |
| 2back | Standing 2-back task |
| counting3 | Standing serial subtraction by three |
| walkingand2back | Walking with the 2-back task |
| walkingandcounting3 | Walking with serial subtraction by three |

The 240 event tables contain 640 onsets. The source labels in trial_type are `1` (479 markers) and `condition_1` (161 markers). The source does not define a separate meaning for these labels. The value column records stimulus amplitude, 1.0 throughout. Durations are unavailable in the source markers.

## Directory layout

Each participant's nirs directory contains six SNIRF files with recording sidecars, channel tables and event tables. One optode table and one coordinate system sidecar serve all six tasks per participant. The six task-level event dictionaries are at the dataset root.

Conversion scripts are in `code/conversion/`, optional processing scripts in `code/processing/` and quality checks in `code/qc/`. Repeating the conversion requires the original Figshare files. The automated quality report is in `derivatives/neuralreport/report.html`.
