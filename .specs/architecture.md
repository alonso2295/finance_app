# Arquitectura

## Tipo de aplicación

La aplicación seguirá una arquitectura Cliente-Servidor.

---

## Backend

Python

FastAPI

---

## Frontend

React

Vite

Tailwind CSS

---

## Base de datos

PostgreSQL

---

## API

REST

---

## Autenticación

JWT

---

## Hosting

Frontend: Vercel

Backend: Render

Base de datos: Supabase

# Estructura

backend/
frontend/

# API

La comunicación entre frontend y backend será mediante REST.

Las respuestas estarán en formato JSON.

Todas las rutas estarán protegidas mediante JWT excepto login.

# Autenticacion

El usuario iniciará sesión mediante usuario y contraseña.

El backend devolverá un JWT.

El frontend almacenará el token en una cookie HttpOnly.


# Diseño 

El frontend será responsive.

Mobile First.

Se utilizará Tailwind CSS.

Modo claro inicialmente.

Modo oscuro en futuras versiones.

# Calidad

El código seguirá:

- Clean Architecture
- SOLID
- DRY


## Decisiones

- Backend: FastAPI
- Frontend: React
- Base de datos: PostgreSQL
- API REST
- JWT