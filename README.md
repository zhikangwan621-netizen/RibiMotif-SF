# RibiMotif-SF
#RiboMotif-SF and RiboMotifNet provide a unified platform for decoding RNA structure-function relationships, facilitating targeted drug design and functional genomics research.
RiboMotif-SF Database: A Multi-dimensional RNA Motif Atlas
1. Overview
RiboMotif-SF is an integrated relational database designed for the systematic exploration of RNA short linear motifs. Unlike traditional sequence-based repositories, RiboMotif-SF synchronizes Secondary Structure, Experimental Protein-RNA Interactions, and Evolutionary Distribution data.

The core philosophy of this database is the Tri-dimensional Evidence (TDE) framework:

Structural Evidence: Real-world folding topology from PDB.

Functional Evidence: In-vivo binding signatures from CLIP-seq/eCLIP.

Distributional Evidence: Statistical prevalence across Rfam families.

2. Database Schema
Table: motifs (The Registry)
Primary table containing the non-redundant set of discovered motifs.

motif_id: Unique identifier (e.g., RF00014-MEME-1).

motif_seq: Consensus sequence string.

expand_seq: Regular expression including degenerate bases (e.g., [AG]).

Table: pdb_structures (Structural Dimension)
Mapping of motifs to 3D-resolved structures in the Protein Data Bank.

matched_dbn: Dot-bracket notation of the motif.

context_dbn: Secondary structure of the flanking sequences (20nt).

full_len: Length of the source RNA chain.

Table: functional_annotations (Functional Dimension)
Experimentally validated RBP-binding data curated from POSTAR3/CLIPdb.

gene_name: Target RNA-binding protein (RBP).

experiment_type: e.g., iCLIP, eCLIP, HITS-CLIP.

instance_seq: The specific sequence found in the experimental peak.

Table: sequence_instances (Distributional Dimension)
Statistical occurrences of motifs across the Rfam landscape.

p_value: Significance score from STREME/MEME.

family_id: The Rfam family where the instance was detected.

3. Requirements & Usage
The database is provided as a single SQLite3 file.

Prerequisites
Python 3.8+

Pandas & Sqlite3 libraries

Quick Query Example
To find all human motifs located in a stem-loop (indicated by brackets in DBN):

SQL

SELECT m.motif_id, p.matched_dbn 
FROM motifs m
JOIN pdb_structures p ON m.motif_id = p.motif_id
JOIN functional_annotations f ON m.motif_id = f.motif_id
WHERE f.organism = 'Homo sapiens' AND p.matched_dbn LIKE '%(...)%';
4. Data Provenance
Motif Discovery: MEME/STREME performed on Rfam 14.9 seed alignments.

Structure: PDB records filtered for RNA (resolution < 4.0Å).

Function: POSTAR3/CLIPdb (filtered for high-confidence peaks).

5. Citation
If you use RiboMotif-SF in your research, please cite:

RiboMotif-SF: An Integrated Database for RNA Structural-Functional Motifs. (2025). Your Lab Name / Journal Reference.
