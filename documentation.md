# Documentación de la API RESTful de Evaluación de Contraseñas

## Endpoint: `/api/v1/password/evaluate`

Esta API permite a los usuarios evaluar la seguridad de una contraseña basándose en el cálculo de su entropía y una validación contra un diccionario de contraseñas conocidas como débiles.

### 1. Método y URL

| Método | URL | Descripción |
| :--- | :--- | :--- |
| `POST` | `/api/v1/password/evaluate` | Evalúa la fuerza de la contraseña proporcionada. |

### 2. Solicitud (Request)

La solicitud debe ser de tipo `application/json` y contener el campo `password`.

**Ejemplo de Cuerpo de Solicitud:**

```json
{
    "password": "MiContraseñaSegura123!"
}
```

### 3. Respuesta (Response)

La API devuelve un objeto JSON con las métricas de cálculo de entropía y la evaluación de fuerza.

**Ejemplo de Respuesta Exitosa (Código 200 OK):**

```json
{
    "password": "MiContraseñaSegura123!",
    "metrics": {
        "L_length": 22,
        "N_keyspace_size": 94,
        "E_entropy_bits": 143.91
    },
    "evaluation": {
        "strength": "Muy Fuerte",
        "is_in_dictionary": false,
        "crack_time_estimate": "2.16 millones de años"
    }
}
```

#### 3.1. Estructura de la Respuesta

| Campo | Tipo | Descripción |
| :--- | :--- | :--- |
| `password` | `string` | La contraseña que fue evaluada. |
| `metrics` | `object` | Contiene los valores utilizados para el cálculo de entropía. |
| `metrics.L_length` | `integer` | Longitud de la contraseña ($L$). |
| `metrics.N_keyspace_size` | `integer` | Tamaño del alfabeto ($N$) calculado a partir de los tipos de caracteres presentes (minúsculas, mayúsculas, dígitos, símbolos). |
| `metrics.E_entropy_bits` | `float` | Entropía de la contraseña en bits ($E = L \times \log_2(N)$). |
| `evaluation` | `object` | Contiene la evaluación de calidad de la contraseña. |
| `evaluation.strength` | `string` | Clasificación de la fuerza: "Débil (En Diccionario)", "Aceptable", "Fuerte", "Muy Fuerte". |
| `evaluation.is_in_dictionary` | `boolean` | Indica si la contraseña (o su versión en minúsculas) se encontró en el diccionario de contraseñas débiles. |
| `evaluation.crack_time_estimate` | `string` | Tiempo estimado para crackear la contraseña asumiendo una tasa de ataque de $10^{11}$ intentos/segundo. |

### 4. Códigos de Error

| Código | Descripción |
| :--- | :--- |
| `400 Bad Request` | Se devuelve si el cuerpo de la solicitud no es JSON válido o si falta el campo `password`. |
| `400 Bad Request` | Se devuelve si la contraseña proporcionada está vacía. |

