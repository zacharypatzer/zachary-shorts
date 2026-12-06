import sys, json, os, glob
sys.path.insert(0,'/home/claude/zachary-shorts/pipeline/scripts')
import numpy as np
from PIL import Image, ImageOps, ImageFilter
import thumbs
P='/home/claude/zachary-shorts/pipeline'
face=Image.open(f'{P}/assets/face_src.jpg').convert('RGB'); matte=Image.open(f'{P}/assets/face_matte.png')
def x4_from_scene(slug, sc):
    w,h=sc.size; m=min(w,h); sc=sc.crop(((w-m)//2,(h-m)//2,(w-m)//2+m,(h-m)//2+m))
    os.makedirs(f'/home/claude/songs/{slug}',exist_ok=True)
    sc.resize((1080,1080),Image.LANCZOS).save(f'/home/claude/songs/{slug}/site_scene.png')
    C=sc.resize((1668,1668),Image.LANCZOS)
    fs=1150; f=face.resize((fs,fs),Image.LANCZOS); mm=matte.resize((fs,fs),Image.LANCZOS)
    C.paste(f,((1668-fs)//2,1668-fs),mm); C.save(f'/home/claude/covers/x4_{slug}.png')
def mirror_scene(slug, art):
    w,h=art.size; sw=int(w*0.22); strip=art.crop((0,int(h*0.22),sw,h))
    sc=Image.new("RGB",(sw*4,h-int(h*0.22)))
    for i in range(4): sc.paste(ImageOps.mirror(strip) if i%2 else strip,(i*sw,0))
    sc=sc.resize((1080,1080)).filter(ImageFilter.GaussianBlur(3))
    os.makedirs(f'/home/claude/songs/{slug}',exist_ok=True); sc.save(f'/home/claude/songs/{slug}/site_scene.png')
    art.resize((1668,1668),Image.LANCZOS).save(f'/home/claude/covers/x4_{slug}.png')
done=[]
for slug in sys.argv[1:]:
    if slug.startswith('d_'):
        c=json.load(open(f'{P}/covers_cfg/{slug}.json'))
        x4_from_scene(slug, Image.open(f'{P}/drive_versions/scenes/{slug}.jpg').convert('RGB'))
        thumbs.S[slug]=(f'/home/claude/songs/{slug}/site_scene.png', c['font'], None, None, c['outline'], f"grad:{c['fill_top']}:{c['fill_bot']}", False)
    else:
        t={'plot_twist':('Plot_Twist','ofl/cinzel/Cinzel-Black.ttf','#fff3d6','#d9a441','#120c04'),
           'tough_on_me':('Tough_On_Me','ofl/playfairdisplaysc/PlayfairDisplaySC-Black.ttf','#ffffff','#f2c9a0','#1a0f08')}[slug]
        mirror_scene(slug, Image.open(f'{P}/out/{t[0]}_Cover.jpg').convert('RGB'))
        thumbs.S[slug]=(f'/home/claude/songs/{slug}/site_scene.png', t[1], None, None, t[4], f'grad:{t[2]}:{t[3]}', False)
    thumbs.thumb(slug)
