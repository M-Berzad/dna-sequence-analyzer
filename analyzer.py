# --- BIOINFORMATICS TOOLS: DNA SEQUENCE ANALYZER ---

# 1. Define a sample DNA sequence
dna_strand = "ATGCGATCGATCGATTTCGGATCGATCGCGCTAGCTAGCTAGCTA"

# 2. Transcribe DNA to RNA (T becomes U)
rna_strand = dna_strand.replace("T", "U")

# 3. Count individual nucleotide bases
count_A = dna_strand.count("A")
count_T = dna_strand.count("T")
count_C = dna_strand.count("C")
count_G = dna_strand.count("G")
total_length = len(dna_strand)

# 4. Calculate GC-Content (%)
gc_content = ((count_G + count_C) / total_length) * 100

# 5. Print the formatted results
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
