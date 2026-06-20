# logica.py — Lógica de liquidación UPSRA
# CCT 507/07 · Acta Acuerdo 2026

# ── ESCALAS SALARIALES ACTA 2026 ──────────────────────────────────────────
ESCALAS = {
    "2026-01": {
        "vigilador_gral":      {"basico": 867200,  "presentismo": 165000, "viatico": 473800, "snr": 10000},
        "vigilador_bombero":   {"basico": 923700,  "presentismo": 178900, "viatico": 473800, "snr": 10000},
        "administrativo":      {"basico": 949700,  "presentismo": 186100, "viatico": 473800, "snr": 10000},
        "vigilador_principal": {"basico": 978900,  "presentismo": 193100, "viatico": 473800, "snr": 10000},
        "verificacion_eventos":{"basico": 923700,  "presentismo": 178900, "viatico": 473800, "snr": 10000},
        "operador_monitoreo":  {"basico": 923700,  "presentismo": 178900, "viatico": 473800, "snr": 10000},
        "guia_tecnico":        {"basico": 949700,  "presentismo": 186100, "viatico": 473800, "snr": 10000},
        "instalador_sist":     {"basico": 978900,  "presentismo": 193100, "viatico": 473800, "snr": 10000},
        "controlador_adm":     {"basico": 867200,  "presentismo": 165000, "viatico": 473800, "snr": 10000},
    },
    "2026-02": {
        "vigilador_gral":      {"basico": 876000,  "presentismo": 165000, "viatico": 473800, "snr": 25000},
        "vigilador_bombero":   {"basico": 933600,  "presentismo": 178900, "viatico": 473800, "snr": 25000},
        "administrativo":      {"basico": 960200,  "presentismo": 186100, "viatico": 473800, "snr": 25000},
        "vigilador_principal": {"basico": 989900,  "presentismo": 193100, "viatico": 473800, "snr": 25000},
        "verificacion_eventos":{"basico": 933600,  "presentismo": 178900, "viatico": 473800, "snr": 25000},
        "operador_monitoreo":  {"basico": 933600,  "presentismo": 178900, "viatico": 473800, "snr": 25000},
        "guia_tecnico":        {"basico": 960200,  "presentismo": 186100, "viatico": 473800, "snr": 25000},
        "instalador_sist":     {"basico": 989900,  "presentismo": 193100, "viatico": 473800, "snr": 25000},
        "controlador_adm":     {"basico": 876000,  "presentismo": 165000, "viatico": 473800, "snr": 25000},
    },
    "2026-03": {
        "vigilador_gral":      {"basico": 884800,  "presentismo": 165000, "viatico": 473800, "snr": 25000},
        "vigilador_bombero":   {"basico": 942900,  "presentismo": 178900, "viatico": 473800, "snr": 25000},
        "administrativo":      {"basico": 969700,  "presentismo": 186100, "viatico": 473800, "snr": 25000},
        "vigilador_principal": {"basico": 999800,  "presentismo": 193100, "viatico": 473800, "snr": 25000},
        "verificacion_eventos":{"basico": 942900,  "presentismo": 178900, "viatico": 473800, "snr": 25000},
        "operador_monitoreo":  {"basico": 942900,  "presentismo": 178900, "viatico": 473800, "snr": 25000},
        "guia_tecnico":        {"basico": 969700,  "presentismo": 186100, "viatico": 473800, "snr": 25000},
        "instalador_sist":     {"basico": 999800,  "presentismo": 193100, "viatico": 473800, "snr": 25000},
        "controlador_adm":     {"basico": 884800,  "presentismo": 165000, "viatico": 473800, "snr": 25000},
    },
    "2026-04": {
        "vigilador_gral":      {"basico": 893650,  "presentismo": 165000, "viatico": 480500, "snr": 25000},
        "vigilador_bombero":   {"basico": 952400,  "presentismo": 178900, "viatico": 480500, "snr": 25000},
        "administrativo":      {"basico": 979500,  "presentismo": 186100, "viatico": 480500, "snr": 25000},
        "vigilador_principal": {"basico": 1010300, "presentismo": 193100, "viatico": 480500, "snr": 25000},
        "verificacion_eventos":{"basico": 952400,  "presentismo": 178900, "viatico": 480500, "snr": 25000},
        "operador_monitoreo":  {"basico": 952400,  "presentismo": 178900, "viatico": 480500, "snr": 25000},
        "guia_tecnico":        {"basico": 979500,  "presentismo": 186100, "viatico": 480500, "snr": 25000},
        "instalador_sist":     {"basico": 1010300, "presentismo": 193100, "viatico": 480500, "snr": 25000},
        "controlador_adm":     {"basico": 893650,  "presentismo": 165000, "viatico": 480500, "snr": 25000},
    },
    "2026-05": {
        "vigilador_gral":      {"basico": 902600,  "presentismo": 165000, "viatico": 487000, "snr": 30000},
        "vigilador_bombero":   {"basico": 962300,  "presentismo": 178900, "viatico": 487000, "snr": 30000},
        "administrativo":      {"basico": 989800,  "presentismo": 186100, "viatico": 487000, "snr": 30000},
        "vigilador_principal": {"basico": 1020600, "presentismo": 193100, "viatico": 487000, "snr": 30000},
        "verificacion_eventos":{"basico": 962300,  "presentismo": 178900, "viatico": 487000, "snr": 30000},
        "operador_monitoreo":  {"basico": 962300,  "presentismo": 178900, "viatico": 487000, "snr": 30000},
        "guia_tecnico":        {"basico": 989800,  "presentismo": 186100, "viatico": 487000, "snr": 30000},
        "instalador_sist":     {"basico": 1020600, "presentismo": 193100, "viatico": 487000, "snr": 30000},
        "controlador_adm":     {"basico": 902600,  "presentismo": 165000, "viatico": 487000, "snr": 30000},
    },
    "2026-06": {
        "vigilador_gral":      {"basico": 911650,  "presentismo": 165000, "viatico": 498000, "snr": 70000},
        "vigilador_bombero":   {"basico": 974100,  "presentismo": 178900, "viatico": 498000, "snr": 70000},
        "administrativo":      {"basico": 1003000, "presentismo": 186100, "viatico": 498000, "snr": 70000},
        "vigilador_principal": {"basico": 1035200, "presentismo": 193100, "viatico": 498000, "snr": 70000},
        "verificacion_eventos":{"basico": 974100,  "presentismo": 178900, "viatico": 498000, "snr": 70000},
        "operador_monitoreo":  {"basico": 974100,  "presentismo": 178900, "viatico": 498000, "snr": 70000},
        "guia_tecnico":        {"basico": 1003000, "presentismo": 186100, "viatico": 498000, "snr": 70000},
        "instalador_sist":     {"basico": 1035200, "presentismo": 193100, "viatico": 498000, "snr": 70000},
        "controlador_adm":     {"basico": 911650,  "presentismo": 165000, "viatico": 498000, "snr": 70000},
    },
}

CAT_NOMBRES = {
    "vigilador_gral":       "Vigilador General",
    "vigilador_bombero":    "Vigilador Bombero",
    "administrativo":       "Administrativo",
    "vigilador_principal":  "Vigilador Principal",
    "verificacion_eventos": "Verificación de Eventos",
    "operador_monitoreo":   "Operador de Monitoreo",
    "guia_tecnico":         "Guía Técnico",
    "instalador_sist":      "Instalador Sist. Electrónicos",
    "controlador_adm":      "Controlador Admisión y Permanencia Gral.",
}

# Adicional vacacional Acta 2026 Cláusula Cuarta
ADICIONAL_VAC = [
    {"desde": "2026-01-01", "hasta": "2026-03-31", "monto": 18952},
    {"desde": "2026-04-01", "hasta": "2026-04-30", "monto": 19220},
    {"desde": "2026-05-01", "hasta": "2026-05-31", "monto": 19480},
    {"desde": "2026-06-01", "hasta": "2099-12-31", "monto": 19920},
]


def getEscala(periodo: str, cat: str) -> dict:
    escala = ESCALAS.get(periodo, ESCALAS["2026-06"])
    return escala.get(cat, escala["vigilador_gral"])


def calcular_liquidacion(d: dict) -> dict:
    """
    Calcula la liquidación completa según CCT 507/07 y Acta 2026.
    Nocturnidad: Anexo F Cláusula Octava — 0,1% del básico por hora nocturna.
    """
    basico          = d["basico"]
    antiguedad_anios= d["antiguedad_anios"]
    pct_ant         = min(antiguedad_anios, 25) / 100
    monto_ant       = basico * pct_ant

    monto_pres      = d["presentismo_monto"] if d["presentismo"] else 0
    vh              = (basico + monto_pres + monto_ant) / 200

    hs_normales     = d["hs_normales"]
    hs_extra50      = d["hs_extra50"]
    hs_extra100     = d["hs_extra100"]
    hs_nocturnas    = d["hs_nocturnas"]
    hs_feriado      = d["hs_feriado"]

    sueldo_basico_prop = basico * (hs_normales / 200)
    monto_extra50      = vh * 1.5 * hs_extra50
    monto_extra100     = vh * 2.0 * hs_extra100
    # Anexo F CCT 507/07 — 0,1% del básico por hora nocturna
    monto_nocturno     = basico * 0.001 * hs_nocturnas
    monto_feriado      = vh * hs_feriado
    otros_haberes      = d["otros_haberes"]

    total_rem = (sueldo_basico_prop + monto_pres + monto_ant +
                 monto_extra50 + monto_extra100 + monto_nocturno +
                 monto_feriado + otros_haberes)
    total_norem = d["viaticos"] + d["snr"]

    d_jub  = total_rem * d["pct_jub"]
    d_pami = total_rem * d["pct_pami"]
    d_os   = total_rem * d["pct_os"]
    otros_desc = d["otros_desc"]
    total_desc = d_jub + d_pami + d_os + otros_desc

    neto = total_rem + total_norem - total_desc

    return {
        "hs_normales": hs_normales, "hs_extra50": hs_extra50,
        "hs_extra100": hs_extra100, "hs_nocturnas": hs_nocturnas,
        "hs_feriado": hs_feriado,
        "sueldo_basico_prop": sueldo_basico_prop,
        "monto_pres": monto_pres, "monto_ant": monto_ant,
        "monto_extra50": monto_extra50, "monto_extra100": monto_extra100,
        "monto_nocturno": monto_nocturno, "monto_feriado": monto_feriado,
        "otros_haberes": otros_haberes,
        "viaticos": d["viaticos"], "snr": d["snr"],
        "total_rem": total_rem, "total_norem": total_norem,
        "d_jub": d_jub, "d_pami": d_pami, "d_os": d_os,
        "otros_desc": otros_desc, "total_desc": total_desc,
        "neto": neto, "vh": vh,
    }


def calcular_vacaciones(d: dict) -> dict:
    """
    Calcula la liquidación de vacaciones según LCT art.150 y Acta 2026 Cláusula Cuarta.
    """
    basico          = d["basico"]
    antiguedad_anios= d["antiguedad_anios"]
    pct_ant         = min(antiguedad_anios, 25) / 100
    monto_ant       = basico * pct_ant
    monto_pres      = d["presentismo_monto"] if d["presentismo"] else 0

    # Días según LCT art.150
    if antiguedad_anios < 5:
        dias_vac = 14
    elif antiguedad_anios < 10:
        dias_vac = 21
    elif antiguedad_anios < 20:
        dias_vac = 28
    else:
        dias_vac = 35

    base_vac        = basico + monto_pres + monto_ant
    valor_dia       = base_vac / 25  # Art.33 CCT
    remuneracion_vac= valor_dia * dias_vac

    # Adicional vacacional Acta 2026
    periodo_date    = d["periodo"] + "-01"
    adicional_dia   = 19920
    for p in ADICIONAL_VAC:
        if p["desde"] <= periodo_date <= p["hasta"]:
            adicional_dia = p["monto"]
            break

    dias_adic       = min(dias_vac, 21)  # tope 21 días
    adicional_total = adicional_dia * dias_adic
    total_vac       = remuneracion_vac + adicional_total

    return {
        "dias_vac": dias_vac, "base_vac": base_vac,
        "valor_dia": valor_dia, "remuneracion_vac": remuneracion_vac,
        "adicional_dia": adicional_dia, "adicional_total": adicional_total,
        "total_vac": total_vac,
    }
