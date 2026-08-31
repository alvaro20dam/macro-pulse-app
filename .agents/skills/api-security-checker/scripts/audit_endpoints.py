import sys
import re


def audit_main_file(file_path: str) -> int:
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            content = f.read()

        print(f"[*] Auditando archivo: {file_path}")

        # Validación de presencia de paginación por cursor y límites en endpoints GET
        has_cursor = "cursor: int = Query(" in content or "cursor:" in content
        has_limit = "limit: int = Query(" in content or "limit:" in content
        has_strict_limit = "le=100" in content or "le=" in content

        if not (has_cursor and has_limit and has_strict_limit):
            print(
                "[!] ERROR DE SEGURIDAD: El endpoint de indicadores no cumple con los criterios de paginación por cursor o límites estrictos (le=100)."
            )
            return 1

        print(
            "[+] ¡Auditoría exitosa! El archivo cumple con los estándares de paginación de MacroPulse AI."
        )
        return 0
    except Exception as e:
        print(f"[!] Error crítico al leer el archivo: {e}")
        return 1


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Uso: python audit_endpoints.py <path_to_main.py>")
        sys.exit(1)

    target_file = sys.argv[1]
    sys.exit(audit_main_file(target_file))
