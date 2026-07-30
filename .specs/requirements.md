# Requisitos Funcionales

## Objetivo

La aplicación permitirá a un usuario registrar y administrar sus ingresos y gastos mensuales para llevar un control de sus finanzas personales y analizar su comportamiento mediante dashboards.

---

# Alcance MVP

La primera versión de la aplicación incluirá:

- Autenticación mediante usuario y contraseña.
- Gestión de categorías.
- Registro de ingresos.
- Registro de gastos.
- Edición y eliminación de registros.
- Dashboard financiero.

No incluirá:

- Presupuestos.
- Integración con bancos.
- Compartir información con otros usuarios.

---

# RF-001 Autenticación

El usuario deberá iniciar sesión utilizando su `username` o su `email`, junto con su contraseña.

## Criterios

- No podrá acceder a la aplicación sin autenticarse.
- El login aceptará indistintamente `username` o `email` como identificador.
- El usuario solo podrá visualizar su propia información.
- Si las credenciales son incorrectas deberá mostrarse un mensaje de error.

---

# RF-001b Registro de usuario (Sign up)

El sistema deberá permitir crear una nueva cuenta de usuario.

## Criterios

- Campos requeridos: `username`, `email`, `password`.
- `username` y `email` deben ser únicos (ver RN de Usuario en database.md).
- Al crear el usuario se generarán automáticamente las categorías por defecto definidas en database.md.
- Si el `username` o `email` ya existen deberá mostrarse un mensaje de error.

---

# RF-001c Cambio de contraseña

El usuario podrá cambiar su contraseña desde la pantalla de Configuración.

## Criterios

- Deberá ingresar su contraseña actual y la nueva contraseña.
- La nueva contraseña deberá confirmarse (doble ingreso).
- Si la contraseña actual es incorrecta deberá mostrarse un mensaje de error.
- Al completarse el cambio deberá mostrarse un mensaje de éxito (Toast).

---

# RF-002 Categorías de gastos

Cada usuario podrá administrar sus propias categorías de gastos.

Cada categoría tendrá:

- Nombre
- Color (opcional)
- Icono (opcional)

El usuario podrá:

- Crear
- Editar
- Eliminar

No podrá eliminar una categoría que tenga movimientos asociados.

---

# RF-003 Categorías de ingresos

Cada usuario podrá administrar sus categorías de ingresos.

Ejemplos:

- Sueldo
- Bonificación
- Freelance
- Dividendos

---

# RF-004 Registrar gasto

El usuario podrá registrar un gasto.

Cada gasto deberá contener:

- Fecha
- Mes al que pertenece
- Categoría
- Monto
- Descripción (opcional)

---

# RF-005 Editar gasto

El usuario podrá modificar cualquier gasto previamente registrado.

---

# RF-006 Eliminar gasto

El usuario podrá eliminar un gasto.

Antes de eliminar deberá solicitarse confirmación.

---

# RF-007 Registrar ingreso

El usuario podrá registrar ingresos.

Cada ingreso contendrá:

- Fecha
- Mes al que pertenece
- Categoría
- Monto
- Descripción (opcional)

---

# RF-008 Editar ingreso

El usuario podrá actualizar cualquier ingreso.

---

# RF-009 Eliminar ingreso

El usuario podrá eliminar un ingreso.

Antes de eliminar deberá solicitarse confirmación.

---

# RF-010 Dashboard

El dashboard deberá mostrar los siguientes indicadores:

- Total ingresos del mes
- Total gastos del mes
- Balance del mes
- Total de ingresos del periodo seleccionado
- Total de gastos del periodo seleccionado
- Gastos por categoría acumulados
- Evolución mensual de ingresos
- Evolución mensual de gastos

El dashboard debe mostrar los siguientes KPIs: 

- Diferencia porcentual de gastos respecto al mes anterior
- Categoria y monto que tuvo el mayor gasto en el mes actual
- Categoria y monto que tuvo el mayor gasto en el mes anterior


Todas las agregaciones y agrupaciones del dashboard se calcularan en función de una fecha de inicio y una fecha fin que debe ser ingresada por el usuario a traves de calendarios.

Por defecto el filtro debe estar preseleccionado mostrando la información correspondiente a los ultimos 6 meses.

---

# RF-011 Filtros

El usuario podrá filtrar la información por:

- Mes
- Año
- Categoría

Los filtros de Mes y Año se aplicarán sobre `financial_month` y `financial_year`.

---

# RF-012 Persistencia

Toda la información registrada deberá conservarse entre sesiones.

---

# RF-013 Paginación

Todas las tablas de la aplicación (Gastos, Ingresos, últimos movimientos del Dashboard) deberán paginarse con un máximo de 20 registros por página.

---

# RF-014 Zona horaria

Las fechas se almacenarán siempre en UTC en la base de datos.

En la interfaz, todas las fechas deberán mostrarse convertidas a la zona horaria local del navegador del usuario.

---

## RF-015 Reporte de Gastos e Ingresos

Dentro de la pagina de dashboard debera existir un boton que permita descargar un reporte con todos los gastos e ingresos en funcion de la fecha de inicio y fin que ingrese el usuario. El reporte debe ser generado en formato excel. 

El reporte debe tener los siguientes campos:

- Fecha	
- Mes	
- Año
- Tipo
- Categoría
- Descripción
- Monto

Gastos e Ingresos deben mostrarse en una sola hoja llamada "movimientos"

---

## RF-016 Consulta de Gastos

Dentro de la seccion de gastos se debe poder consultar todos los gastos en funcion de una fecha de inicio y una fecha fin que ingrese el usuario, la paginacion debe ser de 20 registros como maximo.

---
## RF-017 Consulta de Ingresos

Dentro de la seccion de ingresos se debe poder consultar todos los gastos en funcion de una fecha de inicio y una fecha fin que ingrese el usuario, la paginacion debe ser de 20 registros como maximo.

---

# Requisitos No Funcionales

## RNF-001 Responsive

La aplicación deberá funcionar correctamente en:

- Chrome Desktop
- Safari Desktop
- Safari iPhone
- Chrome Android

---

## RNF-002 Rendimiento

Las pantallas principales deberán cargarse en menos de dos segundos con una base de datos de hasta 10 000 movimientos.

---

## RNF-003 Seguridad

Los usuarios únicamente podrán acceder a su propia información.

---

## RNF-004 Disponibilidad

La aplicación deberá estar disponible desde cualquier navegador compatible sin necesidad de instalar software adicional.

---

# Reglas de Negocio

RN-001

Cada gasto pertenece a un único usuario.

RN-002

Cada ingreso pertenece a un único usuario.

RN-003

Cada categoría pertenece a un único usuario.

RN-004

Los montos siempre deberán ser mayores que cero.

RN-005

No se permitirán categorías duplicadas para un mismo usuario.

RN-006

Un gasto deberá pertenecer exactamente a una categoría.

RN-007

Un ingreso deberá pertenecer exactamente a una categoría.

RN-008

La fecha del movimiento es obligatoria.

RN-009

El mes y año financiero son calculados en base a la fecha del registro y es de tipo solo lectura.

Ejemplo:

Fecha de registro:
05/02/2026

Mes financiero:
Febrero

Año financiero:
2026

---

# Casos límite

- Registrar un gasto de S/ 0 → No permitido.
- Registrar un ingreso negativo → No permitido.
- Eliminar una categoría con movimientos → No permitido.
- Crear una categoría con el mismo nombre → No permitido.
- Registrar un gasto sin categoría → No permitido.

---

# Criterios de aceptación

Se considerará que el MVP está terminado cuando:

- Un usuario pueda iniciar sesión.
- Crear categorías.
- Registrar ingresos.
- Registrar gastos.
- Editarlos.
- Eliminarlos.
- Consultar un dashboard mensual.