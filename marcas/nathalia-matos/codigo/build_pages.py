import json,shutil,os
D='/home/user/nydeprojetos/nathalia-matos'
f=json.load(open('out/files.json'));f['thumb.jpg']='out/site/thumb.jpg'
for k,v in f.items():
    if os.path.exists(v):
        dst=os.path.join(D,k);os.makedirs(os.path.dirname(dst),exist_ok=True)
        if not os.path.exists(dst) or os.path.getmtime(v)>os.path.getmtime(dst) or os.path.getsize(v)!=os.path.getsize(dst): shutil.copy(v,dst)
body=open('out/site/index.html').read()
U='https://of-s.github.io/nydeprojetos/nathalia-matos/'
head=f'''<!doctype html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>Nathalia Matos Lash Design · Manual da marca</title>
<meta name="description" content="Identidade visual da Nathalia Matos Lash Design: logo, versões, papelaria, feed, carrossel, vídeos e conteúdo.">
<meta property="og:title" content="Nathalia Matos · Lash Design">
<meta property="og:description" content="Manual da marca com logos, papelaria, feed, carrossel, vídeos e posts.">
<meta property="og:image" content="{U}dl/nathalia-matos-previa-link-1200x630.jpg?v=1">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:url" content="{U}"><meta property="og:type" content="website">
<meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#232325">
<link rel="icon" type="image/png" sizes="32x32" href="dl/nathalia-matos-favicon-32.png">
<link rel="apple-touch-icon" sizes="180x180" href="dl/nathalia-matos-apple-touch-icon-180.png">
<style>:root{{color-scheme:light;box-sizing:border-box;padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}}body{{margin:0;font:14px -apple-system,BlinkMacSystemFont,sans-serif}}img{{max-width:100%}}[hidden]{{display:none!important}}</style>
</head><body>
'''
for x in ['<link rel="artifact-thumbnail" href="thumb.jpg">\n','<meta property="og:image" content="thumb.jpg">\n','<meta name="claude:viewport-fit-sides" content="cover">\n','<title>Nathalia Matos Lash Design</title>\n']: body=body.replace(x,'')
open(os.path.join(D,'index.html'),'w').write(head+body+'\n</body></html>\n');print('ok')
