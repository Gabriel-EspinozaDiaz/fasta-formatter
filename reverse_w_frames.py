import sys
from pathlib import Path
import re

def check_arg(filepath):
    if filepath[-6:] == '.fasta':
        return '.fasta'
    elif filepath[-4:] == '.seq':
        return '.seq'
    elif filepath[-4:] == '.fas':
        return '.fas'
    elif filepath[-3:] == '.fa':
        return '.fa'
    elif filepath[-4:] == '.fna':
        return '.fna'
    elif filepath[-4:] == '.ffn':
        return '.ffn'
    elif filepath[-4:] == '.faa':
        return '.faa'
    elif filepath[-5:] == '.mpfa':
        return '.mpfa'
    elif filepath[-4:] == '.frn':
        return '.frn'
    else:
        raise TypeError("Wrong file format. Please us a file with any of the following extensions: .fasta, .fas, .fna, .fa, .fna, .faa, .mpfq, .frn, .seq")

def check_header_format(content):
    if content[0][0] == '>':
        return True
    elif content[0][0] == ';':
        print("Sorry, this program cannot process semicolon-format FASTA files")
    else:
        print(content[0])
        print('File Error: There is a problem with how the FASTA file is formatted. Please check that the content has the correct ">header" formatting.')

def reformat_fasta(filepath, file_extension, line_width=80):
    pwd = re.split(r'\.[/]', filepath)[-1]
    content = []
    new_name = str(filepath) + '_REVERSE' + file_extension
    sequence = ''

    with open(filepath, 'r') as file:
        for line in file:
            content.append(line)
    
    check_header_format(content)

    header = content[0] 
    content = content[1:]
    for n in range(len(content)):
        sequence += content[n].replace('\n','')
    sequence = sequence[::-1] # Reverse the sequence (this is the only special line about this file lmao)

    Path(XXXXXXX).mkdir(parents=True, exist_ok=True)

    with open(new_name, 'w') as f:
        f.write(f"{header}")
        for i in range(0, len(sequence), line_width):
            f.write(f"{sequence[i:i+line_width]}\n")

    return new_name

def main():

    if len(sys.argv) != 2:
        print("Error: reverse.py takes 1 argument")
        print("Example: python reverse.py /path/to/file ")
        sys.exit(1)
    
    filepath = sys.argv[1]

    extension = check_arg(filepath)

    new_name = reformat_fasta(filepath, extension)
    print(f"FASTA file created: {new_name}")

if __name__ == "__main__":
    main()