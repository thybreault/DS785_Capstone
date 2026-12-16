# Use of AI tools

DS 785 requires that all use of AI to write, revise or edit code be documented.
This file is that record for the Data Collection, Cleaning and Preprocessing stage
(notebooks 1-6 and `src/`).

## Tool: 

- **Claude Code**, an AI assistant, which runs in the terminal.

  - Help reword and check grammar of the explainations and analysis that I wrote in the notebooks.
  - Suggested ways to make parts of the code simpler and more efficient (these changes are noted in comments in the code cells).

## How I checked the AI's work

- For rewording, I checked that rewording didn't change any technical meaning, numbers or column names in the notebooks. I also compared each suggestion with my original text and rejected changes that made it less accurate or harder to follow.

- After each code change, I re-ran the notebook and confirmed the output was the same as before (same row counts, columns and totals).
- I made sure I understood each suggested change before keeping it, and asked for explainations of any functions I didn't know.

## Where AI-assisted code is

- Claude suggested saving the cleaned and final datasets as Parquet files instead of CSV, because Parquet loads fast the next time I continue the work and keeps each column's data type.
- Claude helped me optimize the code for iqr_outliers() function in utils.py
- Notebook 2
- Notebook 3
- Notebook 5
- Notebook 6
- Notebook 7
- Notebook 8
- Notebook 9
- Notebook 10
- utils.py