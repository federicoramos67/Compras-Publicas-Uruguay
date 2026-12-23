from pathlib import Path
import json
from PIL import Image,ImageDraw,ImageFont
from analizar import ROOT

BG='#101827';PANEL='#18263a';WHITE='#f5f7fa';MUTED='#b8c5d6';BLUE='#77b8ff';GOLD='#f5b86b';GREY='#8999af'
def font(s,b=False):
    for p in (Path('C:/Windows/Fonts')/('segoeuib.ttf' if b else 'segoeui.ttf'),Path('/usr/share/fonts/truetype/dejavu')/('DejaVuSans-Bold.ttf' if b else 'DejaVuSans.ttf')):
        if p.exists():return ImageFont.truetype(str(p),s)
    return ImageFont.truetype('DejaVuSans.ttf',s)
def t(d,x,y,v,s=25,c=WHITE,b=False,anchor=None):d.text((x,y),str(v),font=font(s,b),fill=c,anchor=anchor)
def fmt(v):return f'{v:,}'.replace(',','.')
def pct(v,n):
    value=100*v/n
    return (f'{value:.2f}%' if 0<value<0.1 else f'{value:.1f}%').replace('.',',')
def base(title,sub):
    im=Image.new('RGB',(1400,800),BG);d=ImageDraw.Draw(im);d.rectangle((0,0,12,800),fill=BLUE)
    t(d,55,34,'URUGUAY EN DATOS  /  COMPRAS PÚBLICAS',19,BLUE,True);t(d,55,77,title,43,WHITE,True);t(d,55,137,sub,24,MUTED)
    return im,d
def bars(d,rows,total):
    d.rounded_rectangle((55,200,1345,650),radius=22,fill=PANEL)
    for i,(label,n,col) in enumerate(rows):
        y=240+i*94;t(d,90,y,label,24,WHITE,True);t(d,1305,y,fmt(n)+'  ·  '+pct(n,total),24,col,True,'ra');d.rounded_rectangle((90,y+37,1305,y+63),radius=12,fill='#34455b');w=max(3,round(1215*n/total));d.rounded_rectangle((90,y+37,90+w,y+63),radius=min(12,w//2),fill=col)
def render():
    x=json.loads((ROOT/'resultados.json').read_text(encoding='utf-8'));a=x['arce'];r=x['rupe'];out=ROOT/'assets';out.mkdir(exist_ok=True)
    im,d=base('¿Cuántos proveedores están activos?','Registro de proveedores del Estado · corte a noviembre de 2026')
    bars(d,[(k,r['statuses'][k],col) for k,col in [('ACTIVO',BLUE),('EN INGRESO',GOLD),('BAJA DGI',GREY),('BAJA VOLUNTARIA',GREY)]],r['records']);t(d,55,688,'Registrado no significa activo ni adjudicatario.',28,WHITE,True);t(d,55,750,'Fuente: ARCE · RUPE noviembre 2026 | Unidad: registros del archivo.',20,MUTED);im.save(out/'01-rupe.png')
    im,d=base('Publicaciones no son contratos','Compras del Estado · paquetes OCDS 2025')
    d.rounded_rectangle((55,205,1345,650),radius=22,fill=PANEL)
    t(d,90,249,fmt(a['releases']),70,BLUE,True);t(d,90,340,'publicaciones (releases)',28,WHITE,True)
    t(d,790,249,fmt(a['distinct_ocids']),70,GOLD,True);t(d,790,340,'identificadores de proceso únicos',28,WHITE,True)
    t(d,90,440,fmt(a['tags']['tenderUpdate']),38,WHITE,True);t(d,90,495,'actualizaciones de llamados',25,MUTED)
    t(d,790,440,fmt(a['tags']['awardCancellation']),38,WHITE,True);t(d,790,495,'publicaciones de cancelación de adjudicación',22,MUTED)
    t(d,55,688,'Contar publicaciones como contratos inflaría la interpretación.',28,WHITE,True);t(d,55,750,'Fuente: ARCE · OCDS 2025 | Los paquetes incluyen 341 releases fechados fuera de 2025.',19,MUTED);im.save(out/'02-arce.png')
    im,d=base('Dos fuentes, dos fechas distintas','Cruce exploratorio de identificadores compatibles, no validación de identidad')
    d.rounded_rectangle((55,205,1345,650),radius=22,fill=PANEL)
    n=a['distinct_r_prefix_12_digit_ids'];m=a['candidate_matches_rupe_nov2026']
    t(d,85,251,fmt(n),65,WHITE,True);t(d,85,342,'IDs distintos con prefijo R y 12 dígitos',25,MUTED)
    t(d,745,251,fmt(m),65,BLUE,True);t(d,745,342,'coincidencias candidatas en RUPE',25,MUTED)
    t(d,85,440,pct(m,n),54,BLUE,True);t(d,85,515,'coincidencia exacta de dígitos',24,WHITE)
    t(d,745,440,fmt(n-m),54,GOLD,True);t(d,745,515,'sin coincidencia en este corte',24,WHITE)
    t(d,55,688,'Una ausencia no prueba irregularidad: las fechas y la cobertura son distintas.',25,WHITE,True);t(d,55,750,'Fuente: ARCE · compras 2025 y RUPE noviembre 2026 | Cruce limitado a formato compatible.',19,MUTED);im.save(out/'03-cruce.png')

if __name__=='__main__':render()
