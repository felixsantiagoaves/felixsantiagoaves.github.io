# Hoja A4 de la base triangular (prisma). Cara B (visible) en crema; el resto blanco; solapa abajo.
# uso: python3 gen_base.py salida.pdf
import sys
from playwright.sync_api import sync_playwright
F=95; FL=12            # caras de 95 mm + solapa de 12 mm (3*95+12=297)
CR='#f3ece1'           # crema del calendario (mismo de las hojas)
G='#c9c9c9'            # gris muy claro para pliegues y rótulos
yA=0; yB=F; yC=2*F; yS=3*F   # inicio de cara A, B, C y solapa
html=f'''<!doctype html><meta charset=utf-8><style>
@page{{size:210mm 297mm;margin:0}}*{{box-sizing:border-box;margin:0}}
body{{width:210mm;height:297mm;background:#fff;position:relative;font-family:Helvetica,Arial,sans-serif;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
.b{{position:absolute;left:0;top:{yB}mm;width:210mm;height:{F}mm;background:{CR}}}
.ln{{position:absolute;left:0;width:210mm;border-top:.12mm solid {G}}}
.tk{{position:absolute;width:5mm;border-top:.2mm solid #b5b5b5}}
.t{{position:absolute;left:8mm;font-size:2.3mm;letter-spacing:.25em;text-transform:uppercase;color:{G}}}
.d{{position:absolute;width:12mm;border-top:.12mm solid {G}}}
</style>
<div class=b></div>
'''
for y in (yB,yC,yS):
    html+=f'<div class=ln style="top:{y}mm"></div><div class=tk style="top:{y}mm;left:0"></div><div class=tk style="top:{y}mm;right:0"></div>'
html+=f'''<div class=t style="top:{yA+4}mm">Cara A · atrás</div>
<div class=t style="top:{yC+4}mm">Cara C · apoyo</div>
<div class=t style="top:{yS+4.2}mm">Solapa · pegar por dentro, bajo el borde de la cara A</div>
<div class=t style="top:{yS+FL+1}mm;display:none"></div>
<div class=d style="top:{yS+FL/2-6}mm;left:-3mm;transform:rotate(-45deg);transform-origin:left;display:none"></div>'''
# cortes diagonales de las esquinas de la solapa (marcas sutiles): 45 grados, 8 mm
html+=f'<svg style="position:absolute;left:0;top:{yS}mm" width="210mm" height="{FL}mm" viewBox="0 0 210 {FL}"><g stroke="#b5b5b5" stroke-width=".2" fill="none"><path d="M0 {FL-8}L8 {FL}"/><path d="M210 {FL-8}L202 {FL}"/></g></svg>'
html+=f'<div class=t style="bottom:-0mm;display:none"></div>'
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page();pg.set_content(html);pg.wait_for_timeout(200)
    pg.pdf(path=sys.argv[1],width='210mm',height='297mm',print_background=True);b.close()
