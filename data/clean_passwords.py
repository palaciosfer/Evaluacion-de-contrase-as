import csv
import sys

def clean_csv(input_path, output_path):
    """
    Limpia el archivo CSV de contraseñas, extrayendo solo la segunda columna
    (la contraseña) y guardándola en un archivo de texto, una contraseña por línea.
    """
    try:
        with open(input_path, 'r', encoding='utf-8') as infile, \
             open(output_path, 'w', encoding='utf-8') as outfile:
            
            reader = csv.reader(infile)
          
            for i, row in enumerate(reader):
                if len(row) > 1:
                    password = row[1].strip()
                    if password: 
                        outfile.write(password + '\n')
                elif len(row) == 1:
                    password = row[0].strip()
                    if password and ',' not in password: 
                        outfile.write(password + '\n')

        print(f"Limpieza completada. Contraseñas guardadas en: {output_path}")
    except FileNotFoundError:
        print(f"Error: Archivo no encontrado en la ruta: {input_path}")
        sys.exit(1)
    except Exception as e:
        print(f"Ocurrió un error durante la limpieza: {e}")
        sys.exit(1)

if __name__ == "__main__":
    input_file = "/home/ubuntu/upload/1millionPasswords.csv"
    output_file = "password_dictionary.txt"
    
    import os
    os.chdir("password_evaluator/data")
    
    clean_csv(input_file, output_file)
    
    os.chdir("../..")
