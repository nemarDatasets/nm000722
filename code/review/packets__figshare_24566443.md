# Review packet: figshare_24566443

- cid: figshare:24566443 | family: homer_nirs | census format: nirs | device: unknown | licence: CC-BY-4.0 | census hours 11.92 | census participants 40
- BIDS tree: /voyager/ceph/groups/sdp190/bpinto/fnirs-bids-20261104/work/figshare_24566443/bids
- converter snapshot: /voyager/ceph/groups/sdp190/bpinto/fnirs-bids-20261104/code/911207ec88/scripts/fnirs_bids (commit 911207ec88)
- dataset config: /voyager/ceph/groups/sdp190/bpinto/fnirs-bids-20261104/code/911207ec88/scripts/fnirs_bids/configs/figshare_24566443.json

## Gate report
```json
{
 "id": "figshare_24566443",
 "validator": {
  "rc": 0,
  "errors": 0,
  "warnings": 5402,
  "codes": {
   "warning:SIDECAR_KEY_RECOMMENDED": 5040,
   "warning:JSON_KEY_RECOMMENDED": 361,
   "warning:TOO_FEW_AUTHORS": 1
  },
  "schema": "1.2.7",
  "validator": null
 },
 "roundtrip": {
  "n": 240,
  "ok": 240,
  "data_exact": 240,
  "n_times_ok": 240,
  "time_equal": 240,
  "mne_ok": 240
 },
 "events": {
  "expected": 640,
  "tsv": 640,
  "src_stim_rows": 640,
  "duplicate_rows": 0,
  "placeholder_rows": 0,
  "from_source_events_tsv": 0
 },
 "warnings": [],
 "privacy": {
  "n_files": 1051,
  "findings": 0,
  "kinds": {},
  "tokens_checked": 0
 },
 "files": 1051,
 "bytes": 438368735,
 "subjects": 40,
 "hours": 11.923,
 "verdict": "GATE_OK",
 "reasons": []
}
```
## Conversion report summary
- selected format nirs; formats seen {'nirs': 240, 'duplicates_by_fingerprint': 0, 'added_from_listing': 0, 'listing_copies': 0}; selected 240; ok 240; fail 0; subjects 40 (census measured 40); hours 11.923; subject rules {'auto:stem_token': 240}
- errors: 0
- first and last recordings (of 240):
  - {"bids": "sub-DT01/nirs/sub-DT01_task-counting3_nirs.snirf", "n_times_src": 1944, "n_times_out": 1944, "n_ch_src": 98, "data_exact": true, "time_equal": true, "events_src": 3, "events_tsv": 3, "events_from": "reader_stim", "fs": 11.0, "duration_s": 176.727, "pos_dim": 2, "mne_ok": true, "notes": ["Homer .nirs MATLAB v5", "aux channels in the source (.nirs aux) are not converted", "procResult (processed output) in the source is not converted"], "types": {"NIRSCWAMPLITUDE": 98}}
  - {"bids": "sub-DT02/nirs/sub-DT02_task-counting3_nirs.snirf", "n_times_src": 1940, "n_times_out": 1940, "n_ch_src": 98, "data_exact": true, "time_equal": true, "events_src": 3, "events_tsv": 3, "events_from": "reader_stim", "fs": 11.0, "duration_s": 176.364, "pos_dim": 2, "mne_ok": true, "notes": ["Homer .nirs MATLAB v5", "aux channels in the source (.nirs aux) are not converted", "procResult (processed output) in the source is not converted"], "types": {"NIRSCWAMPLITUDE": 98}}
  - {"bids": "sub-DT03/nirs/sub-DT03_task-counting3_nirs.snirf", "n_times_src": 1936, "n_times_out": 1936, "n_ch_src": 98, "data_exact": true, "time_equal": true, "events_src": 3, "events_tsv": 3, "events_from": "reader_stim", "fs": 11.0, "duration_s": 176.0, "pos_dim": 2, "mne_ok": true, "notes": ["Homer .nirs MATLAB v5", "aux channels in the source (.nirs aux) are not converted", "procResult (processed output) in the source is not converted"], "types": {"NIRSCWAMPLITUDE": 98}}
  - {"bids": "sub-DT39/nirs/sub-DT39_task-walking_nirs.snirf", "n_times_src": 1936, "n_times_out": 1936, "n_ch_src": 98, "data_exact": true, "time_equal": true, "events_src": 3, "events_tsv": 3, "events_from": "reader_stim", "fs": 11.0, "duration_s": 176.0, "pos_dim": 2, "mne_ok": true, "notes": ["Homer .nirs MATLAB v5", "aux channels in the source (.nirs aux) are not converted", "procResult (processed output) in the source is not converted"], "types": {"NIRSCWAMPLITUDE": 98}}
  - {"bids": "sub-DT40/nirs/sub-DT40_task-walking_nirs.snirf", "n_times_src": 1941, "n_times_out": 1941, "n_ch_src": 98, "data_exact": true, "time_equal": true, "events_src": 3, "events_tsv": 3, "events_from": "reader_stim", "fs": 11.0, "duration_s": 176.455, "pos_dim": 2, "mne_ok": true, "notes": ["Homer .nirs MATLAB v5", "aux channels in the source (.nirs aux) are not converted", "procResult (processed output) in the source is not converted"], "types": {"NIRSCWAMPLITUDE": 98}}
- aggregates over recordings: {'data_exact': 240, 'time_equal': 240, 'mne_ok': 240, 'optodes_differ_from_first_run': 0, 'pos_dim_2': 240, 'events_from_reader_stim': 240}

## Tree (top level + first subject; tree total 1051 files)
- README
- code
- dataset_description.json
- participants.json
- participants.tsv
- sub-DT01
- sub-DT02
- sub-DT03
- sub-DT04
- sub-DT05
- sub-DT06
- sub-DT07
- sub-DT08
- sub-DT09
- sub-DT10
- sub-DT11
- sub-DT12
- sub-DT13
- sub-DT14
- sub-DT15
- sub-DT16
- sub-DT17
- sub-DT18
- sub-DT19
- sub-DT20

## dataset_description.json
```
{
  "Name": "DT_Data (fNIRS)",
  "BIDSVersion": "1.10.0",
  "DatasetType": "raw",
  "License": "CC-BY-4.0",
  "Authors": [
    "OU, Zitong"
  ],
  "ReferencesAndLinks": [
    "https://doi.org/10.6084/m9.figshare.24566443.v1",
    "https://figshare.com/articles/dataset/DT_Data/24566443",
    "https://doi.org/10.1111/ejn.16333"
  ],
  "GeneratedBy": [
    {
      "Name": "fnirs_bids converter (ieeg-discovery-agent, scripts/fnirs_bids)",
      "Version": "911207ec88",
      "CodeURL": "https://github.com/bruAristimunha/ieeg-discovery-agent/tree/fnirs-bids/scripts/fnirs_bids",
      "Description": "Conversion of the public release to BIDS-NIRS for a private NEMAR copy"
    }
  ],
  "SourceDatasets": [
    {
      "DOI": "doi:10.6084/m9.figshare.24566443.v1",
      "URL": "https://figshare.com/articles/dataset/DT_Data/24566443"
    }
  ],
  "HowToAcknowledge": "Please cite the original data release and the associated paper (doi:10.1111/ejn.16333)."
}

```
## participants.tsv
```
participant_id
sub-DT01
sub-DT02
sub-DT03
sub-DT04
sub-DT05
sub-DT06
sub-DT07
sub-DT08
sub-DT09
sub-DT10
sub-DT11
sub-DT12
sub-DT13
sub-DT14
sub-DT15
sub-DT16
sub-DT17
sub-DT18
sub-DT19
sub-DT20
sub-DT21
sub-DT22
sub-DT23
sub-DT24
sub-DT25
sub-DT26
sub-DT27
sub-DT28
sub-DT29
sub-DT30
sub-DT31
sub-DT32
sub-DT33
sub-DT34
sub-DT35
sub-DT36
sub-DT37
sub-DT38
sub-DT39
sub-DT40

```
## participants.json
```
{
  "participant_id": {
    "Description": "BIDS subject label (source code kept when it is a plain code; otherwise replaced by p### to avoid identifying names)"
  }
}

```
## README
```
# DT_Data (fNIRS)

Private NEMAR copy of a public fNIRS data release, converted to BIDS-NIRS (BIDS 1.10, SNIRF). It is not for publication by this deposit; please obtain and cite the original release.

## Original description (repository metadata, shortened)

raw data of "Functional near-infrared spectroscopy evidence of cognitive-motor interference in different dual

## Source

- Repository: figshare (figshare:24566443)
- Dataset DOI: https://doi.org/10.6084/m9.figshare.24566443.v1
- URL: https://figshare.com/articles/dataset/DT_Data/24566443
- Creators (repository metadata): OU, Zitong
- Publication year: 2023
- Licence stated by the source: CC-BY-4.0 (https://creativecommons.org/licenses/by/4.0/legalcode)
- Associated paper: doi:10.1111/ejn.16333 [dataset config (reviewed)]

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
- Subject labels: plain source codes are kept; other source codes (names, initials, dates in folder names) are replaced by p###. The source-file -> BIDS mapping is kept by the depositor and not included.
- No signal was filtered, resampled, cropped or rescaled. The conversion was checked by re-reading every output SNIRF and comparing samples, time vector and channel list with the source file (all equal), and by counting events independently in the source.
- 240 of 240 converted files open with mne.io.read_raw_snirf (MNE-Python).
- Original files are not included under sourcedata/ in this copy (they keep acquisition dates and source folder names that this copy removes); they remain available from the source repository.
- Notes from the readers: Homer .nirs MATLAB v5; aux channels in the source (.nirs aux) are not converted; procResult (processed output) in the source is not converted.

## Optode positions

- The source files store a flat 2-D probe layout (z = 0 or 2-D arrays only). optodes.tsv gives x, y of that layout with z n/a; these are layout coordinates, not anatomical positions.
- Census position class: (c) 2D layout only.

## Events

- 640 events over all runs, one events.tsv per run with events; trial_type is the stimulus name in the source file.
- Each task recording holds the block onset markers of the source Homer file (3 per task run, 1 in resting), named condition_1 (Homer stimulus column; no condition names in the files). Task labels come from the source file names: resting, walking, 2back, counting3 (serial subtraction by 3), walkingand2back and walkingandcounting3. Block durations are not stored in Homer files (n/a); see the paper.
- Condition labels found by the census: 1.


```
## sample sub-DT01/nirs/sub-DT01_task-2back_nirs.json
```
{
  "TaskName": "2back",
  "SamplingFrequency": 11.0,
  "NIRSChannelCount": 98,
  "NIRSSourceOptodeCount": 23,
  "NIRSDetectorOptodeCount": 15,
  "RecordingDuration": 176.455,
  "RecordingType": "continuous"
}

```
## sample sub-DT01/nirs/sub-DT01_task-2back_channels.tsv
```
name	type	source	detector	wavelength_nominal	units	status
S1_D1 730	NIRSCWAMPLITUDE	S1	D1	730.0	n/a	good
S1_D2 730	NIRSCWAMPLITUDE	S1	D2	730.0	n/a	good
S2_D1 730	NIRSCWAMPLITUDE	S2	D1	730.0	n/a	good
S2_D3 730	NIRSCWAMPLITUDE	S2	D3	730.0	n/a	good
S3_D1 730	NIRSCWAMPLITUDE	S3	D1	730.0	n/a	good
S3_D2 730	NIRSCWAMPLITUDE	S3	D2	730.0	n/a	good
S3_D3 730	NIRSCWAMPLITUDE	S3	D3	730.0	n/a	good
S3_D4 730	NIRSCWAMPLITUDE	S3	D4	730.0	n/a	good
S4_D2 730	NIRSCWAMPLITUDE	S4	D2	730.0	n/a	good
S4_D4 730	NIRSCWAMPLITUDE	S4	D4	730.0	n/a	good
S5_D5 730	NIRSCWAMPLITUDE	S5	D5	730.0	n/a	good
S5_D6 730	NIRSCWAMPLITUDE	S5	D6	730.0	n/a	good
S6_D3 730	NIRSCWAMPLITUDE	S6	D3	730.0	n/a	good
S6_D4 730	NIRSCWAMPLITUDE	S6	D4	730.0	n/a	good
S7_D4 730	NIRSCWAMPLITUDE	S7	D4	730.0	n/a	good
S8_D3 730	NIRSCWAMPLITUDE	S8	D3	730.0	n/a	good
S9_D4 730	NIRSCWAMPLITUDE	S9	D4	730.0	n/a	good
S10_D5 730	NIRSCWAMPLITUDE	S10	D5	730.0	n/a	good
S10_D6 730	NIRSCWAMPLITUDE	S10	D6	730.0	n/a	good
S10_D7 730	NIRSCWAMPLITUDE	S10	D7	730.0	n/a	good
S11_D6 730	NIRSCWAMPLITUDE	S11	D6	730.0	n/a	good
S11_D7 730	NIRSCWAMPLITUDE	S11	D7	730.0	n/a	good
S11_D8 730	NIRSCWAMPLITUDE	S11	D8	730.0	n/a	good
S12_D7 730	NIRSCWAMPLITUDE	S12	D7	730.0	n/a	good
S12_D8 730	NIRSCWAMPLITUDE	S12	D8	730.0	n/a	good
S12_D9 730	NIRSCWAMPLITUDE	S12	D9	730.0	n/a	good
S13_D10 730	NIRSCWAMPLITUDE	S13	D10	730.0	n/a	good
S14_D11 730	NIRSCWAMPLITUDE	S14	D11	730.0	n/a	good
S15_D8 730	NIRSCWAMPLITUDE	S15	D8	730.0	n/a	good
S15_D9 730	NIRSCWAMPLITUDE	S15	D9	730.0	n/a	good
S1
```
## sample sub-DT01/nirs/sub-DT01_task-2back_events.tsv
```
onset	duration	trial_type	value
10.09090909	n/a	condition_1	1.0
65.18181818	n/a	condition_1	1.0
120.3636364	n/a	condition_1	1.0

```
## sample sub-DT01/nirs/sub-DT01_optodes.tsv
```
name	type	x	y	z	template_x	template_y	template_z
S1	source	9.2	26.1	n/a	n/a	n/a	n/a
S2	source	12.2	31.3	n/a	n/a	n/a	n/a
S3	source	12.2	26.1	n/a	n/a	n/a	n/a
S4	source	12.2	20.9	n/a	n/a	n/a	n/a
S5	source	13.1	9.1	n/a	n/a	n/a	n/a
S6	source	15.2	26.1	n/a	n/a	n/a	n/a
S7	source	15.2	20.9	n/a	n/a	n/a	n/a
S8	source	16.7	28.7	n/a	n/a	n/a	n/a
S9	source	16.7	23.5	n/a	n/a	n/a	n/a
S10	source	16.1	12.1	n/a	n/a	n/a	n/a
S11	source	19.1	9.1	n/a	n/a	n/a	n/a
S12	source	22.1	12.1	n/a	n/a	n/a	n/a
S13	source	24.8	28.7	n/a	n/a	n/a	n/a
S14	source	24.8	23.5	n/a	n/a	n/a	n/a
S15	source	25.1	9.1	n/a	n/a	n/a	n/a
S16	source	26.3	26.1	n/a	n/a	n/a	n/a
S17	source	26.3	20.9	n/a	n/a	n/a	n/a
S18	source	28.1	12.1	n/a	n/a	n/a	n/a
S19	source	29.3	31.3	n/a	n/a	n/a	n/a
S20	source	29.3	26.1	n/a	n/a	n/a	n/a
S21	source	29.3	20.9	n/a	n/a	n/a	n/a
S22	source	31.1	9.1	n/a	n/a	n/a	n/a
S23	source	32.3	26.1	n/a	n/a	n/a	n/a
D1	detector	10.7	28.7	n/a	n/a	n/a	n/a
D2	detector	10.7	23.5	n/a	n/a	n/a	n/a
D3	detector	13.7	28.7	n/a	n/a	n/a	n/a
D4	detector	13.7	23.5	n/a	n/a	n/a	n/a
D5	detector	13.1	12.1	n/a	n/a	n/a	n/a
D6	detector	16.1	9.1	n/a	n/a	n/a	n/a
D7	detector	19.1	12.1	n/a	n/a	n/a	n/a
D8	detector	22.1	9.1	n/a	n/a	n/a	n/a
D9	detector	25.1	12.1	n/a	n/a	n/a	n/a
D10	detector	27.8	28.7	n/a	n/a	n/a	n/a
D11	detector	27.8	23.5	n/a	n/a	n/a	n/a
D12	detector	28.1	9.1	n/a	n/a	n/a	n/a
D13	detector	30.8	28.7	n/a	n/a	n/a	n/a
D14	detector	30.8	23.5	n/a	n/a	n/a	n/a
D15	detector	31.1	12.1	n/a	n/a	n/a	n/a

```
## sample sub-DT01/nirs/sub-DT01_coordsystem.json
```
{
  "NIRSCoordinateSystem": "Other",
  "NIRSCoordinateUnits": "n/a",
  "NIRSCoordinateSystemDescription": "Only a flat 2-D probe layout (x, y; z absent or 0) is stored in the source file; z is n/a. These are layout coordinates, not anatomical positions, so no unit is given."
}

```
