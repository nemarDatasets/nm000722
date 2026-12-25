# DT_Data: fNIRS cognitive-motor dual-task dataset (OU, 2023)

The original source files are not part of this NEMAR copy (they were removed on 2026-12-25); they remain available at https://doi.org/10.6084/m9.figshare.24566443.v1.

NEMAR BIDS release of a public fNIRS data release, converted to BIDS-NIRS (BIDS 1.10, SNIRF). Please cite the original release.

## Original description (repository metadata, shortened)

raw data of "Functional near-infrared spectroscopy evidence of cognitive-motor interference in different dual tasks"


## Citation and contact

OU, Zitong. "DT_Data". https://figshare.com/articles/dataset/DT_Data/24566443. This deposit is a BIDS-NIRS conversion of that release.

## Source

- Repository: figshare (figshare:24566443)
- Dataset DOI: https://doi.org/10.6084/m9.figshare.24566443.v1
- URL: https://figshare.com/articles/dataset/DT_Data/24566443
- Creators (repository metadata): OU, Zitong
- Publication year: 2023
- Licence stated by the source: CC-BY-4.0 (https://creativecommons.org/licenses/by/4.0/legalcode)
- Associated paper: doi:10.1111/ejn.16333 [dataset config (reviewed)]


## Licence and ethics status (2026-12-02)

- Licence recorded for this deposit: CC-BY-4.0, matching the open licence stated by the source repository.
- Ethics approvals recorded in dataset_description.json: Ethical clearance obtained from the Guangdong Provincial People's Hospital.


## At a glance

- 40 participant(s); 240 SNIRF recording(s); task(s): 2back, counting3, resting, walking, walkingand2back, walkingandcounting3; sampling 11.0 Hz (98 optical channels per recording at 11.0 Hz; see Conversion below).

## Contents of this copy

- Recordings converted: 240 of 240 selected (nirs files in the release); subjects: 40; total duration: 11.923 h.
- fNIRS recording files found by the census, by format: {'nirs': 240}. Only the nirs files were converted.
- Other files in the release, not converted (file type: count, from the census inventory): {'ds_store': 7, 'xlsx': 1}. They stay available from the source repository.
- Not converted (available from the source): the behavioural workbook (per-subject counting and 2-back answers and accuracy, walking distance and gait speed in single and dual tasks, dual-task interference scores); Homer aux channels and processed procResult in the .nirs files.
- Tasks (BIDS task labels): 2back, counting3, resting, walking, walkingand2back, walkingandcounting3.
- Wavelengths (census, nm): 730; 850.
- Signal type (census): Hb concentration (Homer procResult/dc); raw CW intensity (Homer .nirs d).
- BIDS channel types in the converted files (channel count over all runs): {'NIRSCWAMPLITUDE': 23520}. channels.tsv units are n/a unless the SNIRF file states a dataUnit.

## Participants

- participants.tsv lists the 40 converted subjects. No per-subject demographic table was found in the release, so only participant_id is given.

## Conversion

- Homer .nirs files (MATLAB) were written to SNIRF 1.1: raw intensity `d` -> dataTimeSeries (dataType 1), `t` -> time, SD.MeasList -> measurementList, SD.Lambda -> wavelengths, SD.SrcPos/DetPos -> probe positions when non-zero, `s` onsets -> stim groups (CondNames when present). Durations are not stored in Homer `s`, so events.tsv duration is n/a.
- Subject labels: plain source codes are kept; other source codes (names, initials, dates in folder names) are replaced by p###. All 40 subjects keep the study codes of the source release (DT01-DT40), so no source-to-BIDS mapping file is needed and none is included. Versions up to 1.0.14 carried such a file; it listed only these 40 codes, each mapped to itself, and held no names, initials or dates.
- No signal was filtered, resampled, cropped or rescaled. The conversion was checked by re-reading every output SNIRF and comparing samples, time vector and channel list with the source file (all equal), and by counting events independently in the source.
- 240 of 240 converted files open with mne.io.read_raw_snirf (MNE-Python).
- Notes from the readers: Homer .nirs MATLAB v5; aux channels in the source (.nirs aux) are not converted; procResult (processed output) in the source is not converted.

## Optode positions

- The source files store a flat 2-D probe layout (z = 0 or 2-D arrays only). optodes.tsv gives x, y of that layout with z n/a; these are layout coordinates, not anatomical positions.
- Census position class: (c) 2D layout only.

## Events

- 640 events over all runs, one events.tsv per run with events; trial_type is the stimulus name in the source file.
- Each task recording holds the block onset markers of the source Homer file (3 per task run, 1 in resting), labelled `condition_1` (161 markers) or `1` (479 markers) in `trial_type`; the source gives no meaning for these labels. `value` holds the stimulus amplitude stored in the source file; it is 1.0 for every marker and is not a condition code. Task labels come from the source file names: resting, walking, 2back, counting3 (serial subtraction by 3), walkingand2back and walkingandcounting3. Block durations are not stored in Homer files (n/a); see the paper.
- Condition labels found by the census: 1.

## Code and quality checks

- code/: the conversion code and inputs used for this copy, and the review and gate reports. Re-running code/conversion/run.sh needs the source release, which has to be downloaded first; the script shows where it is expected.
- code/processing/: one-command fNIRS processing (`python code/processing/fnirs_pipeline.py --config code/processing/config.py`), see code/processing/README.
- code/qc/: unit check OK; channel layout CONSISTENT, 14 outlier recordings.

## Paper and verification

- Repository record: OU, Zitong (first author) (2023). DT_Data. https://doi.org/10.6084/m9.figshare.24566443.v1
- Association with this dataset: own paper doi:10.1111/ejn.16333 (the deposit cites it in ReferencesAndLinks and HowToAcknowledge, and its participant count (40) equals the 40 participants of this deposit; checked against the paper's full text on 18 Nov 2026). Earlier check of the repository record alone: no-paper (data statement: figshare record 10.6084/m9.figshare.24566443.v1 'DT_Data' (no description); the EJN 2024 paper 10.1111/ejn.16333 (Ou et al.) has no fetched text ...; N: not stated in the record / deposit 40 sub-* folders, 240 snirf; task: not stated in the record / deposit TaskName resting, walking, 2back, counting3, walkingand2back, walkingandcounting3 (40 each); device: not stated in the record / deposit 11 Hz; 23 sources, 15 detectors, 49 pairs; 730/850; authors: OU, Zitong (figshare creator) / deposit Authors: OU, Zitong).
- Checked against this deposit at commit 590c22288d2d (match in code/paper_match/match.json; every fact with deposit value, paper value, verdict, quote and source/page in code/paper_match/MATCH.md).
- Agrees (0): none of the checked facts.
- Filled in from the repository record (0): no BIDS metadata field.
- Disagrees (0): nothing.

## Directory layout
- `dataset_description.json`, `README.md`, `CHANGES`, `LICENSE`, `participants.tsv`, `participants.json`: BIDS root metadata and official CC-BY-4.0 license text.
- `sub-DT01/`..`sub-DT40/nirs/`: 40 subject directories containing 240 continuous-wave SNIRF recordings (98 channels per recording at 11.0 Hz) with per-file `*_nirs.json`, `*_channels.tsv`, `*_events.tsv`, `*_optodes.tsv`, and `*_coordsystem.json`.
- `code/`: BIDS-NIRS conversion, QC, and paper-match scripts/reports.
- `derivatives/neuralreport/`: 4-file automated signal-quality report (`report.html`, `summary.json`, `dataset_description.json`, `README.md`).
