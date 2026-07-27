# Database Design

## Objetivo

La aplicación almacenará toda la información relacionada con los usuarios, sus ingresos, gastos y categorías de forma segura, consistente y escalable.

La base de datos deberá garantizar el aislamiento entre usuarios, de forma que cada usuario únicamente pueda acceder a su propia información.

---

# Motor de Base de Datos

- PostgreSQL
- Hospedado en Supabase

---

# Convenciones

Todas las tablas deberán cumplir las siguientes reglas:

- La clave primaria será UUID.
- Todas las tablas tendrán:
  - id
  - created_at
  - updated_at
- Las fechas se almacenarán en UTC.
- No se permitirá información huérfana.
- Todas las relaciones utilizarán Foreign Keys.

---

# Entidades

## Usuario

Representa una persona que utiliza la aplicación.

### Campos

| Campo | Tipo | Obligatorio | Descripción |
|---------|------|-------------|-------------|
| id | UUID | Sí | Identificador único |
| username | String | Sí | Usuario para iniciar sesión |
| email | String | Sí | Correo electrónico |
| password_hash | String | Sí | Contraseña cifrada |
| created_at | Timestamp | Sí | Fecha de creación |
| updated_at | Timestamp | Sí | Última actualización |

---

## Categoría

Representa un tipo de ingreso o gasto.

Cada usuario administra sus propias categorías.

Ejemplos:

- Sueldo
- Freelance
- Luz
- Agua
- Internet

### Campos

| Campo | Tipo |
|---------|------|
| id | UUID |
| user_id | UUID |
| name | String |
| type | Enum |
| color | String |
| icon | String |
| created_at | Timestamp |
| updated_at | Timestamp |

### Valores permitidos

type

- INCOME
- EXPENSE

---

## Ingreso

Representa un ingreso económico.

### Campos

| Campo | Tipo |
|---------|------|
| id | UUID |
| user_id | UUID |
| category_id | UUID |
| amount | Decimal(12,2) |
| description | Text |
| transaction_date | Date |
| financial_month | Integer |
| financial_year | Integer |
| created_at | Timestamp |
| updated_at | Timestamp |

---

## Gasto

Representa un gasto económico.

### Campos

| Campo | Tipo |
|---------|------|
| id | UUID |
| user_id | UUID |
| category_id | UUID |
| amount | Decimal(12,2) |
| description | Text |
| transaction_date | Date |
| financial_month | Integer |
| financial_year | Integer |
| created_at | Timestamp |
| updated_at | Timestamp |

---

# Relaciones

Usuario

1 ---- N Categorías

Usuario

1 ---- N Gastos

Usuario

1 ---- N Ingresos

Categoría

1 ---- N Gastos

Categoría

1 ---- N Ingresos

---

# Restricciones

## Usuario

- username debe ser único.
- email debe ser único.

---

## Categorías

- El nombre debe ser único por usuario y por tipo.

Ejemplo válido

Usuario A

- Luz
- Agua

Usuario B

- Luz
- Agua

Usuario A

Ingreso

- Sueldo

Usuario A

Gasto

- Sueldo

(permitido porque son distintos tipos)

---

## Gastos

- amount > 0
- category_id obligatorio
- transaction_date obligatoria
- financial_month obligatorio
- financial_year obligatorio

---

## Ingresos

- amount > 0
- transaction_date obligatoria
- category_id obligatorio
- financial_month obligatorio
- financial_year obligatorio

---

# Índices

Crear índices para:

Usuarios

- username
- email

Categorías

- user_id
- type

Ingresos

- user_id
- transaction_date
- financial_year
- financial_month
- category_id

Gastos

- user_id
- transaction_date
- financial_year
- financial_month
- category_id

---

# Reglas de Negocio

## Usuario

Un usuario únicamente puede visualizar su propia información.

---

## Categorías

Cada categoría pertenece a un único usuario.

---

## Gastos

Todo gasto pertenece exactamente a:

- un usuario
- una categoría

---

## Ingresos

Todo ingreso pertenece exactamente a:

- un usuario
- una categoría

---

# Integridad Referencial

No se podrá registrar:

- un gasto sin usuario
- un gasto sin categoría
- un ingreso sin usuario
- un ingreso sin categoría

---

No se podrá eliminar una categoría que tenga movimientos asociados.

---

# Diagrama ER

Usuario

├── Categorías

│       ├── Ingresos

│       └── Gastos

---

# Datos Iniciales

Al crear un usuario se crearán automáticamente las siguientes categorías.

## Ingresos

- Sueldo

## Gastos

- Alimentación
- Transporte
- Vivienda
- Luz
- Agua
- Internet
- Teléfono
- Salud
- Educación
- Entretenimiento
- Otros

El usuario podrá modificarlas o eliminarlas posteriormente.

---

# Consideraciones Futuras

El diseño debe permitir agregar posteriormente:

- Presupuestos mensuales
- Cuentas bancarias
- Tarjetas de crédito
- Métodos de pago
- Gastos recurrentes
- Adjuntos (boletas, facturas)
- Etiquetas (Tags)
- Exportación a Excel
- Múltiples monedas

---

# Decisiones

- PostgreSQL será el motor de base de datos.
- UUID será la clave primaria de todas las tablas.
- Todas las fechas se almacenarán en UTC.
- Los montos utilizarán Decimal(12,2).
- Las categorías serán independientes por usuario.
- La aplicación utilizará integridad referencial mediante Foreign Keys.
- El modelo fue diseñado para soportar nuevas funcionalidades sin modificar la estructura principal.