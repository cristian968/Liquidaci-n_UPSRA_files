import flet as ft
from logica import calcular_liquidacion, calcular_vacaciones, ESCALAS, CAT_NOMBRES, getEscala

def main(page: ft.Page):
    page.title = "Liquidación UPSRA"
    page.theme_mode = ft.ThemeMode.DARK
    page.bgcolor = "#0d0f14"
    page.padding = 16
    page.scroll = ft.ScrollMode.AUTO

    COLOR_SURFACE  = "#151820"
    COLOR_SURFACE2 = "#1c2030"
    COLOR_BORDER   = "#2a2f3f"
    COLOR_ACCENT   = "#f0b429"
    COLOR_GREEN    = "#3ecf8e"
    COLOR_RED      = "#e05252"
    COLOR_MUTED    = "#6b7280"
    COLOR_TEXT     = "#e8ecf0"

    def fmt(v):
        return f"${int(round(v)):,}".replace(",", ".")

    def lbl(texto):
        return ft.Text(texto, size=11, color=COLOR_MUTED, weight=ft.FontWeight.BOLD)

    def campo_tf(valor):
        return ft.TextField(
            value=str(valor),
            bgcolor=COLOR_SURFACE2,
            border_color=COLOR_BORDER,
            focused_border_color=COLOR_ACCENT,
            color=COLOR_TEXT,
            text_size=14,
            height=45,
        )

    def seccion(titulo):
        return ft.Row([
            ft.Text(titulo, size=11, color=COLOR_ACCENT, weight=ft.FontWeight.BOLD),
            ft.Container(height=1, expand=True, bgcolor=COLOR_BORDER),
        ], spacing=8, vertical_alignment=ft.CrossAxisAlignment.CENTER)

    def tarjeta(*controls):
        return ft.Container(
            content=ft.Column(list(controls), spacing=12),
            bgcolor=COLOR_SURFACE,
            border=ft.Border.all(1, COLOR_BORDER),
            border_radius=8,
            padding=16,
        )

    f_nombre      = campo_tf("")
    f_periodo     = ft.Dropdown(
        value="2026-06",
        options=[ft.dropdown.Option(k, ["Enero","Febrero","Marzo","Abril","Mayo","Junio"][int(k[-2:])-1] + " 2026") for k in ESCALAS.keys()],
        bgcolor=COLOR_SURFACE2, color=COLOR_TEXT,
        border_color=COLOR_BORDER, focused_border_color=COLOR_ACCENT,
    )
    f_categoria   = ft.Dropdown(
        value="vigilador_gral",
        options=[ft.dropdown.Option(k, v) for k, v in CAT_NOMBRES.items()],
        bgcolor=COLOR_SURFACE2, color=COLOR_TEXT,
        border_color=COLOR_BORDER, focused_border_color=COLOR_ACCENT,
    )
    f_antiguedad    = campo_tf("0")
    f_basico        = campo_tf("911650")
    f_presentismo   = ft.Dropdown(
        value="1",
        options=[ft.dropdown.Option("1","Sí — cobra presentismo"),
                 ft.dropdown.Option("0","No — faltó / llegó tarde")],
        bgcolor=COLOR_SURFACE2, color=COLOR_TEXT,
        border_color=COLOR_BORDER, focused_border_color=COLOR_ACCENT,
    )
    f_pres_monto    = campo_tf("165000")
    f_viaticos      = campo_tf("498000")
    f_snr           = campo_tf("70000")
    f_hs_normales   = campo_tf("200")
    f_hs_extra50    = campo_tf("0")
    f_hs_extra100   = campo_tf("0")
    f_hs_nocturnas  = campo_tf("0")
    f_hs_feriado    = campo_tf("0")
    f_otros_haberes = campo_tf("0")
    f_pct_jub       = campo_tf("11")
    f_pct_pami      = campo_tf("3")
    f_pct_os        = campo_tf("3")
    f_otros_desc    = campo_tf("0")

    resultado_col = ft.Column(visible=False, spacing=0)
    vac_col       = ft.Column(visible=False, spacing=0)

    def actualizar_escala(e=None):
        esc = getEscala(f_periodo.value, f_categoria.value)
        f_basico.value     = str(esc["basico"])
        f_pres_monto.value = str(esc["presentismo"])
        f_viaticos.value   = str(esc["viatico"])
        f_snr.value        = str(esc["snr"])
        page.update()

    f_categoria.on_change = actualizar_escala
    f_periodo.on_change   = actualizar_escala

    def fila_res(nombre, detalle, valor, color):
        return ft.Container(
            content=ft.Row([
                ft.Column([
                    ft.Text(nombre, size=13, color=COLOR_TEXT),
                    ft.Text(detalle, size=10, color=COLOR_MUTED) if detalle else ft.Container(height=0),
                ], spacing=2, expand=True),
                ft.Text(fmt(valor), size=14, color=color, weight=ft.FontWeight.W_500),
            ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
            padding=10,
            border=ft.Border.only(bottom=ft.BorderSide(1, COLOR_BORDER)),
        )

    def subtotal_fila(label, valor):
        return ft.Container(
            content=ft.Row([
                ft.Text(label, size=12, color=COLOR_MUTED),
                ft.Text(fmt(valor), size=12, color=COLOR_MUTED, weight=ft.FontWeight.BOLD),
            ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
            bgcolor=COLOR_SURFACE2,
            padding=10,
            border=ft.Border.only(bottom=ft.BorderSide(1, COLOR_BORDER)),
        )

    def header_sec(titulo):
        return ft.Container(
            content=ft.Text(titulo, size=11, color=COLOR_ACCENT, weight=ft.FontWeight.BOLD),
            bgcolor=COLOR_SURFACE2,
            padding=8,
        )

    def calcular(e):
        try:
            datos = {
                "nombre":           f_nombre.value or "Sin nombre",
                "periodo":          f_periodo.value,
                "cat":              f_categoria.value,
                "basico":           float(f_basico.value or 0),
                "antiguedad_anios": float(f_antiguedad.value or 0),
                "presentismo":      int(f_presentismo.value),
                "presentismo_monto":float(f_pres_monto.value or 0),
                "hs_normales":      float(f_hs_normales.value or 200),
                "hs_extra50":       float(f_hs_extra50.value or 0),
                "hs_extra100":      float(f_hs_extra100.value or 0),
                "hs_nocturnas":     float(f_hs_nocturnas.value or 0),
                "hs_feriado":       float(f_hs_feriado.value or 0),
                "viaticos":         float(f_viaticos.value or 0),
                "snr":              float(f_snr.value or 0),
                "otros_haberes":    float(f_otros_haberes.value or 0),
                "pct_jub":          float(f_pct_jub.value or 11) / 100,
                "pct_pami":         float(f_pct_pami.value or 3) / 100,
                "pct_os":           float(f_pct_os.value or 3) / 100,
                "otros_desc":       float(f_otros_desc.value or 0),
            }
            r = calcular_liquidacion(datos)
            meses = ['Enero','Febrero','Marzo','Abril','Mayo','Junio',
                     'Julio','Agosto','Septiembre','Octubre','Noviembre','Diciembre']
            anio, mes = datos["periodo"].split("-")
            mes_nombre = meses[int(mes)-1]
            cat_nombre = CAT_NOMBRES.get(datos["cat"], datos["cat"])

            filas = [
                ft.Container(
                    content=ft.Row([
                        ft.Column([
                            ft.Text("RECIBO DE SUELDO", size=16, weight=ft.FontWeight.BOLD, color=COLOR_TEXT),
                            ft.Text("CCT 507/07 · UPSRA–CAESI", size=11, color=COLOR_MUTED),
                        ]),
                        ft.Column([
                            ft.Text(datos["nombre"], size=13, weight=ft.FontWeight.BOLD, color=COLOR_TEXT),
                            ft.Text(cat_nombre, size=10, color=COLOR_MUTED),
                            ft.Text(f"{mes_nombre} {anio}", size=10, color=COLOR_MUTED),
                        ], horizontal_alignment=ft.CrossAxisAlignment.END),
                    ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                    bgcolor=COLOR_SURFACE2, padding=14,
                    border=ft.Border.only(bottom=ft.BorderSide(1, COLOR_BORDER)),
                ),
                header_sec("HABERES REMUNERATIVOS"),
                fila_res("Sueldo Básico", f"{int(r['hs_normales'])} hs", r["sueldo_basico_prop"], COLOR_GREEN),
            ]
            if r["monto_pres"]    > 0: filas.append(fila_res("Presentismo", "Adicional convenio", r["monto_pres"], COLOR_GREEN))
            if r["monto_ant"]     > 0: filas.append(fila_res("Antigüedad", f"{int(datos['antiguedad_anios'])} años", r["monto_ant"], COLOR_GREEN))
            if r["monto_extra50"] > 0: filas.append(fila_res("Horas Extra 50%", f"{r['hs_extra50']} hs", r["monto_extra50"], COLOR_GREEN))
            if r["monto_extra100"]> 0: filas.append(fila_res("Horas Extra 100%", f"{r['hs_extra100']} hs", r["monto_extra100"], COLOR_GREEN))
            if r["monto_nocturno"]> 0: filas.append(fila_res("Adic. Nocturnidad (Anexo F)", f"{r['hs_nocturnas']} hs × 0,1%", r["monto_nocturno"], COLOR_GREEN))
            if r["monto_feriado"] > 0: filas.append(fila_res("Feriados Trabajados", f"{r['hs_feriado']} hs", r["monto_feriado"], COLOR_GREEN))
            if r["otros_haberes"] > 0: filas.append(fila_res("Otros Haberes", "", r["otros_haberes"], COLOR_GREEN))
            filas.append(subtotal_fila("TOTAL REMUNERATIVO", r["total_rem"]))
            filas.append(header_sec("NO REMUNERATIVOS"))
            if r["viaticos"] > 0: filas.append(fila_res("Viáticos", "No Remunerativo", r["viaticos"], COLOR_MUTED))
            if r["snr"]      > 0: filas.append(fila_res("Suma No Remunerativa", "Acuerdo 2026", r["snr"], COLOR_MUTED))
            filas.append(subtotal_fila("TOTAL NO REMUNERATIVO", r["total_norem"]))
            filas.append(header_sec("DESCUENTOS"))
            if r["d_jub"]    > 0: filas.append(fila_res("Jubilación", f"{datos['pct_jub']*100:.0f}%", r["d_jub"], COLOR_RED))
            if r["d_pami"]   > 0: filas.append(fila_res("Ley 19032 (PAMI)", f"{datos['pct_pami']*100:.0f}%", r["d_pami"], COLOR_RED))
            if r["d_os"]     > 0: filas.append(fila_res("Obra Social", f"{datos['pct_os']*100:.0f}%", r["d_os"], COLOR_RED))
            if r["otros_desc"]>0: filas.append(fila_res("Otros Descuentos", "", r["otros_desc"], COLOR_RED))
            filas.append(subtotal_fila("TOTAL DESCUENTOS", r["total_desc"]))
            filas.append(ft.Container(
                content=ft.Row([
                    ft.Text("NETO A COBRAR", size=14, weight=ft.FontWeight.BOLD, color="#000000"),
                    ft.Text(fmt(r["neto"]), size=22, weight=ft.FontWeight.W_500, color="#000000"),
                ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                bgcolor=COLOR_ACCENT, padding=16,
            ))

            resultado_col.controls = [
                ft.Container(height=16),
                ft.Container(
                    content=ft.Column(filas, spacing=0),
                    bgcolor=COLOR_SURFACE,
                    border=ft.Border.all(1, COLOR_BORDER),
                    border_radius=8,
                    clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
                ),
            ]
            resultado_col.visible = True
            page.update()
        except Exception as ex:
            page.snack_bar = ft.SnackBar(ft.Text(f"Error: {ex}"), bgcolor=COLOR_RED)
            page.snack_bar.open = True
            page.update()

    def mostrar_vacaciones(e):
        try:
            datos = {
                "nombre":           f_nombre.value or "Sin nombre",
                "periodo":          f_periodo.value,
                "cat":              f_categoria.value,
                "basico":           float(f_basico.value or 0),
                "antiguedad_anios": float(f_antiguedad.value or 0),
                "presentismo":      int(f_presentismo.value),
                "presentismo_monto":float(f_pres_monto.value or 0),
            }
            r = calcular_vacaciones(datos)

            def fv(label, valor, color=COLOR_TEXT):
                return ft.Container(
                    content=ft.Row([
                        ft.Text(label, size=13, color=COLOR_TEXT, expand=True),
                        ft.Text(valor, size=13, color=color, weight=ft.FontWeight.BOLD),
                    ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                    padding=10,
                    border=ft.Border.only(bottom=ft.BorderSide(1, COLOR_BORDER)),
                )

            vac_col.controls = [
                ft.Container(height=16),
                ft.Container(
                    content=ft.Column([
                        ft.Container(
                            content=ft.Text("LIQUIDACIÓN DE VACACIONES", size=14,
                                            weight=ft.FontWeight.BOLD, color=COLOR_TEXT),
                            bgcolor=COLOR_SURFACE2, padding=14,
                            border=ft.Border.only(bottom=ft.BorderSide(1, COLOR_BORDER)),
                        ),
                        fv("Antigüedad", f"{int(datos['antiguedad_anios'])} años"),
                        fv("Días de vacaciones (LCT art.150)", f"{r['dias_vac']} días", COLOR_ACCENT),
                        fv("Base de cálculo", fmt(r["base_vac"])),
                        fv("Valor día (base ÷ 25)", fmt(r["valor_dia"])),
                        fv("Remuneración vacacional", fmt(r["remuneracion_vac"]), COLOR_GREEN),
                        fv("Adic. vacacional Acta 2026", fmt(r["adicional_total"]), COLOR_GREEN),
                        ft.Container(
                            content=ft.Row([
                                ft.Text("TOTAL VACACIONES", size=14, weight=ft.FontWeight.BOLD, color="#000000"),
                                ft.Text(fmt(r["total_vac"]), size=20, weight=ft.FontWeight.BOLD, color="#000000"),
                            ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                            bgcolor=COLOR_ACCENT, padding=16,
                        ),
                    ], spacing=0),
                    bgcolor=COLOR_SURFACE,
                    border=ft.Border.all(1, COLOR_BORDER),
                    border_radius=8,
                    clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
                ),
            ]
            vac_col.visible = True
            page.update()
        except Exception as ex:
            page.snack_bar = ft.SnackBar(ft.Text(f"Error: {ex}"), bgcolor=COLOR_RED)
            page.snack_bar.open = True
            page.update()

    page.add(
        ft.Container(
            content=ft.Column([
                ft.Text("Liquidación UPSRA", size=28, weight=ft.FontWeight.W_800, color=COLOR_ACCENT),
                ft.Text("Vigilancia Privada · CCT 507/07 · UPSRA–CAESI · Escala 2026",
                        size=12, color=COLOR_MUTED),
            ], spacing=4, horizontal_alignment=ft.CrossAxisAlignment.CENTER),
            padding=16,
        ),
        ft.Container(height=8),
        tarjeta(
            seccion("DATOS DEL EMPLEADO"),
            lbl("Apellido y Nombre"), f_nombre,
            ft.Row([
                ft.Column([lbl("Período"), f_periodo], spacing=4, expand=True),
                ft.Column([lbl("Antigüedad (años)"), f_antiguedad], spacing=4, expand=True),
            ], spacing=12),
            lbl("Categoría"), f_categoria,
            lbl("Sueldo Básico ($)"), f_basico,
        ),
        ft.Container(height=8),
        tarjeta(
            seccion("HORAS TRABAJADAS"),
            ft.Row([
                ft.Column([lbl("Hs. normales"), f_hs_normales], spacing=4, expand=True),
                ft.Column([lbl("Extra 50%"), f_hs_extra50], spacing=4, expand=True),
            ], spacing=12),
            ft.Row([
                ft.Column([lbl("Extra 100%"), f_hs_extra100], spacing=4, expand=True),
                ft.Column([lbl("Nocturnas"), f_hs_nocturnas], spacing=4, expand=True),
            ], spacing=12),
            ft.Row([
                ft.Column([lbl("En feriado"), f_hs_feriado], spacing=4, expand=True),
                ft.Column([lbl("Otros haberes"), f_otros_haberes], spacing=4, expand=True),
            ], spacing=12),
        ),
        ft.Container(height=8),
        tarjeta(
            seccion("ADICIONALES"),
            lbl("Presentismo"), f_presentismo,
            ft.Row([
                ft.Column([lbl("Monto Presentismo"), f_pres_monto], spacing=4, expand=True),
                ft.Column([lbl("Viáticos"), f_viaticos], spacing=4, expand=True),
            ], spacing=12),
            lbl("Suma No Remunerativa"), f_snr,
        ),
        ft.Container(height=8),
        tarjeta(
            seccion("DESCUENTOS"),
            ft.Row([
                ft.Column([lbl("Jubilación %"), f_pct_jub], spacing=4, expand=True),
                ft.Column([lbl("PAMI %"), f_pct_pami], spacing=4, expand=True),
                ft.Column([lbl("Obra Social %"), f_pct_os], spacing=4, expand=True),
            ], spacing=12),
            lbl("Otros descuentos ($)"), f_otros_desc,
        ),
        ft.Container(height=8),
        ft.ElevatedButton(
            "⚡  CALCULAR LIQUIDACIÓN",
            on_click=calcular,
            bgcolor=COLOR_ACCENT, color="#000000",
            width=float("inf"), height=50,
            style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=6)),
        ),
        ft.Container(height=8),
        ft.OutlinedButton(
            "🏖  CALCULAR VACACIONES",
            on_click=mostrar_vacaciones,
            width=float("inf"), height=50,
            style=ft.ButtonStyle(
                shape=ft.RoundedRectangleBorder(radius=6),
                side=ft.BorderSide(1, COLOR_GREEN),
                color=COLOR_GREEN,
            ),
        ),
        ft.Container(height=8),
        resultado_col,
        vac_col,
    )

ft.run(main)
