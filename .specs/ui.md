# UI Specification

## Objetivo

Diseñar una interfaz moderna, minimalista y responsive para administrar ingresos y gastos personales.

La aplicación debe priorizar la rapidez al registrar movimientos y la facilidad para consultar la información financiera.

---

# Principios de Diseño

La interfaz debe seguir los siguientes principios:

- Minimalista
- Mobile First
- Responsive
- Fácil de utilizar con una sola mano en dispositivos móviles
- Consistente en todas las pantallas
- Accesible
- Sin elementos visuales innecesarios
- Priorizando el contenido sobre la decoración

---

# Estilo Visual

## Diseño

- Minimalista
- Espacios amplios
- Bordes redondeados
- Sombras suaves
- Tarjetas (Cards)
- Iconografía consistente

---

## Colores

### Primario

Azul

Utilizado para:

- Botones principales
- Links
- Indicadores positivos

---

### Secundario

Gris

Utilizado para:

- Fondos
- Bordes
- Texto secundario

---

### Estados

Éxito

Verde

Advertencia

Amarillo

Error

Rojo

Información

Azul

---

# Tipografía

Fuente moderna y fácil de leer.

Jerarquía:

- Título principal
- Subtítulo
- Texto normal
- Texto secundario

---

# Responsive

La aplicación deberá funcionar correctamente en:

- Chrome Desktop
- Edge
- Safari Desktop
- Safari iPhone
- Chrome Android

---

## Breakpoints

Mobile

Hasta 767 px

Tablet

768 px a 1023 px

Desktop

1024 px en adelante

---

# Layout General

Desktop

+-------------------------------------------------------------+
| Navbar                                                      |
+-------------+-----------------------------------------------+
| Sidebar     |                                               |
|             |               Contenido                       |
|             |                                               |
|             |                                               |
+-------------+-----------------------------------------------+

---

Mobile

+---------------------------+
| Navbar                    |
+---------------------------+
|                           |
|        Contenido          |
|                           |
+---------------------------+
| Bottom Navigation         |
+---------------------------+

---

# Fechas y Zona Horaria

Todas las fechas se almacenan en UTC en el backend.

En la interfaz, todas las fechas deberán mostrarse convertidas a la zona horaria local del navegador del usuario.

---

# Navegación

La aplicación tendrá las siguientes secciones:

- Dashboard
- Gastos
- Ingresos
- Categorías
- Configuración

---

# Pantallas

## Login

### Objetivo

Permitir que el usuario acceda a la aplicación.

### Componentes

- Logo
- Usuario
- Contraseña
- Botón Ingresar
- Mensaje de error

### Validaciones

Usuario o email obligatorio.

Contraseña obligatoria.

Mostrar mensaje si las credenciales son incorrectas.

Link a la pantalla de Registro (Sign up).

---

## Sign up

### Objetivo

Permitir que un nuevo usuario cree una cuenta.

### Componentes

- Logo
- Usuario
- Email
- Contraseña
- Confirmar contraseña
- Botón Crear cuenta
- Link a Login
- Mensaje de error

### Validaciones

Usuario obligatorio.

Email obligatorio y con formato válido.

Contraseña obligatoria.

Confirmar contraseña debe coincidir.

Mostrar mensaje si el usuario o email ya existen.

---

## Dashboard

### Objetivo

Mostrar un resumen financiero.

### Componentes

Tarjetas — Mes actual (mes calendario actual, independiente del filtro de período)

- Ingresos del mes
- Gastos del mes
- Balance del mes

Tarjetas — Período seleccionado

- Ingresos del período
- Gastos del período

Indicadores (KPIs)

- Variación porcentual de gastos respecto al mes anterior
- Categoría y monto del mayor gasto del mes actual
- Categoría y monto del mayor gasto del mes anterior

Gráficos (en función del período seleccionado)

- Gastos por categoría acumulados
- Evolución mensual
- Ingresos vs Gastos

Tabla

Últimos movimientos.

Filtros

- Fecha de inicio (calendario)
- Fecha de fin (calendario)

Por defecto el filtro debe estar preseleccionado mostrando los últimos 6 meses.

Las tarjetas de "Mes actual" e Indicadores se calculan siempre sobre el mes calendario en curso (y el anterior, para la comparación), independientemente del filtro. Las tarjetas de "Período seleccionado", los gráficos y el botón de descarga de reporte se calculan en función del rango de fechas seleccionado.

Botón

Descargar reporte (ver RF-015). Genera un Excel con los movimientos del rango de fechas seleccionado.

---

## Gastos

### Objetivo

Administrar los gastos.

### Componentes

Botón

Nuevo gasto

Tabla

Columnas

- Fecha
- Categoría
- Descripción
- Monto
- Acciones

Acciones

- Editar
- Eliminar

Filtros

- Fecha de inicio (calendario)
- Fecha de fin (calendario)
- Categoría

La consulta de gastos se realiza en función de la fecha de inicio y la fecha de fin ingresadas por el usuario, con paginación de máximo 20 registros por página.

---

## Registrar Gasto

Campos

Fecha

Mes financiero (solo lectura, calculado a partir de la fecha)

Año financiero (solo lectura, calculado a partir de la fecha)

Categoría

Monto

Descripción

Botones

Guardar

Cancelar

Validaciones

Monto mayor que cero.

Categoría obligatoria.

Fecha obligatoria.

---

## Editar Gasto

Debe utilizar el mismo formulario de registro.

Los datos existentes deberán cargarse automáticamente.

---

## Eliminar Gasto

Antes de eliminar deberá mostrarse un cuadro de confirmación.

---

## Ingresos

La pantalla tendrá exactamente el mismo comportamiento que Gastos.

---

## Categorías

Lista de categorías.

Botón

Nueva categoría

Cada registro mostrará

- Nombre
- Tipo
- Color
- Icono

Acciones

- Editar
- Eliminar

---

## Crear Categoría

Campos

Nombre

Tipo

Color

Icono

Botones

Guardar

Cancelar

---

## Configuración

Información del usuario.

Cambio de contraseña.

### Cambio de contraseña

Campos

Contraseña actual

Nueva contraseña

Confirmar nueva contraseña

Botones

Guardar

Cancelar

Validaciones

Todos los campos obligatorios.

Confirmar nueva contraseña debe coincidir.

Mostrar mensaje si la contraseña actual es incorrecta.

Cerrar sesión.

---

# Componentes Reutilizables

La aplicación deberá utilizar componentes reutilizables.

## Botones

Tipos

- Primario
- Secundario
- Peligro
- Texto

---

## Inputs

Tipos

- Texto
- Password
- Número
- Fecha
- Select
- TextArea

---

## Cards

Utilizadas para:

- Dashboard
- Indicadores
- Formularios

---

## Tablas

Todas las tablas deberán soportar:

- Ordenamiento
- Paginación (máximo 20 registros por página)
- Estado vacío
- Scroll horizontal en móviles

---

## Modales

Utilizados para:

- Confirmaciones
- Eliminaciones
- Mensajes

---

## Toast

Mostrar mensajes para:

- Registro exitoso
- Actualización exitosa
- Eliminación
- Error

---

## Loader

Mostrar indicador de carga cuando:

- Se consulta información
- Se guarda información
- Se actualiza información

---

# Estados Vacíos

Cuando no existan registros deberá mostrarse un mensaje amigable.

Ejemplo

"No existen gastos registrados para este mes."

---

# Estados de Error

Mostrar mensajes claros.

Ejemplos

"No fue posible guardar el gasto."

"Revise su conexión e intente nuevamente."

---

# Accesibilidad

Todos los formularios deberán ser utilizables mediante teclado.

Los botones deberán tener etiquetas descriptivas.

Los colores no serán el único medio para transmitir información.

---

# Experiencia de Usuario

Registrar un gasto no debería tomar más de 10 segundos.

Registrar un ingreso no debería tomar más de 10 segundos.

Las acciones más frecuentes deberán requerir el menor número posible de clics.

---

# Futuras Mejoras

- Modo oscuro.
- Dashboard personalizable.
- Drag & Drop de widgets.
- Exportación a Excel.
- Exportación a PDF.
- Adjuntar comprobantes.
- PWA instalable.
- Notificaciones.
- Exportacion a excel

---

# Decisiones

- Diseño Mobile First.
- Interfaz minimalista.
- Navegación mediante Sidebar en escritorio.
- Navegación inferior en dispositivos móviles.
- Uso de tarjetas para mostrar indicadores.
- Uso de tablas para administrar registros.
- Formularios reutilizables para crear y editar.
- Confirmación obligatoria antes de eliminar registros.
- Mensajes Toast para todas las operaciones.
- Componentes reutilizables para mantener consistencia visual.