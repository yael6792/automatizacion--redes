# Práctica 9-10. Desarrollo de una API REST con Flask

## 1. Objetivo

Desarrollar una API REST mediante el framework Flask para administrar la información de los dispositivos de red del proyecto integrador, implementando las operaciones CRUD: crear, consultar, actualizar y eliminar registros.

## 2. Tecnologías utilizadas

- Python.
- Flask.
- JSON.
- Visual Studio Code.
- PowerShell.
- Git y GitHub.

## 3. Estructura de archivos

```text
automatizacion-redes/
├── data/
│   └── dispositivos.json
├── src/
│   ├── api/
│   │   └── app.py
│   └── gestion_datos.py
├── tests/
│   └── test_gestion_datos.py
├── docs/
│   ├── practica-07/
│   └── practica-08/
│       ├── README.md
│       └── evidencias/
└── requirements.txt
```

## 4. Instalación de dependencias

Activar el entorno virtual:

```powershell
.venv\Scripts\activate
```

Instalar Flask:

```powershell
pip install Flask
```

Actualizar las dependencias:

```powershell
pip freeze > requirements.txt
```

## 5. Ejecución de la API

Desde la raíz del repositorio ejecutar:

```powershell
python src/api/app.py
```

La API estará disponible en:

`http://127.0.0.1:5000/`

## 6. Descripción de los endpoints

| Método | Endpoint | Descripción |
|---|---|---|
| GET | / | Comprueba el funcionamiento de la API. |
| GET | /api/dispositivos | Consulta todos los dispositivos. |
| GET | /api/dispositivos/<id> | Consulta un dispositivo por identificador. |
| POST | /api/dispositivos | Registra un nuevo dispositivo. |
| PUT | /api/dispositivos/<id> | Actualiza un dispositivo existente. |
| DELETE | /api/dispositivos/<id> | Elimina un dispositivo. |

## 7. Operaciones CRUD

- **Create (POST):** permite registrar nuevos dispositivos.
- **Read (GET):** permite consultar los dispositivos registrados.
- **Update (PUT):** permite modificar la información de un dispositivo.
- **Delete (DELETE):** permite eliminar registros existentes.

## 8. Ejemplos de solicitudes y respuestas

**Consulta de dispositivos (GET):**

```json
[
    {
        "id": 1,
        "nombre": "Router-R1",
        "tipo": "Router",
        "ip": "192.168.1.1",
        "estado": "Activo"
    }
]
```

**Registro de un dispositivo (POST):**

```json
{
    "nombre": "Router-R3",
    "tipo": "Router",
    "ip": "192.168.1.5",
    "estado": "Activo"
}
```

**Respuesta de registro:**

```json
{
    "mensaje": "Dispositivo registrado correctamente"
}
```

## 9. Evidencias de ejecución

En esta sección se incluyen las capturas de pantalla que demuestran el funcionamiento de la API, las operaciones CRUD, los cambios realizados en el archivo JSON y la ejecución de las pruebas unitarias.

## 10. Conclusiones del equipo

Se documentarán los conocimientos adquiridos durante el desarrollo de la API, la utilidad de Flask, las operaciones CRUD, la comunicación mediante solicitudes HTTP y el almacenamiento de información en JSON.