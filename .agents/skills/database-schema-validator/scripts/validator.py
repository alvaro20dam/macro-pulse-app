import sys
import re

def validate_sql(file_path):
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()

        # Validación simple de ejemplo: verificar presencia de ID en snake_case
        if "id" not in content.lower() and "primary key" not in content.lower():
            print(f"Error de Validación: El archivo {file_path} no define una clave primaria explícita.")
            sys.exit(1)

        print(f"Éxito: El esquema SQL en {file_path} cumple con los estándares corporativos.")
        sys.exit(0)
    except Exception as e:
        print(f"Error leyendo el archivo: {e}")
        sys.exit(1)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Uso: python validator.py <ruta_archivo_sql>")
        sys.exit(1)
    validate_sql(sys.argv[1])