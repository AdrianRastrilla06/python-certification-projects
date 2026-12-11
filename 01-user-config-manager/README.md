# Gestor de Configuración de Usuario

Aplicación desarrollada en Python para administrar las preferencias de un usuario (como tema, idioma o notificaciones) mediante operaciones CRUD en memoria, asegurando la normalización de datos y el control de errores ante claves duplicadas o inexistentes.

Proyecto desarrollado como parte de la certificación de Python de **freeCodeCamp**.

## Funcionalidades

* **`add_setting(settings, setting)`**: Añade un nuevo par clave-valor a partir de una tupla, convirtiendo ambos valores a minúsculas y verificando que la clave no exista previamente.
* **`update_setting(settings, setting)`**: Actualiza el valor de una configuración existente tras validar su presencia en el diccionario.
* **`delete_setting(settings, key)`**: Elimina una configuración específica buscando la clave normalizada en minúsculas.
* **`view_settings(settings)`**: Devuelve un listado formateado y legible con todos los ajustes activos del usuario o un aviso si el diccionario está vacío.

## Conceptos aplicados

* Manipulación y validación de **diccionarios** y desempaquetado de **tuplas**.
* Normalización de cadenas de texto (`.lower()`) para evitar inconsistencias por mayúsculas/minúsculas.
* Programación defensiva con retorno de mensajes de estado estructurados.
