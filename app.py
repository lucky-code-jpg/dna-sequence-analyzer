import streamlit as st

st.title("🧬 DNA Sequence Analyzer")
st.write("Analyze DNA sequences, calculate GC content, and explore sequence information.")

with st.expander("ℹ️ About this tool"):
    st.write(
        "This tool analyzes a DNA sequence and shows its length, "
        "nucleotide counts, GC content, complementary sequence, "
        "reverse complement, RNA sequence, and protein sequence."
    )

with st.expander("How to use"):
    st.write("1. Enter a DNA sequence containing only A, T, G, and C.")
    st.write("2. Click the Analyze DNA button.")
    st.write("3. Explore the sequence statistics and sequence results.")
    st.write("4. Check the protein sequence generated from the DNA.")

dna = st.text_input(
    "Enter your DNA sequence:",
    placeholder="Example: ATGCGTACGTA"
)

if st.button("✕ Clear"):
    st.rerun()


# Genetic code
codon_table = {
    "UUU": "Phenylalanine", "UUC": "Phenylalanine",
    "UUA": "Leucine", "UUG": "Leucine",

    "UCU": "Serine", "UCC": "Serine",
    "UCA": "Serine", "UCG": "Serine",

    "UAU": "Tyrosine", "UAC": "Tyrosine",
    "UAA": "Stop", "UAG": "Stop",

    "UGU": "Cysteine", "UGC": "Cysteine",
    "UGA": "Stop", "UGG": "Tryptophan",

    "CUU": "Leucine", "CUC": "Leucine",
    "CUA": "Leucine", "CUG": "Leucine",

    "CCU": "Proline", "CCC": "Proline",
    "CCA": "Proline", "CCG": "Proline",

    "CAU": "Histidine", "CAC": "Histidine",
    "CAA": "Glutamine", "CAG": "Glutamine",

    "CGU": "Arginine", "CGC": "Arginine",
    "CGA": "Arginine", "CGG": "Arginine",

    "AUU": "Isoleucine", "AUC": "Isoleucine",
    "AUA": "Isoleucine", "AUG": "Methionine",

    "ACU": "Threonine", "ACC": "Threonine",
    "ACA": "Threonine", "ACG": "Threonine",

    "AAU": "Asparagine", "AAC": "Asparagine",
    "AAA": "Lysine", "AAG": "Lysine",

    "AGU": "Serine", "AGC": "Serine",
    "AGA": "Arginine", "AGG": "Arginine",

    "GUU": "Valine", "GUC": "Valine",
    "GUA": "Valine", "GUG": "Valine",

    "GCU": "Alanine", "GCC": "Alanine",
    "GCA": "Alanine", "GCG": "Alanine",

    "GAU": "Aspartic acid", "GAC": "Aspartic acid",
    "GAA": "Glutamic acid", "GAG": "Glutamic acid",

    "GGU": "Glycine", "GGC": "Glycine",
    "GGA": "Glycine", "GGG": "Glycine"
}


# Function to find complementary DNA
def get_complement(dna):
    complement = ""

    for base in dna:
        if base == "A":
            complement += "T"
        elif base == "T":
            complement += "A"
        elif base == "G":
            complement += "C"
        elif base == "C":
            complement += "G"

    return complement


# Function to find reverse complement
def get_reverse_complement(complement):
    return complement[::-1]


# Function to convert DNA to RNA
def dna_to_rna(dna):
    return dna.replace("T", "U")


# Function to translate RNA into protein
def translate_rna(rna):
    protein = []

    for i in range(0, len(rna) - 2, 3):
        codon = rna[i:i+3]

        if codon_table[codon] == "Stop":
            break

        amino_acid = codon_table[codon]

        protein.append(amino_acid)

    return protein


# Function to check if DNA is valid
def is_valid_dna(dna):
    for base in dna:
        if base not in "ATGC":
            return False

    return True


# Function to calculate GC content
def calculate_gc_content(counts, dna_length):
    gc_content = (
        counts["G"] + counts["C"]
    ) / dna_length * 100

    return gc_content


# Function to find the most common nucleotide
def find_most_common(counts):
    highest = max(counts.values())

    most_common = []

    for base in counts:
        if counts[base] == highest:
            most_common.append(base)

    return most_common


if st.button("Analyze DNA"):

    dna = dna.upper()

    if dna == "":
        st.warning("Please enter a DNA sequence.")

    else:

        if is_valid_dna(dna):

            st.success("Valid DNA sequence!")

            st.subheader("Sequence Statistics")

            st.write("Length:", len(dna), "bp")

            # Count nucleotides
            counts = {
                "A": dna.count("A"),
                "T": dna.count("T"),
                "G": dna.count("G"),
                "C": dna.count("C")
            }

            # Display nucleotide counts
            col1, col2, col3, col4 = st.columns(4)

            col1.metric("A", counts["A"])
            col2.metric("T", counts["T"])
            col3.metric("G", counts["G"])
            col4.metric("C", counts["C"])

            # Calculate GC content
            gc_content = calculate_gc_content(
                counts,
                len(dna)
            )

            st.metric("GC Content", f"{gc_content:.2f}%")

            # Find the complementary DNA sequence
            complement = get_complement(dna)

            # Find the reverse complement
            reverse_complement = get_reverse_complement(
                complement
            )

            # Convert DNA to RNA
            rna = dna_to_rna(dna)

            # Display sequence results in tabs
            tab1, tab2, tab3 = st.tabs([
                "Complement",
                "Reverse Complement",
                "RNA"
            ])

            with tab1:
                st.code(complement)

            with tab2:
                st.code(reverse_complement)

            with tab3:
                st.code(rna)

            # Translate RNA into protein
            protein = translate_rna(rna)

            st.subheader("Protein Sequence")
            st.code(" → ".join(protein))

            # Find most common nucleotide
            most_common = find_most_common(counts)

            st.write(
                "Most common nucleotide:",
                most_common
            )

        else:
            st.error(
                "Invalid DNA sequence. "
                "Please use only A, T, G, and C."
            )