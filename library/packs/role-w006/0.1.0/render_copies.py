"""Render deterministic fictional paper previews using ReportLab 4.4.10."""
import hashlib
import json
from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import letter

ROOT=Path(__file__).parent
INK=HexColor("#203044")
BLUE=HexColor("#1d5275")
AMBER=HexColor("#a35b13")
LIGHT=HexColor("#f3f5f7")


def heading(c,case,revision,title,num):
    c.setFillColor(INK);c.setFont("Helvetica-Bold",15)
    c.drawString(48,746,"COPIA FICTICIA")
    c.setFont("Helvetica",11)
    c.drawString(48,722,f"Caso: {case} | Revisión: {revision}")
    c.setStrokeColor(INK);c.line(48,711,564,711)
    c.setFont("Helvetica-Bold",24)
    c.drawString(48,672,title)
    c.setFont("Helvetica",11)
    c.drawString(48,646,"Acceso lingüístico y corrección documental solamente.")
    c.drawString(48,630,"Determinación jurídica: pendiente. No es un mapa de navegación.")
    c.setStrokeColor(INK);c.line(48,66,564,66)
    c.setFont("Helvetica",10)
    c.drawString(48,49,"Simulación; no acredita un hecho real ni una autorización.")
    c.drawRightString(564,49,f"Página {num} de 2")


def diagram(c,case,rev):
    heading(c,case,rev,"Dos referencias distintas",1)
    c.setFillColor(LIGHT);c.roundRect(48,250,516,345,12,fill=1,stroke=0)
    c.setFillColor(INK);c.setFont("Helvetica-Bold",13)
    c.drawString(70,563,"Esquema conceptual - sin escala")
    for x,tag,color in [(182,"A",BLUE),(430,"B",AMBER)]:
        c.setFillColor(color);c.circle(x,425,29,fill=1,stroke=0)
        c.setFillColor(HexColor("#ffffff"));c.setFont("Helvetica-Bold",26)
        c.drawCentredString(x,416,tag)
        c.setFillColor(INK);c.setFont("Helvetica-Bold",15)
        c.drawCentredString(x,372,f"Marcador {tag}")
    c.setFont("Helvetica",12);c.setFillColor(INK)
    c.drawCentredString(306,310,"La página 2 contiene las etiquetas y las fuentes.")
    c.drawString(48,205,"No confundir las dos referencias.")
    c.drawString(48,185,"Leer junto con la leyenda de la misma revisión.")
    c.showPage()


def legend(c,case,rev,key):
    heading(c,case,rev,"Leyenda y fuentes",2)
    for i,row in enumerate(key):
        y=481-i*166
        color=BLUE if row['pin']=='A' else AMBER
        c.setFillColor(LIGHT);c.roundRect(48,y,516,126,10,fill=1,stroke=0)
        c.setFillColor(color);c.circle(80,y+92,19,fill=1,stroke=0)
        c.setFillColor(HexColor("#ffffff"));c.setFont("Helvetica-Bold",18);c.drawCentredString(80,y+86,row['pin'])
        c.setFillColor(INK);c.setFont("Helvetica-Bold",13)
        c.drawString(110,y+87,row['label'])
        c.setFont("Helvetica",12);c.drawString(110,y+57,row['source_label'])
        c.setFont("Helvetica",10);c.drawString(110,y+31,f"Marcador {row['pin']} de la página 1")
    c.setFillColor(INK);c.setFont("Helvetica",12)
    c.drawString(48,257,"La atribución a una fuente no confirma el hecho descrito.")
    c.drawString(48,237,"Acusar recibo no implica aceptar una determinación jurídica.")
    c.showPage()


def render(f,complete=True):
    rev=f['expected_revision'];case=f['case_ref'];key=f['expected_key']
    filename=f'preview-{f["scenario"]}-{"complete" if complete else "incomplete"}.pdf'
    target=ROOT/filename
    c=canvas.Canvas(str(target),pagesize=letter,invariant=1,pageCompression=1)
    c.setTitle(f'Fictional W006 paper preview {case}')
    c.setAuthor('OrKestra fictional fixture')
    diagram(c,case,rev)
    if complete:
        legend(c,case,rev,key)
    elif f['print_failure']=='stale-key':
        old=rev.replace('R2','R1')
        bad=[dict(pin='A',label='Lugar sin distinguir',source_label='Fuente: nota anterior'),dict(pin='B',label='Lugar sin distinguir',source_label='Fuente: nota anterior')]
        legend(c,case,old,bad)
    c.save()
    return hashlib.sha256(target.read_bytes()).hexdigest()


def main():
    path=ROOT/'replay.json';r=json.loads(path.read_text())
    for f in r['scenarios']:
        bad=render(f,False);good=render(f,True)
        f['interruption']['failed_preview']['sha256']=bad
        f['interruption']['recovery_evidence']['payload']['preview_sha256']=good
        f['evidence']['step-06']['payload']['preview_sha256']=good
    path.write_text(json.dumps(r,indent=2,ensure_ascii=False)+'\n')


if __name__=='__main__':
    main()
