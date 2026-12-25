# core-mensajeria-python

Paquete de Python para publicar y consumir mensajes a través del [Core de mensajería](https://github.com/matiasfelau/core-mensajeria), el servicio que comunicaba los módulos de un proyecto académico construido por varios equipos (UADE, 2024). Resuelve la conexión con RabbitMQ, el formato de los mensajes y la autenticación por RPC.

> **In English:** Python client for a RabbitMQ-based messaging hub that connected the modules built by several teams in a university project. Published on PyPI.

## Instalación

Requiere Python 3.12 o superior. Publicado en [PyPI](https://pypi.org/project/Squad1CoreSender/):

```bash
pip install Squad1CoreSender
```

## Uso

```python
import json
import os

import sender
from sender import Authenticator, Modules, Types


def conectar():
    return sender.start_connection(
        os.getenv('HOST'), os.getenv('PORT'), os.getenv('USER'), os.getenv('PASSWORD'))


# 1. Recibir: el callback se ejecuta con cada mensaje, en otro hilo
def al_recibir(channel, method, properties, body):
    mensaje = sender.convert_body(body)
    usuario = sender.convert_payload(mensaje['payload'])
    print(f"{mensaje['origin']} envió {usuario}")


sender.callback = al_recibir
sender.start_consumer(conectar(), Modules.USUARIO.value)

# 2. Autenticarse: devuelve la respuesta del módulo de autenticación (el token, o un texto vacío si lo rechaza)
conexion = conectar()
autenticador = Authenticator(conexion, conexion.channel(), Modules.USUARIO.value)
token = autenticador.authenticate(json.dumps({'case': 'login', 'user': 'matias', 'password': '...'}))

# 3. Publicar
sender.publish(
    conexion,
    json.dumps({'nombre': 'Matias'}),   # contenido
    Modules.USUARIO.value,              # origen
    Modules.USUARIO.value,              # destino
    'Alta de usuario',                  # caso de uso
    token,
    Types.JSON.value,                   # STRING, JSON o ARRAY
    'Usuario',                          # clase del contenido
    '200',                              # estado
    'matias')                           # usuario que lo envía

sender.close_connection(conexion)
```

Usá una conexión para consumir y otra para publicar.

### Funciones de conversión

| Función | Qué hace |
|---|---|
| `convert_body` | Convierte el cuerpo de un mensaje recibido en un diccionario |
| `convert_payload` | Convierte el contenido de tipo JSON en un objeto de Python |
| `convert_class` | Convierte un objeto con método `to_dict()` en un JSON para enviar |
| `convert_array` | Une una lista de textos en un solo mensaje de tipo `ARRAY` |
| `convert_string` | Separa un mensaje de tipo `ARRAY` en una lista |

## Módulos

`E_COMMERCE`, `GESTION_FINANCIERA`, `GESTION_INTERNA`, `USUARIO` y `AUTENTICACION`.

## Versiones

| Versión | Cambios |
|---|---|
| 1.4.6 | El caso de uso se envía como `useCase`, igual que en el paquete de Java |
| 1.4.x | Autenticación por RPC con `Authenticator` |
| 1.2.1 | Listas: `convert_array` y `convert_string` |
| 1.2 | Campos `token` y `type` |

## Pruebas

```bash
pip install -r requirements.txt
python -m unittest discover -s tests
```

## Licencia

[MIT](LICENSE). Proyecto finalizado en noviembre de 2024; el repositorio queda archivado como referencia.
