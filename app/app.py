import csv
import sys
import math
import re
import os
from flask import Flask, request, jsonify, send_from_directory

# --- Configuración de la Aplicación Flask ---
app = Flask(__name__)

# --- Constantes y Rutas ---

# Ruta al diccionario de contraseñas (ajustada para ser más robusta)
# Asume que la estructura es:
# /proyecto
#   /app
#     - este_script.py
#   /data
#     - password_dictionary.txt
#   /reportes
#     - Actividad_A3_Evaluacion_Contraseñas.pdf
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DICTIONARY_PATH = os.path.join(BASE_DIR, '..', 'data', 'password_dictionary.txt')
PDF_DIRECTORY = os.path.join(BASE_DIR, '..', 'reportes')

# Conjunto para almacenar las contraseñas del diccionario
DICTIONARY = set()

# Tasa de ataque de fuerza bruta (100 mil millones de intentos/segundo)
ATTACK_RATE = 10**11
ALPHABET_SIZES = {
    "lower": 26,
    "upper": 26,
    "digit": 10,
    "symbol": 32
}


# --- Funciones Auxiliares ---

def load_dictionary():
    """Carga el diccionario de contraseñas en memoria para una búsqueda rápida."""
    global DICTIONARY
    try:
        with open(DICTIONARY_PATH, 'r', encoding='utf-8') as f:
            # .strip() para quitar espacios/saltos de línea y .lower() para normalizar
            DICTIONARY = {line.strip().lower() for line in f if line.strip()}
        print(f"Diccionario cargado exitosamente con {len(DICTIONARY)} contraseñas desde {DICTIONARY_PATH}.")
    except FileNotFoundError:
        print(f"ADVERTENCIA: Archivo de diccionario no encontrado en {DICTIONARY_PATH}. La validación de diccionario estará deshabilitada.")
    except Exception as e:
        print(f"Error al cargar el diccionario: {e}")

def calculate_L(password: str) -> int:
    """Calcula la Longitud (L) de la contraseña."""
    return len(password)

def calculate_N(password: str) -> int:
    """Calcula el Tamaño del Alfabeto (N) de la contraseña."""
    keyspace_size = 0
    if re.search(r'[a-z]', password):
        keyspace_size += ALPHABET_SIZES["lower"]
    if re.search(r'[A-Z]', password):
        keyspace_size += ALPHABET_SIZES["upper"]
    if re.search(r'[0-9]', password):
        keyspace_size += ALPHABET_SIZES["digit"]
    if re.search(r'[^a-zA-Z0-9]', password):
        keyspace_size += ALPHABET_SIZES["symbol"]
    return keyspace_size

def calculate_entropy(L: int, N: int) -> float:
    """Calcula la Entropía (E) en bits."""
    if N <= 1:
        return 0.0
    return L * math.log2(N)

def check_password_strength(password: str, entropy: float) -> dict:
    """Evalúa la fuerza y estima el tiempo de crackeo."""
    strength = "Débil"
    if entropy >= 80:
        strength = "Muy Fuerte"
    elif entropy >= 60:
        strength = "Fuerte"
    elif entropy >= 35:
        strength = "Aceptable"

    is_in_dictionary = password.lower() in DICTIONARY
    if is_in_dictionary:
        strength = "Débil (Común)"

    crack_time_seconds = (2**entropy) / ATTACK_RATE if entropy > 0 else 0

    if crack_time_seconds < 1:
        time_estimate = "Instantáneo"
    elif crack_time_seconds < 60:
        time_estimate = f"{crack_time_seconds:.2f} segundos"
    elif crack_time_seconds < 3600:
        time_estimate = f"{crack_time_seconds / 60:.2f} minutos"
    elif crack_time_seconds < 86400:
        time_estimate = f"{crack_time_seconds / 3600:.2f} horas"
    elif crack_time_seconds < 31536000:
        time_estimate = f"{crack_time_seconds / 86400:.2f} días"
    else:
        time_estimate = f"{crack_time_seconds / 31536000:.2f} años"

    return {
        "strength": strength,
        "is_common_password": is_in_dictionary,
        "crack_time_estimate": time_estimate
    }


# --- Endpoints de la API ---

@app.route('/api/v1/password/evaluate', methods=['POST'])
def evaluate_password():
    """Endpoint para evaluar la fortaleza de una contraseña."""
    data = request.get_json()
    if not data or 'password' not in data:
        return jsonify({"error": "Falta el campo 'password' en la solicitud."}), 400

    password = data.get('password', '')
    if not password:
        return jsonify({"error": "La contraseña no puede estar vacía."}), 400

    L = calculate_L(password)
    N = calculate_N(password)
    entropy = calculate_entropy(L, N)
    evaluation = check_password_strength(password, entropy)

    response = {
        "password_provided": "********", # Por seguridad, no devolvemos la contraseña
        "metrics": {
            "length": L,
            "character_set_size": N,
            "entropy_bits": round(entropy, 2)
        },
        "evaluation": evaluation
    }
    return jsonify(response), 200

@app.route('/api/v1/reporte/evaluacion', methods=['GET'])
def get_reporte_pdf():
    """Endpoint para servir el archivo PDF del reporte."""
    try:
        # Nombre del archivo PDF que se servirá.
        pdf_filename = "SeguridaddelaInformacion_Plantilla.pdf"
        
        # 'send_from_directory' es la forma segura de servir archivos estáticos.
        # as_attachment=False hace que el navegador lo muestre en lugar de descargarlo.
        return send_from_directory(PDF_DIRECTORY, pdf_filename, as_attachment=False)
    
    except FileNotFoundError:
        return jsonify({"error": f"Archivo '{pdf_filename}' no encontrado en el directorio '{PDF_DIRECTORY}'."}), 404


# --- Ejecución de la Aplicación ---

if __name__ == '__main__':
    # Cargar el diccionario de contraseñas al iniciar la aplicación.
    load_dictionary()
    
    # Iniciar el servidor de desarrollo de Flask.
    # debug=True es útil para desarrollo, pero debe desactivarse en producción.
    app.run(host='0.0.0.0', port=5000, debug=True)
