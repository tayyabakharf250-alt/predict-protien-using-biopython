from Bio import SeqIO
for protien in SeqIO.parse("slurp1_protien.fasta","fasta-blast"):
    print(protien)
