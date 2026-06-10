import csv

input_file = r'C:\Users\Flame\Downloads\results_333_clean.tsv'
output_file = r'C:\Users\Flame\Downloads\results_333_final.tsv'

with open(input_file, 'r', encoding='utf-8') as infile, \
     open(output_file, 'w', encoding='utf-8', newline='') as outfile:
    
    reader = csv.DictReader(infile, delimiter='\t')
    writer = csv.DictWriter(outfile, fieldnames=reader.fieldnames, delimiter='\t')
    writer.writeheader()
    
    for row in reader:
        try:
            if int(row['best']) > 0:
                writer.writerow(row)
        except:
            pass

print('Listo!')