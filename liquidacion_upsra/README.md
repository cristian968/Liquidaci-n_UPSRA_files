# Liquidación UPSRA

App de liquidación de sueldos para el sector de Vigilancia Privada.

**CCT 507/07 · UPSRA–CAESI · Escala 2026**

## Características

- Liquidación completa con todas las categorías del CCT 507/07
- Escalas salariales Acta Acuerdo 2026 (enero–junio)
- Adicional por nocturnidad según **Anexo F, Cláusula Octava** (0,1% del básico por hora)
- Descuentos: Jubilación 11%, Ley 19032 3%, Obra Social 3%
- Cálculo de vacaciones según LCT art.150 + Adicional vacacional Acta 2026
- App Android nativa con Flet (Python + Flutter)

## Estructura

```
liquidacion_upsra/
├── main.py              # Interfaz gráfica (Flet)
├── logica.py            # Lógica de cálculo
├── requirements.txt     # Dependencias Python
├── pubspec.yaml         # Config Flutter/Flet
└── .github/
    └── workflows/
        └── build_apk.yml  # CI/CD — genera APK automáticamente
```

## Correr en modo escritorio

```bash
pip install flet
python main.py
```

## Generar APK manualmente

```bash
pip install flet
flet build apk
```

## CI/CD

Cada push a `main` genera automáticamente una APK disponible en:
**Actions → Build APK → Artifacts**

## Categorías incluidas

- Vigilador General
- Vigilador Bombero
- Administrativo
- Vigilador Principal
- Verificación de Eventos
- Operador de Monitoreo
- Guía Técnico
- Instalador Sist. Electrónicos
- Controlador Admisión y Permanencia Gral.
