#!/usr/bin/env python3
"""Reel "Volvimos": perdón por desaparecer (muchas entregas) + recordatorio de regalos de fin de año.
Uso: python3 build.py CARPETA_FUENTES FONTS_DIR SALIDA.mp4"""
import subprocess, sys, tempfile
RAW, FONTS, OUT = sys.argv[1:4]
GR="eq=contrast=1.05:saturation=1.08:gamma=1.02,huesaturation=saturation=-0.2:colors=r+y:strength=1"
# (fuente, inicio, duración, velocidad, zoom0, zoom1, recorte, estilo, texto, etiqueta)
T=[
 ("IMG_7374.MOV",0.3,2.3,1,1.00,1.10,1.0,"Hook","Perdón por\\Ndesaparecer…",None),
 ("IMG_7377.MOV",11.5,0.8,2.2,1.15,1.00,1.0,"Cap","estuvimos a mil",None),
 ("costura_509.mp4",0.0,0.7,3,1.00,1.12,1.5,"Cap","cosiendo",None),
 ("fin1.mp4",9.0,0.8,2.2,1.12,1.00,1.0,"Cap","prensando",None),
 ("IMG_7386.MP4",17.0,0.8,2.2,1.00,1.12,1.0,"Cap","y entregando",None),
 ("s_corp.mp4",0.0,1.6,1,1.00,1.08,1.0,"Cap","¡Gracias a todos\\Nlos que nos eligieron!",None),
 ("s_hook.mp4",0.0,1.5,1,1.00,1.08,1.0,"Hook","Pero no te olvides de…",None),
 ("s_lib1.mp4",0.0,1.9,1,1.04,1.10,1.0,"T","Regalitos\\Nde fin de año","Libretas de cuero desde $35.000"),
 ("cuad_r.mp4",13.6,1.9,1,1.08,1.00,1.0,"T","Navidad","Cuadernos de tela, piezas únicas"),
 ("s_agenda.mp4",0.2,1.9,1,1.00,1.08,1.0,"T","Agendas para\\Narrancar el 2027","Por día, semanal o perpetua"),
 ("s_lib2.mp4",0.0,1.9,1,1.02,1.09,1.0,"T","Amigo invisible","Libretas desde $8.000"),
 ("costura_105.mp4",0.0,1.9,1,1.10,1.00,1.5,"T","Regalos para\\Ntu equipo","Regalos corporativos por cantidad"),
 ("s_cta.mp4",0.0,4.2,0.5,1.00,1.06,1.0,None,None,None),
]
def run(c): subprocess.run(c, check=True)
tmp=tempfile.mkdtemp(); lst=open(f"{tmp}/l.txt","w"); t=0; ev=[]
for i,(src,a,d,sp,z0,z1,cr,st,txt,lab) in enumerate(T):
    n=int(round(d*30)); o=f"{tmp}/c{i:02d}.mp4"
    base="scale=1188:2112:force_original_aspect_ratio=increase:flags=lanczos,crop=1188:2112"
    if cr>1: base=f"scale=iw*{cr}:ih*{cr}:flags=lanczos,crop=iw/{cr}:ih/{cr},"+base
    blur=",tmix=frames=3" if sp>=2 else ""
    zp=f"{base},zoompan=z='{z0}+({z1}-{z0})*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30,setsar=1,{GR},unsharp=5:5:0.5,format=yuv420p"
    run(["ffmpeg","-v","error","-y","-ss",str(a),"-i",f"{RAW}/{src}","-an","-vf",f"setpts=PTS/{sp},fps=30{blur},{zp}","-frames:v",str(n),"-c:v","libx264","-crf","15","-preset","veryfast",o])
    lst.write(f"file '{o}'\n")
    if txt: ev.append((st,t+0.03,t+d,txt))
    if lab: ev.append(("Lab",t+0.45,t+d,lab))
    t+=d
lst.close(); total=t; cta=t-T[-1][2]
run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i",f"{tmp}/l.txt","-c","copy",f"{tmp}/v.mp4"])
POP=r"{\fscx70\fscy70\t(0,110,\fscx106\fscy106)\t(110,180,\fscx100\fscy100)}"
def ts(x): return f"{int(x//3600)}:{int(x%3600//60):02d}:{x%60:05.2f}"
ass="""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Hook,DM Sans 9pt ExtraBold,112,&H00FFFFFF,&H00FFFFFF,&H00141414,&H96000000,1,0,0,0,100,100,0,0,1,9,6,8,50,50,330,1
Style: Cap,DM Sans 9pt ExtraBold,120,&H00FFFFFF,&H00FFFFFF,&H00141414,&H96000000,1,0,0,0,100,100,0,0,1,9,6,5,50,50,0,1
Style: T,DM Sans 9pt ExtraBold,92,&H00FFFFFF,&H00FFFFFF,&H006B45D6,&H006B45D6,1,0,0,0,100,100,0,0,3,24,0,8,60,60,300,1
Style: Lab,DM Sans 9pt ExtraBold,66,&H00FFFFFF,&H00FFFFFF,&H00465D2F,&H00465D2F,1,0,0,0,100,100,0,0,3,22,0,2,60,60,560,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""+"\n".join(f"Dialogue: 1,{ts(a)},{ts(b)},{s},,0,0,0,,{POP}{x}" for s,a,b,x in ev)+"\n"
open(f"{tmp}/t.ass","w").write(ass)
qa=cta+0.3
run(["ffmpeg","-v","error","-y","-i",f"{tmp}/v.mp4","-loop","1","-i","cta.png","-f","lavfi","-i","anullsrc=r=44100:cl=stereo","-filter_complex",
     f"[0:v]ass={tmp}/t.ass:fontsdir={FONTS}[v0];[1:v]format=rgba,fade=in:st={qa:.2f}:d=0.35:alpha=1[o];[v0][o]overlay=0:'if(lt(t,{qa:.2f}),40,max(0,40-40*(t-{qa:.2f})/0.35))':shortest=1,format=yuv420p[v]",
     "-map","[v]","-map","2:a","-t",f"{total:.3f}","-c:v","libx264","-profile:v","high","-level","4.0","-preset","slow","-crf","18","-maxrate","8M","-bufsize","16M","-g","60","-r","30",
     "-c:a","aac","-b:a","96k","-movflags","+faststart",OUT])
print("listo",round(total,2),"s")
