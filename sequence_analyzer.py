def analyze_dna(dna_sequence):
    # Normalize input sequence to uppercase to handle mixed-case data formats safely
    dna = dna_sequence.upper()
    
    # Compute individual nucleotide counts
    count_A = dna.count('A')
    count_T = dna.count('T')
    count_G = dna.count('G')
    count_C = dna.count('C')
    
    # Transcribe DNA to RNA (assuming the input is the coding/sense strand)
    rna = dna.replace('T', 'U')
    
    # Calculate GC content with a defensive check against empty strings to prevent ZeroDivisionError
    total_length = len(dna)
    if total_length == 0:
        gc_content = 0
    else:
        gc_content = ((count_G + count_C) / total_length) * 100
        
    # Display the final analysis metrics
    print("=== Bioinformatics Sequence Analysis ===")
    print(f"Input DNA Sequence: {dna}")
    print(f"Nucleotide Counts -> A: {count_A}, T: {count_T}, G: {count_G}, C: {count_C}")
    print(f"Transcribed RNA:  {rna}")
    print(f"GC Content:       {gc_content:.2f}%")

# Execution block for testing and modular reuse
if __name__ == "__main__":
    sample_dna = "ATGCEATGCEATGCTAGCTAGCTAG"
    analyze_dna(sample_dna)