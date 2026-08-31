---
name: api-security-checker
description: Validates FastAPI endpoints for cursor pagination and secure database sessions. Use this before merging changes in backend/app/.
---

# API Security Checker Skill

## Goal

Asegurar que todas las rutas GET que manejan series temporales implementen paginación por cursor y límites estrictos.

## Instructions

1. Ejecuta el script de auditoría provisto usando `run_command`:
   `python .agents/skills/api-security-checker/scripts/audit_endpoints.py backend/app/main.py`
2. Si el código de salida es `0`, el endpoint cumple con los estándares. Si es `1`, reporta las vulnerabilidades detectadas.
