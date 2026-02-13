import sys
import urllib.request
import urllib.error


def check_python_version():
    version = sys.version
    major, minor = sys.version_info.major, sys.version_info.minor
    print(f"[INFO] Version de Python: {version}")

    if major >= 3 and minor >= 6:
        print(f"[OK] Python {major}.{minor} cumple el requisito minimo (3.6+)")
        return True
    else:
        print(f"[FALLO] Python {major}.{minor} no cumple el requisito minimo (3.6+)")
        return False


def check_internet_connection():
    url = "http://www.google.com"
    timeout = 5
    print(f"[INFO] Verificando conexion a internet ({url}) ...")

    try:
        urllib.request.urlopen(url, timeout=timeout)
        print("[OK] Conexion a internet disponible")
        return True
    except urllib.error.URLError as e:
        print(f"[FALLO] Sin conexion a internet: {e.reason}")
        return False
    except Exception as e:
        print(f"[FALLO] Error inesperado al verificar conexion: {e}")
        return False


def main():
    print("=" * 50)
    print("   SISTEMA DE VERIFICACION DEL ENTORNO")
    print("=" * 50)
    print()

    results = []

    print("--- Verificacion de Python ---")
    results.append(check_python_version())
    print()

    print("--- Verificacion de Internet ---")
    results.append(check_internet_connection())
    print()

    print("=" * 50)
    if all(results):
        print("[RESULTADO] Todas las verificaciones pasaron correctamente.")
    else:
        print("[RESULTADO] Algunas verificaciones fallaron. Revise los detalles.")
    print("=" * 50)


if __name__ == "__main__":
    main()
