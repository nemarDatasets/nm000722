[![DOI](https://img.shields.io/badge/DOI-10.82901%2Fnemar.nm000722-blue)](https://doi.org/10.82901/nemar.nm000722)

# DT_Data: fNIRS cognitive-motor dual-task dataset (OU, 2023)

This BIDS-NIRS conversion contains 240 raw continuous-wave fNIRS recordings from 40 young adults. Each participant contributed a resting recording and five task recordings. The recordings total 11.923 hours.

## Source

Zitong OU (2023). *DT_Data*, Figshare, version 1. https://doi.org/10.6084/m9.figshare.24566443.v1

The [DataCite record for this release](https://api.datacite.org/dois/10.6084/m9.figshare.24566443.v1) lists CC-BY-4.0, which also applies to this conversion. See LICENSE for the terms. Please cite the dataset and the associated paper, https://doi.org/10.1111/ejn.16333.

All 240 Homer recordings in the source archive were converted to SNIRF. The current tree omits the original ZIP, the behavioural workbook and operating system files. Auxiliary channels and processed haemoglobin estimates from the Homer files were excluded. The raw intensity samples were neither filtered nor resampled.

## Participants and privacy

The only column in `participants.tsv` is `participant_id`. Each identifier consists of the BIDS prefix `sub-` and the study code shared across that participant’s six recordings. The converter has a general rule for replacing names, initials or dates in source labels. None of the 40 study codes required replacement. The SNIRF headers mark the measurement date and time as unknown.

Earlier revisions included a two-column table, first among the conversion notes and later under `sourcedata/`. Both columns repeated the same 40 study codes without the BIDS prefix. The table contained no filenames, names, initials, dates or additional identifiers. It remains in Git history. The current tree omits the table. The converter reads the Homer filenames from the original archive and checks for six tasks per participant. The study codes and task labels come from those filenames.

The quality statistics are in `code/qc/`.

## Ethics

The Participants section of the paper states, “Ethical clearance was obtained from the Guangdong Provincial People's Hospital. All participants signed the informed consent.”

## Acquisition and channel counts

The paper identifies the instrument as a BS-3000 from Wuhan Znion Technology Co. Acquisition and deposited sampling rates are both 11 Hz. The 23 sources and 15 detectors form 49 measured pairs. Each pair has two wavelengths, yielding 98 intensity channels per recording. All 240 SNIRF probe tables and channel tables specify 730 and 850 nm. The paper reports 760 and 850 nm. The conversion retains the file values. The optode tables give two-dimensional layout coordinates with z unavailable.

In total 69 of the 23,520 channel rows are marked `bad` in the channel tables. The signals are unchanged.

In 61 of them, in 43 recordings of 12 participants, the light is below 1 % of the typical light of the recording for at least half of the time, and two tests find no heartbeat. Most are `S9_D4`, `S10_D7` and `S6_D4`. Another 16 rows are as dark but stay `good`: 12 show a heartbeat in one of the tests, and 4 lie in recordings where it cannot be tested reliably.

The other eight, all at 850 nm, are flat. Four hold no signal: `S12_D9` in `sub-DT04` (resting), and `S12_D8`, `S12_D9` and `S18_D9` in `sub-DT21` (counting3). Four are partly flat: `S11_D6` in `sub-DT04` (resting), and `S15_D12` in `sub-DT21` (2back, counting3 and walking).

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

Conversion scripts are in `code/conversion/`, optional processing scripts in `code/processing/` and quality checks in `code/qc/`. To repeat the conversion, use a separate working copy and supply the original Figshare files in the input directory specified by `code/conversion/run.sh`. The automated quality report is in `derivatives/neuralreport/report.html`.
