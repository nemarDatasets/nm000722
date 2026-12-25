# DT_Data: fNIRS cognitive-motor dual-task dataset (OU, 2023)

The original source files (sourcedata/) are not part of this NEMAR copy: they were removed on 2026-12-25. Statements below about sourcedata/ describe earlier versions.

NEMAR BIDS release of a public fNIRS data release, converted to BIDS-NIRS (BIDS 1.10, SNIRF). Please cite the original release.

## Original description (repository metadata, shortened)

raw data of "Functional near-infrared spectroscopy evidence of cognitive-motor interference in different dual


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
- Subject labels: plain source codes are kept; other source codes (names, initials, dates in folder names) are replaced by p###. The source-to-BIDS mapping is included as sourcedata/participant_codes.tsv; it has been verified to contain only the 40 anonymous study codes DT01-DT40 mapped identically to BIDS labels DT01-DT40, with no participant names, initials, or dates.
- No signal was filtered, resampled, cropped or rescaled. The conversion was checked by re-reading every output SNIRF and comparing samples, time vector and channel list with the source file (all equal), and by counting events independently in the source.
- 240 of 240 converted files open with mne.io.read_raw_snirf (MNE-Python).
- Notes from the readers: Homer .nirs MATLAB v5; aux channels in the source (.nirs aux) are not converted; procResult (processed output) in the source is not converted.

## Optode positions

- The source files store a flat 2-D probe layout (z = 0 or 2-D arrays only). optodes.tsv gives x, y of that layout with z n/a; these are layout coordinates, not anatomical positions.
- Census position class: (c) 2D layout only.

## Events

- 640 events over all runs, one events.tsv per run with events; trial_type is the stimulus name in the source file.
- Each task recording holds the block onset markers of the source Homer file (3 per task run, 1 in resting), named condition_1 (Homer stimulus column; no condition names in the files). Task labels come from the source file names: resting, walking, 2back, counting3 (serial subtraction by 3), walkingand2back and walkingandcounting3. Block durations are not stored in Homer files (n/a); see the paper.
- Condition labels found by the census: 1.

## Source data, code and quality checks (version 1.0.1)

- sourcedata/figshare_24566443/: provenance manifests (MANIFEST.tsv, EXCLUDED.tsv) only; the redundant 1.78 GB original archive fnirs.zip (which contained macOS .DS_Store/__MACOSX debris and exceeded scanner archive limits) is omitted from this release. All 240 recordings are preserved converted from upstream recordingsly in BIDS SNIRF under sub-*/nirs/, and the original archive remains available at https://doi.org/10.6084/m9.figshare.24566443.v1.
- code/: the conversion code and inputs used for this copy, run.sh to reproduce it from sourcedata/, review and gate reports.
- code/processing/: one-command fNIRS processing (`python code/processing/fnirs_pipeline.py --config code/processing/config.py`), see code/processing/README.
- code/qc/: unit check OK; channel layout CONSISTENT, 14 outlier recordings.

## Paper and verification

- Repository record: OU, Zitong (first author) (2023). DT_Data. https://doi.org/10.6084/m9.figshare.24566443.v1
- Association with this dataset: own paper doi:10.1111/ejn.16333 (the deposit cites it in ReferencesAndLinks and HowToAcknowledge, and its participant count (40) equals the 40 participants of this deposit; checked against the paper's full text on 18 Nov 2026). Earlier check of the repository record alone: no-paper (data statement: figshare record 10.6084/m9.figshare.24566443.v1 'DT_Data' (no description); the EJN 2024 paper 10.1111/ejn.16333 (Ou et al.) has no fetched text ...; N: not stated in the record / deposit 40 sub-* folders, 240 snirf; task: not stated in the record / deposit TaskName resting, walking, 2back, counting3, walkingand2back, walkingandcounting3 (40 each); device: not stated in the record / deposit 11 Hz; 23 sources, 15 detectors, 49 pairs; 730/850; authors: OU, Zitong (figshare creator) / deposit Authors: OU, Zitong).
- Checked against this deposit at commit 590c22288d2d (match in code/paper_match/match.json; every fact with deposit value, paper value, verdict, quote and source/page in code/paper_match/MATCH.md).
- Copy in this deposit: sourcedata/paper/10.6084_m9.figshare.24566443.v1.txt (CC-BY; see sourcedata/paper/LICENSE.txt).
- Agrees (0): none of the checked facts.
- Filled in from the repository record (0): no BIDS metadata field.
- Disagrees (0): nothing.

## Directory layout
- `dataset_description.json`, `README.md`, `CHANGES`, `LICENSE`, `participants.tsv`, `participants.json`: BIDS root metadata and official CC-BY-4.0 license text.
- `sub-DT01/`..`sub-DT40/nirs/`: 40 subject directories containing 240 continuous-wave SNIRF recordings (98 channels per recording at 11.0 Hz) with per-file `*_nirs.json`, `*_channels.tsv`, `*_events.tsv`, `*_optodes.tsv`, and `*_coordsystem.json`.
- `sourcedata/`: upstream Figshare provenance (`sourcedata/README`, `sourcedata/LICENCE-source.txt`), `sourcedata/participant_codes.tsv` (containing only anonymous identity codes `DT01`–`DT40` mapped identically to BIDS labels, with no names, initials, or dates), `sourcedata/paper/`, and `sourcedata/figshare_24566443/` (`MANIFEST.tsv`, `EXCLUDED.tsv`, `DT文章数据表.xlsx`).
- `code/`: BIDS-NIRS conversion, QC, and paper-match scripts/reports.
- `derivatives/neuralreport/`: 4-file automated signal-quality report (`report.html`, `summary.json`, `dataset_description.json`, `README.md`).
