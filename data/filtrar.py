import csv

input_file = r'C:\Users\Flame\Downloads\WCA_export_v2_160_20260609T000038Z.tsv\WCA_export_results.tsv'
output_file = r'C:\Users\Flame\Downloads\results_333.tsv'

with open(input_file, 'r', encoding='utf-8') as infile, open(output_file, 'w', encoding='utf-8', newline='') as outfile:
    for i, line in enumerate(infile):
        if i == 0 or '\t333\t' in line:
            outfile.write(line)

print('Listo!')