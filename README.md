# Sistema de Verificación

## Descripción

Entorno de diagnóstico que valida el estado básico del sistema, incluyendo conectividad a internet y la versión de Python instalada.

## Arquitectura

```
sistema-verificacion/
├── README.md            # Documentación del proyecto
└── check_system.py      # Script principal de verificación
```

## Componentes

### check_system.py

Script de diagnóstico que ejecuta las siguientes validaciones:

1. **Versión de Python**: Detecta e informa la versión del intérprete en uso y verifica que sea 3.6 o superior.
2. **Conexión a internet**: Realiza una solicitud HTTP a un servidor público para confirmar conectividad de red.

Ambas verificaciones reportan su resultado con un estado claro de éxito o fallo.

## Uso

```bash
python check_system.py
```

## Requisitos

- Python 3.6 o superior
- No requiere dependencias externas (usa únicamente la biblioteca estándar)
