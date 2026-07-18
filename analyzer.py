#  Define a sample DNA seq
dna_strand = "ATGCGATCGATCGATTTCGGATCGATCGCGCTAGCTAGCTAGCTA"

# DNA to RNA (thymine to uracil)
rna_strand = dna_strand.replace("T", "U")

# Count bases
count_A = dna_strand.count("A")
count_T = dna_strand.count("T")
count_C = dna_strand.count("C")
count_G = dna_strand.count("G")
total_length = len(dna_strand)

# Calculate GC-Content (%)
# Formula: ((G + C) / Total Bases) * 100
gc_content = ((count_G + count_C) / total_length) * 100

# results
print("=" * 45)
print("     🧬 BIOINFORMATICS SEQUENCE ANALYSIS 🧬     ")
print("=" * 45)
print(f"🔹 Original DNA Strand : {dna_strand}")
print(f"🔹 Transcribed RNA      : {rna_strand}")
print(f"🔹 Sequence Length     : {total_length} base pairs")
print("-" * 45)
print(f"📊 Nucleotide Counts   : A: {count_A} | T: {count_T} | C: {count_C} | G: {count_G}")
print(f"🧪 GC-Content Percentage: {gc_content:.2f}%")
print("=" * 45)
=============================================
     🧬 BIOINFORMATICS SEQUENCE ANALYSIS 🧬     
=============================================
🔹 Original DNA Strand : ATGCGATCGATCGATTTCGGATCGATCGCGCTAGCTAGCTAGCTA
🔹 Transcribed RNA      : AUGCGAUCGAUCGAUUUCGGAUCGAUCGCGCUAGCUAGCUAGCUA
🔹 Sequence Length     : 45 base pairs
---------------------------------------------
📊 Nucleotide Counts   : A: 10 | T: 12 | C: 11 | G: 12
🧪 GC-Content Percentage: 51.11%
=============================================
