# Sistema de Automatización y Gestión de Dispositivos de Red

## 1. Descripción del proyecto

El proyecto consiste en desarrollar un sistema para organizar y administrar la información de dispositivos de red mediante herramientas de automatización, scripts en Python y una API REST desarrollada con Flask.

## 2. Problema que busca resolver

La administración de dispositivos de red requiere organizar y consultar información de manera eficiente. Este sistema facilita la gestión de los registros y permite realizar operaciones de creación, consulta, actualización y eliminación.

## 3. Objetivo general

Integrar herramientas de automatización y una API REST para gestionar la información de dispositivos de red mediante un entorno de desarrollo colaborativo.

## 4. Arquitectura y componentes

El proyecto está integrado por los siguientes componentes:

- **GNS3:** permite representar y simular la infraestructura de red.
- **Python:** permite desarrollar funciones y scripts de automatización.
- **JSON:** almacena la información de los dispositivos.
- **Flask:** proporciona el servidor y los endpoints de la API REST.
- **Postman:** permite realizar solicitudes HTTP y comprobar las respuestas de la API.

## 5. Herramientas utilizadas

- Python.
- Visual Studio Code.
- Flask.
- Postman.
- GNS3.
- SQLite, si corresponde a los componentes implementados.
- Git y GitHub.

## 6. Estructura del proyecto

La organización principal del repositorio es:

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
│   ├── practica-08/
│   └── practica-09/
├── requirements.txt
└── README.md
```

## 7. Instalación y ejecución

1. Clonar o abrir el repositorio.
2. Crear o activar el entorno virtual.
3. Instalar las dependencias:

```powershell
python -m pip install -r requirements.txt
```

4. Ejecutar la API:

```powershell
python src/api/app.py
```

5. Abrir la dirección:

`http://127.0.0.1:5001/`

## 8. Endpoints de la API

| Método | Endpoint | Descripción |
|---|---|---|
| GET | `/` | Verificar el funcionamiento |
| GET | `/api/dispositivos` | Consultar dispositivos |
| GET | `/api/dispositivos/<id>` | Consultar un dispositivo |
| POST | `/api/dispositivos` | Registrar un dispositivo |
| PUT | `/api/dispositivos/<id>` | Actualizar un dispositivo |
| DELETE | `/api/dispositivos/<id>` | Eliminar un dispositivo |

## 9. Manejo de errores

La API contempla respuestas para diferentes situaciones:

- 400 Bad Request: información incompleta o JSON inválido.
- 404 Not Found: dispositivo inexistente.
- 405 Method Not Allowed: método HTTP no permitido.

## 10. Pruebas realizadas

Se realizaron pruebas funcionales y de manejo de errores mediante Postman, verificando las operaciones CRUD y las respuestas HTTP.

Los resultados detallados y sus evidencias se encuentran en `docs/practica-09/`.

## 11. Resultados y conclusiones

El proyecto permitió integrar una infraestructura de red simulada, scripts de Python, almacenamiento de información en JSON y una API REST con Flask. También se comprobó el funcionamiento de las operaciones CRUD y el manejo de errores mediante Postman.

Con este desarrollo fortalecimos nuestros conocimientos de automatización, gestión de datos, comunicación mediante HTTP y desarrollo de aplicaciones para administrar dispositivos de red.