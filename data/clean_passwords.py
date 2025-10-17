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
            # Asumiendo que la columna de la contraseña es la segunda (índice 1)
            # y que la primera línea puede ser un encabezado que queremos omitir.
            # Basado en la muestra, parece que no hay encabezado, solo 'id,password'.
            
            # Leer y procesar cada fila
            for i, row in enumerate(reader):
                if len(row) > 1:
                    password = row[1].strip()
                    if password: # Asegurarse de que no esté vacía
                        outfile.write(password + '\n')
                elif len(row) == 1:
                    # Caso donde la contraseña puede ser el único elemento si el separador es otro
                    password = row[0].strip()
                    if password and ',' not in password: # Pequeña heurística para evitar IDs si el separador es incorrecto
                        outfile.write(password + '\n')

        print(f"Limpieza completada. Contraseñas guardadas en: {output_path}")
    except FileNotFoundError:
        print(f"Error: Archivo no encontrado en la ruta: {input_path}")
        sys.exit(1)
    except Exception as e:
        print(f"Ocurrió un error durante la limpieza: {e}")
        sys.exit(1)

if __name__ == "__main__":
    # La ruta de entrada es la del archivo subido por el usuario
    input_file = "/home/ubuntu/upload/1millionPasswords.csv"
    # La ruta de salida es dentro de la estructura del proyecto
    output_file = "password_dictionary.txt"
    
    # Cambiar al directorio de datos para que el archivo de salida se guarde allí
    import os
    os.chdir("password_evaluator/data")
    
    clean_csv(input_file, output_file)
    
    # Volver al directorio principal
    os.chdir("../..")
