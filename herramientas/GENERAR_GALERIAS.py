# Python 3 - ejecutar desde la carpeta raiz de tu repositorio GitHub clonado.
# No descarga ni mueve archivos. Genera un catálogo de archivos que YA copiaste.
from pathlib import Path
import json
root = Path(__file__).resolve().parent.parent
photos_dir = root / 'assets' / 'photos'
videos_dir = root / 'assets' / 'videos'
photos = sorted([p for p in photos_dir.rglob('*') if p.is_file() and p.suffix.lower() in {'.jpg','.jpeg','.png','.webp'}]) if photos_dir.exists() else []
videos = sorted([p for p in videos_dir.rglob('*') if p.is_file() and p.suffix.lower() == '.mp4']) if videos_dir.exists() else []
rows = {'photos':[{'src':p.relative_to(root).as_posix()} for p in photos],
        'videos':[{'src':p.relative_to(root).as_posix(), 'titulo':p.stem.replace('_',' ').replace('-',' ').title(),'descripcion':''} for p in videos]}
output=root/'data'/'galerias-publicas.json'
output.parent.mkdir(parents=True,exist_ok=True)
output.write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
print(f'Catálogo generado: {len(photos)} fotos, {len(videos)} videos -> {output}')
if not photos and not videos: print('Agregá primero los archivos reales; no se generó contenido ficticio.')
