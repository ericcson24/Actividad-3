# PRD

## 1. Introducción

Plataforma de gestión de reservas de pistas de pádel diseñada para centralizar la operativa de un club, permitiendo a los jugadores reservar y pagar de forma autónoma y a los administradores controlar la disponibilidad, tarifas dinámicas y el estado de las instalaciones.

## 2. Objetivos de la aplicación

- Digitalizar el proceso de reserva y pago mediante tarjeta bancaria.
- Optimizar la ocupación mediante la gestión de franjas de 90 minutos y tarifas de hora punta.
- Reducir el absentismo mediante recordatorios automáticos y políticas de cancelación claras.
- Permitir la inhabilitación temporal de pistas para labores de mantenimiento.

## 3. Casos de uso

| Identificador | Nombre | Actor | Descripción |
|---|---|---|---|
| CU-01 | Reserva y pago de pista completa | Jugador | El jugador selecciona una pista y horario disponible de 90 minutos y realiza el pago directo con tarjeta. |
| CU-02 | Gestión de horarios y precios | Administrador | El administrador configura las pistas disponibles, define las franjas horarias y establece precios diferenciados para horas punta. |
| CU-03 | Cancelación de reserva | Jugador | El jugador solicita la anulación de una reserva previamente pagada a través de la plataforma. |
| CU-04 | Consulta de historial de reservas | Jugador | El jugador accede a un listado cronológico de todas sus reservas realizadas en el club. |
| CU-05 | Bloqueo de pista por mantenimiento | Administrador | El administrador inhabilita una pista específica en un horario determinado para evitar reservas durante reparaciones. |

## 4. Historias de usuario

### HU-01. Pago con tarjeta

**Caso de uso asociado:** CU-01

Como jugador, quiero pagar mi reserva directamente con tarjeta, para confirmar mi pista de forma inmediata sin usar monederos virtuales.

**Criterios de aceptación**

- El sistema debe integrarse con una pasarela de pago con tarjeta.
- La reserva solo se confirma si el pago es exitoso.
- Se debe enviar un email de confirmación y recordatorio tras el pago.

### HU-02. Configuración de hora punta

**Caso de uso asociado:** CU-02

Como administrador, quiero definir precios más altos en horas punta, para maximizar la rentabilidad del club en los momentos de mayor demanda.

**Criterios de aceptación**

- El administrador puede seleccionar franjas horarias específicas y asignarles un precio superior.
- El sistema debe mostrar el precio actualizado al jugador antes de proceder al pago.

### HU-03. Límite temporal de cancelación

**Caso de uso asociado:** CU-03

Como jugador, quiero cancelar mi reserva hasta 24 horas antes del inicio, para recuperar mi dinero o liberar la pista si surge un imprevisto.

**Criterios de aceptación**

- El sistema debe permitir la cancelación si faltan más de 24 horas para el evento.
- El sistema debe impedir la cancelación automática si faltan menos de 24 horas.

### HU-04. Visualización de actividad

**Caso de uso asociado:** CU-04

Como jugador, quiero ver mi historial de reservas, para llevar un control de mis gastos y partidas jugadas.

**Criterios de aceptación**

- Debe mostrarse una lista con fecha, hora, pista y estado del pago.
- El historial debe ser accesible desde el perfil del usuario.

### HU-05. Bloqueo por mantenimiento

**Caso de uso asociado:** CU-05

Como administrador, quiero bloquear una pista por mantenimiento, para evitar que los jugadores reserven una instalación que no está en condiciones de uso.

**Criterios de aceptación**

- El administrador debe poder seleccionar una pista y un rango horario para marcarlo como no disponible.
- Las pistas bloqueadas no deben aparecer como seleccionables para los jugadores en el calendario de reservas.

