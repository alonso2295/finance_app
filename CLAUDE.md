# Instrucciones para Claude Code

## Objetivo

Este proyecto utiliza Specification Driven Development (SDD).

Antes de implementar cualquier funcionalidad debes revisar los documentos ubicados en la carpeta `.specs`.

Los documentos son la única fuente de verdad (Single Source of Truth).

## Documentos

.specs/
├── vision.md
├── requirements.md
├── architecture.md
├── database.md
└── ui.md

## Reglas

- Nunca implementes una funcionalidad que no esté especificada.
- Si una especificación es ambigua, pregunta antes de escribir código.
- No cambies la arquitectura definida.
- No agregues nuevas dependencias sin justificarlo.
- Sigue la estructura de carpetas definida en architecture.md.
- Sigue las reglas de UI definidas en ui.md.
- Sigue el modelo de datos definido en database.md.
- Sigue los requisitos definidos en requirements.md.

## Flujo de trabajo

Para cada funcionalidad:

1. Leer los documentos relevantes.
2. Explicar el plan de implementación.
3. Esperar aprobación si el cambio afecta la arquitectura.
4. Implementar.
5. Crear pruebas.
6. Verificar que cumple la especificación.