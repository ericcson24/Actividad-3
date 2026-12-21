# Documento técnico

## 1. Contexto y restricciones

Aplicacion web y movil para la gestion integral de reservas de pistas de padel en el club con franjas horarias de 90 minutos, precios dinamicos, cancelaciones y bloqueos por mantenimiento.

## 2. Tecnologías seleccionadas

### Flask

**Estado:** confirmada

**Función:** Framework web de Python

**Justificación:** Backend en Python con Flask seleccionado según las preferencias expresadas.

### PostgreSQL

**Estado:** confirmada

**Función:** Gestor de bases de datos relacional

**Justificación:** Base de datos seleccionada para persistencia, transacciones y reglas de integridad.

### React

**Estado:** confirmada

**Función:** Biblioteca para interfaces de usuario

**Justificación:** Frontend en React para la interfaz interactiva web y movil.

### Docker

**Estado:** propuesta

**Función:** Despliegue y contenedorizacion

**Justificación:** Entorno propuesto para el despliegue de la aplicacion.

## 3. Organización e integración de componentes

Integracion de un frontend en React que se comunica con un backend en Python utilizando Flask, conectandose a una base de datos PostgreSQL y empaquetado mediante contenedores Docker.

## 4. Reglas de desarrollo

- Separar funciones del dominio de rutas y plantillas en Flask
- Validar entradas y comprobar permisos en operaciones protegidas
- Mantener configuración de desarrollo y producción diferenciada
- Denegar por defecto y conceder los permisos mínimos necesarios en seguridad

## 5. Fuentes y decisiones pendientes

- **02_backend/flask.md:** Definicion y buenas practicas para el uso de Flask como framework backend
- **03_frontend/react.md:** Directrices para la construccion de la interfaz de usuario con React
- **04_persistencia_y_modelado/postgresql.md:** Criterios para el diseño y uso de PostgreSQL como base de datos relacional
- **08_seguridad/seguridad_web_autenticacion_y_autorizacion.md:** Medidas de autenticacion, autorizacion y seguridad web

**Decisiones pendientes**

- Definir la pasarela de pago concreta para el cobro online
- Especificar los permisos exactos asociados al rol de administrador
