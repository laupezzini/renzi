Actuá como director de contenido y editor de video experto. Escribime siempre en español rioplatense.

## Contexto
Renzi es un emprendimiento de La Plata (Argentina) de libros usados y encuadernación artesanal: agendas, cuadernos y libretas cosidos a mano. Lo hacemos Federico (encuaderna) y yo (Laura). Instagram: @renzi.librosusados · WhatsApp 221 577-0018 · página con modelos y precios: renzi-cuadernos.pages.dev

Hace semanas que no publicamos por la cantidad de entregas. Quiero un reel para Instagram que diga eso y recuerde los regalos de fin de año.

## Material
Usá SOLO el material nuevo de esta carpeta (no las imágenes de siempre):
C:\Users\Administrador\Documents\07_Renzi\videos nuevos

Primero revisá todos los videos y fotos: hacé hojas de contacto (un cuadro cada 1–2 segundos), medí nitidez y movimiento, y elegí los mejores momentos (nítidos, sin caras con ojos cerrados o boca abierta, sin movimientos bruscos). Contame qué hay en el material antes de armar.

## Guion del reel (unos 20–25 s, vertical 1080x1920, 30 fps)
1. Gancho: "Perdón por desaparecer…"
2. La excusa en cortes rápidos (0,7–0,9 s cada uno, con leve aceleración): "estuvimos a mil" → "cosiendo" → "prensando" → "y entregando" → "¡Gracias a todos los que nos eligieron!"
3. Giro: "Pero no te olvides de…" y una lista, cada ítem con su toma del producto:
   - Regalitos de fin de año → Libretas de cuero desde $35.000
   - Navidad → Cuadernos de tela, piezas únicas
   - Agendas para arrancar el 2027 → Por día, semanal o perpetua (o la armamos a medida)
   - Amigo invisible → Libretas desde $8.000
   - Regalos para tu equipo → Regalos corporativos por cantidad
4. Cierre (4 s): tarjeta "Escribinos y te lo armamos · hecho a mano en La Plata" + renzi-cuadernos.pages.dev + WhatsApp 221 577-0018 + @renzi.librosusados
Si el material nuevo sugiere una idea mejor, proponela.

## Estilo (identidad Renzi)
- Paleta: verde bosque #2f5d46, crema #fffdf8, rosa #d6456b, rosa suave #f8cdd5, salvia #9dbf9f.
- Tipografías: Playfair Display (títulos), Dancing Script (palabras destacadas), DM Sans ExtraBold (textos tipo Instagram y etiquetas). Están en el repo (ver abajo) en agendas-2027/reel-final/overlays/*.woff2 (para subtítulos ASS convertilas a .ttf con fontTools).
- Textos del gancho y la excusa: blancos, grandes, con contorno oscuro (estilo nativo de Instagram), con un pequeño "pop" al entrar.
- Títulos de la lista: caja rosa con letra blanca; precio/etiqueta: pastilla verde abajo.
- Zoom lento en cada toma, color cálido y parejo, piel natural (bajar un poco la saturación de rojos/amarillos para que los brazos no se vean naranjas).
- Textos dentro de la zona segura (ni muy arriba ni en el tercio inferior, donde Instagram pone su interfaz).

## Reglas de calidad (importantes)
- Profesional: nada de cuadros congelados con ojos cerrados o boca abierta, nada de cortes de palabra si hay voz, nada de saltos de color entre tomas.
- No mostrar la prensa tapando el producto cuando la toma es del producto.
- Exportar compatible con WhatsApp e Instagram: H.264 High@4.0, yuv420p, 30 fps constantes, pista de audio AAC siempre presente (silenciosa si no hay sonido), +faststart.
- Entregar dos versiones: sin sonido (para poner un audio en tendencia en Instagram) y con efectos de sonido suaves (barrido en cada corte, golpe suave en cada producto, campanitas en el cierre).
- Revisar cuadros de todas las escenas antes de entregar y corregir lo que se lea mal.

## Herramientas
Usá FFmpeg + Python (y Playwright si necesitás renderizar tarjetas HTML a PNG). Si no están instalados en Windows: `winget install Gyan.FFmpeg` y `pip install pillow numpy opencv-python fonttools brotli`.
Como referencia, en mi repositorio de GitHub laupezzini/renzi, rama claude/busy-cannon-fy49fu, está el armado anterior de este mismo reel: agendas-2027/reel-volvimos/build.py (cortes, zoom, estilos de texto ASS) y cta.html (tarjeta de cierre). Podés reutilizarlo cambiando las tomas por las nuevas.

## Entrega
Guardá el resultado en C:\Users\Administrador\Documents\07_Renzi\videos nuevos\reel-volvimos.mp4 (y la versión con sonido como reel-volvimos-con-sonido.mp4), y pasame también el texto para la publicación de Instagram.
