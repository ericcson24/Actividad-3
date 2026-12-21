# PRD

## 1. Introducción

Aplicacion web y movil para la gestion integral de reservas de pistas de padel en el club, permitiendo a los jugadores reservar, pagar online y recibir recordatorios, y al administrador gestionar las pistas, franjas horarias de 90 minutos, precios dinamicos, cancelaciones y bloqueos por mantenimiento.

## 2. Objetivos de la aplicación

- Digitalizar el proceso de reserva y pago de pistas de padel
- Automatizar la aplicacion de tarifas dinamicas segun franjas horarias
- Gestionar las cancelaciones y recordatorios por email de forma automatizada
- Permitir al administrador bloquear pistas por tareas de mantenimiento

## 3. Casos de uso

| Identificador | Nombre | Actor | Descripción |
|---|---|---|---|
| CU-01 | Reservar y pagar pista online | Jugador | El jugador selecciona una franja horaria de 90 minutos, visualiza el precio segun la hora punta, realiza el pago online y confirma su reserva. |
| CU-02 | Gestionar club, cancelaciones y mantenimiento | Administrador | El administrador configura pistas, horarios y precios, gestiona las politicas de cancelacion de reservas y bloquea pistas por mantenimiento. |

## 4. Historias de usuario

### HU-01. Reserva y pago de pista

**Caso de uso asociado:** CU-01

Como jugador, quiero reservar una pista en franjas de 90 minutos y pagarla online, para asegurar mi partido sin gestionar efectivo.

**Criterios de aceptación**

- El sistema muestra las pistas disponibles en franjas exactas de 90 minutos.
- Se aplica automaticamente el precio correspondiente si es hora punta.
- El proceso se completa tras un pago online exitoso.

### HU-02. Cancelacion, recordatorio y mantenimiento

**Caso de uso asociado:** CU-02

Como administrador, quiero que los jugadores puedan cancelar hasta 24 horas antes, enviar recordatorios por email y bloquear pistas por mantenimiento, para optimizar la ocupacion y disponibilidad de las instalaciones.

**Criterios de aceptación**

- El sistema permite cancelar la reserva unicamente hasta 24 horas antes de la hora de inicio.
- Se envia un email automatico de recordatorio al usuario antes de la reserva.
- El administrador puede bloquear una pista específica por motivos de mantenimiento evitando nuevas reservas en esa franja.

