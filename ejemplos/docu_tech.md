# Documento técnico

## 1. Contexto y restricciones

Plataforma de gestión de reservas de padel con requisitos de franjas de 90 minutos, tarifas dinámicas y pagos con tarjeta. El stack tecnológico está definido por el uso de Python/Flask en el backend, React en el frontend, PostgreSQL como base de datos y despliegue mediante Docker.

## 2. Tecnologías seleccionadas

### Flask

**Estado:** confirmada

**Función:** Framework de backend para la API

**Justificación:** Microframework de Python que permite incorporar capacidades mediante extensiones según se necesiten para la lógica de reservas y gestión de usuarios.

### React

**Estado:** confirmada

**Función:** Biblioteca de interfaz de usuario

**Justificación:** Permite construir componentes reutilizables para el calendario de reservas y el historial de actividad del jugador.

### PostgreSQL

**Estado:** confirmada

**Función:** Sistema gestor de base de datos relacional

**Justificación:** Garantiza la integridad de los datos de reservas y transacciones mediante restricciones y soporte para operaciones coordinadas.

### Docker

**Estado:** confirmada

**Función:** Contenedorización y despliegue

**Justificación:** Asegura la consistencia del entorno de ejecución entre desarrollo y producción.

### Pasarela de pago con tarjeta

**Estado:** pendiente

**Función:** Procesamiento de pagos directos

**Justificación:** Requisito crítico para confirmar reservas de forma inmediata según la HU-01.

### Hashing con Salt

**Estado:** propuesta

**Función:** Seguridad de credenciales

**Justificación:** Recomendación de seguridad para almacenar contraseñas de forma no reversible.

## 3. Organización e integración de componentes

Arquitectura desacoplada donde Flask actúa como proveedor de una API REST para el frontend en React. La persistencia se centraliza en PostgreSQL, gestionando la concurrencia de reservas mediante transacciones SQL.

## 4. Reglas de desarrollo

- Separar funciones del dominio de las rutas y plantillas en Flask.
- Validar entradas y comprobar permisos en cada operación protegida, especialmente para el rol de administrador.
- No guardar secretos ni credenciales en el código fuente.
- Mantener el renderizado de React sin efectos secundarios y no modificar directamente props o estado.
- Definir claves primarias, foráneas y restricciones de integridad en PostgreSQL para evitar solapamiento de reservas.
- Implementar denegación por defecto y conceder permisos mínimos necesarios.

## 5. Fuentes y decisiones pendientes

- **02_backend/flask.md:** Definición del framework de backend y buenas prácticas de organización.
- **03_frontend/react.md:** Guía para la construcción de la interfaz basada en componentes y gestión de estado.
- **04_persistencia_y_modelado/postgresql.md:** Criterios para la gestión de datos relacionales y transacciones.
- **08_seguridad/seguridad_web_autenticacion_y_autorizacion.md:** Estándares de autenticación, autorización y protección de contraseñas.

**Decisiones pendientes**

- Selección de la pasarela de pago específica (Stripe, Redsys, etc.).
- Definición de extensiones de Flask para autenticación (ej. Flask-JWT-Extended o Flask-Login).
- Mecanismo para el envío de correos electrónicos automáticos y recordatorios.
- Estrategia de gestión de estado global en React para el flujo de reserva.
- Política de copias de seguridad y recuperación ante fallos en PostgreSQL.
