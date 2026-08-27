---
name: database-schema-validator
description: Validates SQL schema files for compliance before commits. Use this when the user modifies SQL files.
---
# Database Schema Validator Skill

## Goal
Asegurar que todas las tablas de PostgreSQL tengan clave primaria 'id' en snake_case y constraints explícitos antes de proceder con el despliegue.

## Instructions
1. Cuando el usuario modifique o cree archivos con extensión `.sql`, ejecuta el script de validación provisto usando el comando de consola:
   `python .agents/skills/database-schema-validator/scripts/validator.py <path_to_sql_file>`
2. Si el código de salida del script es `0`, el esquema es válido y puedes proceder.
3. Si el código de salida es `1`, reporta detalladamente los errores encontrados al usuario y detén la operación.
