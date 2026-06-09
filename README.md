# DNA Sequence Analyzer

A lightweight Python toolkit designed for foundational bioinformatics sequence analysis. This tool provides automated utilities to process raw DNA sequences, simulate transcription, and evaluate key genomic metrics.

## Features
- **Nucleotide Quantification**: Counts individual frequencies of Adenine (A), Thymine (T), Guanine (G), and Cytosine (C).
- **RNA Transcription**: Simulates transcription by converting Thymine (T) to Uracil (U), assuming a coding/sense strand input.
- **GC Content Evaluation**: Calculates the overall GC percentage with built-in zero-length sequence exception handling to ensure pipeline stability.

## Implementation Details
The script utilizes Python's native string optimization methods for efficient processing. It features a defensive programming approach to handle mixed-case inputs and edge cases securely, ensuring it can be integrated into larger data pipelines.

## Usage
Ensure you have Python 3.x installed. Run the script directly from the terminal:

```bash
python sequence_analyzer.py# bioinformatics-toolkit
# bioinformatics-toolkit
