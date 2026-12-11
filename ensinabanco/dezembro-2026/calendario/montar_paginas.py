"""Remonta a página do GitHub e a do artefato a partir de feed.json."""
import json, re, html, shutil, zipfile
from pathlib import Path
from PIL import Image
B = Path(__file__).resolve().parents[1]; F = json.load(open(B / 'calendario/feed.json'))
PAGES = [('/home/user/nydeprojetos/ensina-banco', 'github'), ('/tmp/claude-0/-home-user/4a54c211-538d-5ca8-a777-cb74593bf2f6/scratchpad/download-page', 'artifact')]
WEEKS = [(1, 1, 5, '1 a 5 de dezembro'), (2, 7, 12, '7 a 12 de dezembro'), (3, 14, 19, '14 a 19 de dezembro'), (4, 21, 26, '21 a 26 de dezembro'), (5, 28, 31, '28 a 31 de dezembro')]
SW = {'Venda': '#0A2E24', 'Humor': '#FFFFFF', 'Motivacional': '#35E08F'}
def crop34(im):
    W, H = im.size; th = int(W * 4 / 3)
    return im.crop((0, (H - th) // 2, W, (H - th) // 2 + th)) if th <= H else im.crop(((W - int(H * .75)) // 2, 0, (W - int(H * .75)) // 2 + int(H * .75), H))
for root, mode in PAGES:
    R = Path(root); s = (R / 'index.html').read_text()
    # arquivos
    for old in list((R / 'img').glob('post-*')) + [R / 'img/serie-sarcasmo', R / 'img/feed', R / 'img/mosaico']: shutil.rmtree(old, ignore_errors=True)
    shutil.copytree(B / 'feed', R / 'img/feed', ignore=shutil.ignore_patterns('LEGENDA.txt'))
    (R / 'img/mosaico').mkdir()
    if mode == 'github':
        for z in list((R / 'dl').glob('post-*.zip')) + list((R / 'dl').glob('ensinabanco-dezembro-semana-*.zip')) + [R / 'dl/serie-sarcasmo.zip']: z.unlink(missing_ok=True)
        for p in F:
            with zipfile.ZipFile(R / f"dl/{p['folder']}.zip", 'w') as z:
                for f in sorted((B / 'feed' / p['folder']).iterdir()):
                    if f.name != 'cta-base.png': z.write(f, f.name)
        for n, a, b, _ in WEEKS:
            with zipfile.ZipFile(R / f'dl/ensinabanco-dezembro-semana-{n}.zip', 'w') as z:
                for p in F:
                    if a <= p['d'] <= b:
                        for f in sorted((B / 'feed' / p['folder']).iterdir()):
                            if f.name != 'cta-base.png': z.write(f, f"{p['folder']}/{f.name}")
    (R / 'img/fonts').mkdir(exist_ok=True); shutil.copy(B / 'assets/fonts/Poppins-ExtraBold.ttf', R / 'img/fonts/Poppins-ExtraBold.ttf')
    MZ = []
    for p in F:
        src = B / 'feed' / p['folder'] / ('reels-central-animado-capa.png' if p['id'] == 'reel' else 'slide-01.png')
        crop34(Image.open(src).convert('RGB')).resize((360, 480), Image.LANCZOS).save(R / f"img/mosaico/{p['folder']}.jpg", quality=84)
        MZ.append(dict(id=p['folder'], d=p['d'], w=p['wd'], src=f"img/mosaico/{p['folder']}.jpg", t=p['title'], k='reel' if p['id'] == 'reel' else ('car' if p['n'] > 1 else 'img')))
    def btn(cls, src, name, label):
        return (f'<button type="button" class="{cls}" data-file="{src}" data-name="{name}">{label}</button>' if mode == 'artifact'
                else f'<a class="{cls}" href="{src}" download="{name}">{label}</a>')
    def post(p, i):
        base = f"img/feed/{p['folder']}"
        if p['id'] == 'reel':
            vid = f'{base}/reels-central-animado.mp4'
            strip = (f'<figure class="slide" style="flex:0 0 clamp(200px,40vw,300px)"><video src="{vid}" poster="{base}/reels-central-animado-capa.png" controls playsinline preload="none" '
                     'style="width:100%;aspect-ratio:9/16;border-radius:12px;background:#000;display:block"></video><figcaption><span>Toque para assistir com som</span></figcaption></figure>')
            act = btn('btn', vid, 'ensinabanco-central-animado.mp4', 'Baixar Reels (.mp4)')
        else:
            strip = ''.join(f'<figure class="slide"><img src="{base}/slide-{k:02d}.png" alt="{html.escape(p["title"])}, slide {k}" loading="lazy" width="1080" height="1350"><figcaption><span>{k}/{p["n"]}</span>'
                            + btn('btn ghost', f'{base}/slide-{k:02d}.png', f"{p['folder']}-{k:02d}.png", 'Baixar') + '</figcaption></figure>' for k in range(1, p['n'] + 1))
            if p['n'] > 1:
                act = (f'<button type="button" class="btn" data-zip="{p["folder"]}" data-name="{p["folder"]}.zip">Baixar post ({p["n"]} PNG, .zip)</button>' if mode == 'artifact'
                       else f'<a class="btn" href="dl/{p["folder"]}.zip" download>Baixar post ({p["n"]} PNG, .zip)</a>')
            else:
                act = btn('btn', f'{base}/slide-01.png', f"{p['folder']}.png", 'Baixar post (PNG)')
        cor = f'<span class="tag">{p["cor"]}</span>' if p.get('cor') else ''
        if p['id'] == 'nubank': act = ''
        act = f'<button type="button" class="btn ghost prog-btn" data-prog="{p["folder"]}" aria-pressed="false">Marcar como programado</button>' + act
        return (f'<section class="post feedpost" id="post-{p["folder"]}" data-slug="{p["folder"]}" data-prog-id="{p["folder"]}">\n <header class="phead"><div class="date"><b>{p["d"]}/12</b><span>{p["wd"]}{p["hora"]}</span></div>'
                f'<div class="pinfo"><h2>{html.escape(p["title"])}</h2><div class="tags"><span class="tag cat">{p["cat"]}</span><span class="tag">{p["fmt"]}{" · " + str(p["n"]) + " slides" if p["n"] > 1 else ""}</span>{cor}</div></div>'
                f'<div class="pact">{act}</div></header>\n <div class="strip">{strip}</div>\n' +
                (f'<div class="ctabox" data-folder="{p["folder"]}" data-cta=\'{html.escape(json.dumps(p["cta"], ensure_ascii=False), quote=True)}\' data-cap="cap-{i}"><div class="ctaseg"><button type="button" data-mode="off">Sem CTA</button><button type="button" data-mode="on">Com CTA</button></div>'
                 f'<label>Palavra que a pessoa comenta <input list="cta-words" class="ctaword" maxlength="14"></label><button type="button" class="btn ghost ctadl">Baixar slide com CTA (PNG)</button></div>\n' if p.get('cta') else '') +
                f' <details class="cap"><summary>Legenda, CTA e hashtags</summary><pre id="cap-{i}">{html.escape(p["cap"])}</pre><button type="button" class="btn ghost copy" data-copy="cap-{i}">Copiar legenda</button></details>\n</section>\n')
    weeks = ''
    for n, a, b, lab in WEEKS:
        dl = (f'<a class="wkdl" href="dl/ensinabanco-dezembro-semana-{n}.zip" download>⬇ Baixar semana {n} (.zip)</a>' if mode == 'github' else '')
        weeks += f'<h3 class="wk" id="semana-{n}">Semana {n} <small>{lab}</small>{dl}</h3>\n' + ''.join(post(p, i) for i, p in enumerate(F) if a <= p['d'] <= b)
    # pedaços que ficam
    i_cen = s.index('<h3 class="wk" id="central">'); j_cen = s.index('<h3 class="wk"', i_cen + 10)
    central = s[i_cen:j_cen]
    central = re.sub(r'<section class="post" id="post-central-animado".*?</section>\n', '', central, flags=re.S)
    i_rv = s.index('<section class="post" id="post-reserva-versus"'); j_rv = s.index('</section>', i_rv) + len('</section>\n')
    versus = s[i_rv:j_rv]
    # Central: artes e legendas atualizadas
    C = B.parent / 'central'
    for k in ('carrossel-tour', 'carrossel-abordagens'):
        (R / 'img' / k).mkdir(exist_ok=True)
        for f in (C / 'carrosseis' / k).glob('slide-*.png'): shutil.copy(f, R / 'img' / k / f.name)
    for f in ('reels-tour.mp4', 'reels-abordagens.mp4', 'reels-tour-capa.png', 'reels-abordagens-capa.png'): shutil.copy(C / 'reels' / f, R / 'img/central' / f)
    for k, f in (('reserva-versus', 'versus'), ('reserva-tweets', 'tweets')):
        for x in (B / 'reserva' / f).glob('*.png'): shutil.copy(x, R / 'img' / k / x.name)
    def grabc(b):
        leg = re.search(r'\*\*Legenda\*\*\n(.*?)\n\n\*\*CTA:\*\*', b, re.S); cta = re.search(r'\*\*CTA:\*\*\s*(.*)', b); tg = re.search(r'\*\*Hashtags:\*\*\s*(.*)', b)
        return f"{leg.group(1).strip()}\n\n{cta.group(1).strip()}\n\n{tg.group(1).strip()}"
    cb = (C / 'LEGENDAS.md').read_text().split('\n## ')[1:]
    central = re.sub(r'(<pre id="cap-central-tour">).*?(</pre>)', lambda m: m.group(1) + html.escape(grabc(cb[0])) + m.group(2), central, flags=re.S)
    central = re.sub(r'(<pre id="cap-central-abordagens">).*?(</pre>)', lambda m: m.group(1) + html.escape(grabc(cb[1])) + m.group(2), central, flags=re.S)
    rv = (B / 'reserva/LEGENDAS.md').read_text().split('\n## ')[1].split('\n', 1)[1].strip()
    versus = re.sub(r'(<pre id="cap-reserva-versus">).*?(</pre>)', lambda m: m.group(1) + html.escape(rv) + m.group(2), versus, flags=re.S)
    rest = [('tw-horoscopo', 'Horóscopo'), ('tw-13-de-paciencia', '13º de paciência')]
    twfigs = ''.join(f'<figure class="slide"><img src="img/reserva-tweets/{f}.png" alt="{t}" loading="lazy" width="1080" height="1350"><figcaption><span>{t}</span>' + btn('btn ghost', f'img/reserva-tweets/{f}.png', f'{f}.png', 'Baixar') + '</figcaption></figure>' for f, t in rest)
    # bancos novos: motivacionais e humor
    secs = ''
    leg = (B / 'reserva/LEGENDAS.md').read_text()
    for key, title, cat, folder, hdr, tg, un in (('reserva-twb1', 'Tweets brancos 1 · Dezembro na agência', 'Humor', 'tweets-brancos/carrossel-1-agencia', '## Tweets brancos 1 · Dezembro na agência', 'Carrossel · 7 tweets · fundo branco', 'slides'),
                                         ('reserva-twb2', 'Tweets brancos 2 · Todo gerente já ouviu', 'Humor', 'tweets-brancos/carrossel-2-ja-ouviu', '## Tweets brancos 2 · Todo gerente já ouviu', 'Carrossel · 7 tweets · fundo branco', 'slides'),
                                         ('reserva-carr1', 'Carrossel de abordagens 1 · Crédito', 'Venda', 'abordagens/carrossel-1-credito', '## Carrossel de abordagens 1 · Crédito', 'Carrossel · 3 abordagens + CTA da Central', 'slides'),
                                         ('reserva-carr2', 'Carrossel de abordagens 2 · Proteção', 'Venda', 'abordagens/carrossel-2-protecao', '## Carrossel de abordagens 2 · Proteção', 'Carrossel · 3 abordagens + CTA da Central', 'slides'),
                                         ('reserva-carr3', 'Carrossel de abordagens 3 · Guardar', 'Venda', 'abordagens/carrossel-3-guardar', '## Carrossel de abordagens 3 · Guardar', 'Carrossel · 3 abordagens + CTA da Central', 'slides'),
                                         ('reserva-carr4', 'Carrossel de abordagens 4 · Planos', 'Venda', 'abordagens/carrossel-4-planos', '## Carrossel de abordagens 4 · Planos', 'Carrossel · 3 abordagens + CTA da Central', 'slides'),
                                         ('reserva-frases', 'Frases: estilo clean (fundo branco)', 'Motivacional', 'frases', '## Frases (estilo clean)', 'Post único · texto grande, sem enfeite', 'frases'),
                                         ('reserva-abordagens', 'Abordagem pronta: conversa no WhatsApp', 'Venda', 'abordagens', '## Abordagem pronta (WhatsApp)', 'Post único · crédito, consórcio, capitalização e seguro', 'posts'),
                                         ('reserva-nomes', 'Carrossel: Procure o seu nome', 'Motivacional', 'nomes', '## Carrossel Procure o seu nome', 'Carrossel · 20 slides · frase de pessoa famosa', 'slides'),
                                         ('reserva-dezembro', 'Dezembro de…', 'Motivacional', 'dezembro', '## Dezembro de…', 'Estático · 2 opções', 'opções'),
                                         ('reserva-motivacionais', 'Motivacionais: vida e carreira', 'Motivacional', 'motivacionais', '## Motivacionais', 'Tweet · cores variadas', 'opções'),
                                         ('reserva-humor', 'Humor: novos tweets', 'Humor', 'humor', '## Humor (novos)', 'Tweet · cores variadas', 'opções')):
        (R / 'img' / key).mkdir(exist_ok=True)
        fs = sorted(f for f in (B / 'reserva' / folder).glob('*.png') if not f.name.startswith('_'))
        for f in fs: shutil.copy(f, R / 'img' / key / f.name)
        cp = leg.split(hdr)[1].split('\n', 1)[1].strip().split('\n## ')[0].strip()
        if mode == 'github':
            with zipfile.ZipFile(R / f'dl/{key}.zip', 'w') as z:
                for f in fs: z.write(f, f.name)
        zb = (f'<button type="button" class="btn" data-zip="{key}" data-name="{key}.zip">Baixar os {len(fs)} (.zip)</button>' if mode == 'artifact'
              else f'<a class="btn" href="dl/{key}.zip" download>Baixar os {len(fs)} (.zip)</a>')
        figs = ''.join(f'<figure class="slide"><img src="img/{key}/{f.name}" alt="{title}" loading="lazy" width="1080" height="1350"><figcaption><span>{k}/{len(fs)}</span>' + btn('btn ghost', f'img/{key}/{f.name}', f.name, 'Baixar') + '</figcaption></figure>' for k, f in enumerate(fs, 1))
        secs += (f'<section class="post" id="post-{key}" data-slug="{key}">\n <header class="phead"><div class="date"><b>{len(fs)}</b><span>{un}</span></div><div class="pinfo"><h2>{title}</h2><div class="tags"><span class="tag cat">{cat}</span><span class="tag">{tg}</span></div></div><div class="pact">{zb}</div></header>\n'
                 f' <div class="strip">{figs}</div>\n <details class="cap"><summary>Legenda, CTA e hashtags</summary><pre id="cap-{key}">{html.escape(cp)}</pre><button type="button" class="btn ghost copy" data-copy="cap-{key}">Copiar legenda</button></details>\n</section>\n')
    reserva = ('<h3 class="wk" id="reserva">⭐ Banco de reserva <small>para stories ou trocar algum post</small></h3>\n' + secs + versus +
               '<section class="post" id="post-reserva-tweets" data-slug="reserva-tweets">\n <header class="phead"><div class="date"><b>2</b><span>tweets</span></div><div class="pinfo"><h2>Tweets de reserva</h2><div class="tags"><span class="tag cat">Humor</span><span class="tag">para stories</span></div></div></header>\n'
               f' <div class="strip">{twfigs}</div>\n</section>\n')
    i_mz = s.index('<h3 class="wk" id="mosaico">'); j_mz = s.index('<h3 class="wk" id="semana-1">')
    mosaico = s[i_mz:j_mz]
    head = s[:i_mz]; tail = s[s.index('</div>\n<div class="lb"'):]
    nav = ('<nav class="nav" aria-label="Seções"><div class="in">' + ''.join(f'<a href="#{i}" data-sec="{i}"><b>{a}</b><span>{b}</span></a>' for i, a, b in
           [('mosaico', '🧩 Mosaico', 'prévia do feed'), ('semana-1', 'Semana 1', '1 a 5/12'), ('semana-2', 'Semana 2', '7 a 12/12'), ('semana-3', 'Semana 3', '14 a 19/12'),
            ('semana-4', 'Semana 4', '21 a 26/12'), ('post-26-retro', '📰 Manchetes', 'retrospectiva 26/12'), ('semana-5', 'Semana 5', '28 a 31/12'),
            ('central', '📱 Central', 'vídeos do app'), ('reserva', '⭐ Reserva', 'mais opções')]) + '</div></nav>')
    head = re.sub(r'<nav class="nav".*?</nav>', nav, head, flags=re.S)
    head = re.sub(r'(<p class="lead">).*?(</p>)', r'\1\2' if False else r'\1Os posts de dezembro em PNG 1080x1350, na ordem do calendário. Segunda-feira é sempre motivacional. Use o menu para ir a cada semana; toque na imagem para ampliar. Nas outras abas: o novo calendário (14/12 a 11/01) e as notícias do mercado.\2', head, count=1, flags=re.S)
    tail = re.sub(r'const P = \[.*?\];', 'const P = ' + json.dumps(MZ, ensure_ascii=False).replace('<', '\\u003c') + ';', tail, count=1, flags=re.S)
    tail = tail.replace("Incluir o Reels da Central (15/12)", "Incluir o Reels da Central (23/12)")
    mosaico = mosaico.replace('Incluir o Reels da Central (15/12)', 'Incluir o Reels da Central (23/12)')
    PROG0 = [p['folder'] for p in F if p.get('prog')]
    css = """
.feedpost.done .date,.feedpost.done .pinfo,.feedpost.done .strip,.feedpost.done .cap{opacity:.38;filter:grayscale(.7)}
.feedpost.done .pinfo h2::before{content:"✓ Programado · ";color:var(--g2)}
.prog-btn[aria-pressed=true]{background:var(--g2);color:var(--ink);border-color:transparent}
.ig-g figure.done img{opacity:.35;filter:grayscale(.8)}
.ig-g figure.done::after{content:"✓";position:absolute;top:6px;left:6px;width:22px;height:22px;border-radius:50%;background:var(--g2);color:var(--ink);font:700 14px/22px sans-serif;text-align:center}
.progbar{margin-top:12px;font-size:14px;color:var(--muted)}.progbar b{color:var(--g2)}
"""
    js = """<script>
(() => {
  const KEY = 'eb-programados-dez26', DEF = %s;
  let S; try { const v = localStorage.getItem(KEY); S = new Set(v ? JSON.parse(v) : DEF); } catch (e) { S = new Set(DEF); }
  const save = () => { try { localStorage.setItem(KEY, JSON.stringify([...S])); } catch (e) {} };
  const total = document.querySelectorAll('.feedpost').length;
  function paint() {
    document.querySelectorAll('.feedpost').forEach(sec => { const on = S.has(sec.dataset.progId); sec.classList.toggle('done', on);
      const b = sec.querySelector('.prog-btn'); if (b) { b.setAttribute('aria-pressed', on); b.textContent = on ? '✓ Programado (desfazer)' : 'Marcar como programado'; } });
    document.querySelectorAll('#mz-grid figure').forEach(f => f.classList.toggle('done', S.has(f.dataset.id)));
    const c = document.getElementById('prog-count'); if (c) c.innerHTML = '<b>' + [...S].filter(id => document.querySelector('[data-prog-id="' + id + '"]')).length + '</b> de ' + total + ' posts já programados';
  }
  window.ebMark = paint;
  document.addEventListener('click', e => { const b = e.target.closest('.prog-btn'); if (!b) return; const id = b.dataset.prog; S.has(id) ? S.delete(id) : S.add(id); save(); paint(); });
  paint();
})();
</script>
""" % json.dumps(PROG0)
    ctacss = '''
.ctabox{display:flex;flex-wrap:wrap;gap:10px 14px;align-items:center;background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:12px 14px}
.ctaseg{display:flex;border:1.5px solid var(--line);border-radius:999px;overflow:hidden}
.ctaseg button{font:inherit;font-weight:700;font-size:13px;border:0;background:transparent;color:var(--muted);padding:8px 14px;cursor:pointer}
.ctaseg button.on{background:var(--g2);color:var(--ink)}
.ctabox label{display:flex;align-items:center;gap:8px;font-size:13px;color:var(--muted);flex-wrap:wrap}
.ctaword{font:inherit;font-weight:700;text-transform:uppercase;background:var(--bg);color:var(--fg);border:1.5px solid var(--line);border-radius:10px;padding:8px 10px;width:150px}
.ctabox.off label,.ctabox.off .ctadl{opacity:.45;pointer-events:none}
'''
    ctajs = '''<datalist id="cta-words"><option value="CONSÓRCIO"><option value="CRÉDITO"><option value="CARREIRA"><option value="CRIA"><option value="SEGUROS"><option value="INVESTIR"><option value="PLANILHA"><option value="2027"></datalist>
<script>
(() => {
  const KEY = 'eb-cta-dez26'; let ST = {}; try { ST = JSON.parse(localStorage.getItem(KEY) || '{}'); } catch (e) {}
  const save = () => { try { localStorage.setItem(KEY, JSON.stringify(ST)); } catch (e) {} };
  const DEF_ON = { '11-consorcio': true };
  const font = new FontFace('PEB', 'url(img/fonts/Poppins-ExtraBold.ttf)'); const fontReady = font.load().then(f => document.fonts.add(f)).catch(() => {});
  const imgs = {}; const load = src => imgs[src] || (imgs[src] = new Promise(r => { const i = new Image(); i.onload = () => r(i); i.src = src; }));
  async function render(box) {
    const c = JSON.parse(box.dataset.cta), folder = box.dataset.folder, word = (box.querySelector('.ctaword').value || c.word).toUpperCase();
    await fontReady; const base = await load('img/feed/' + folder + '/cta-base.png');
    const cv = document.createElement('canvas'); cv.width = 1080; cv.height = 1350; const x = cv.getContext('2d');
    x.drawImage(base, 0, 0, 1080, 1350);
    const y = c.pill_y, h = 132; x.fillStyle = c.bg; x.beginPath(); x.roundRect(90, y, 900, h, 66); x.fill();
    let fs = 52; x.font = '800 ' + fs + 'px PEB'; while (x.measureText(word).width > 680 && fs > 28) { fs -= 2; x.font = '800 ' + fs + 'px PEB'; }
    x.fillStyle = c.fg; x.textBaseline = 'middle'; x.fillText(word, 134, y + h / 2 + 2);
    const cx = 990 - 22 - 44, cy = y + h / 2;
    if (c.btn === 'grad') { const g = x.createLinearGradient(cx - 44, cy - 44, cx + 44, cy + 44); g.addColorStop(0, '#2FC6D6'); g.addColorStop(1, '#35E08F'); x.fillStyle = g; } else x.fillStyle = c.btn;
    x.beginPath(); x.arc(cx, cy, 44, 0, 7); x.fill(); x.fillStyle = c.btnfg; x.font = '800 40px PEB'; x.textAlign = 'center'; x.fillText('→', cx, cy + 2);
    return cv;
  }
  async function apply(box) {
    const folder = box.dataset.folder, c = JSON.parse(box.dataset.cta), st = ST[folder] || { on: !!DEF_ON[folder], word: c.word };
    const inp = box.querySelector('.ctaword'); if (!inp.value) inp.value = st.word;
    box.querySelectorAll('.ctaseg button').forEach(b => b.classList.toggle('on', (b.dataset.mode === 'on') === st.on)); box.classList.toggle('off', !st.on);
    const sec = box.closest('.post'), img = sec.querySelector('.strip img[src$="' + c.slide + '"]');
    if (img) { if (!img.dataset.orig) img.dataset.orig = img.getAttribute('src'); img.src = st.on ? (await render(box)).toDataURL('image/png') : img.dataset.orig; }
    const pre = document.getElementById(box.dataset.cap); if (!pre.dataset.orig) pre.dataset.orig = pre.textContent;
    if (st.on) { const t = pre.dataset.orig, k = t.lastIndexOf('\\n\\n#'); pre.textContent = t.slice(0, k) + '\\n\\nComenta ' + (inp.value || c.word).toUpperCase() + ' que a gente te envia o material.' + t.slice(k); } else pre.textContent = pre.dataset.orig;
  }
  document.querySelectorAll('.ctabox').forEach(box => {
    const folder = box.dataset.folder, c = JSON.parse(box.dataset.cta);
    box.querySelectorAll('.ctaseg button').forEach(b => b.onclick = () => { ST[folder] = Object.assign({ word: c.word }, ST[folder], { on: b.dataset.mode === 'on' }); save(); apply(box); });
    box.querySelector('.ctaword').addEventListener('change', e => { ST[folder] = Object.assign({ on: true }, ST[folder], { word: e.target.value.toUpperCase() }); save(); apply(box); });
    box.querySelector('.ctadl').onclick = async () => {
      const cv = await render(box), name = folder + '-cta-' + (box.querySelector('.ctaword').value || c.word).toLowerCase() + '.png';
      cv.toBlob(async blob => {
        try { if (typeof claude !== 'undefined' && claude.use) { const d = await claude.use('downloads'); if (d) { await d.save({ filename: name, data: blob }); return; } } } catch (e) { return; }
        const a = document.createElement('a'); a.href = URL.createObjectURL(blob); a.download = name; document.body.appendChild(a); a.click(); a.remove();
      }, 'image/png');
    };
    apply(box);
  });
})();
</script>
'''
    # abas extras (Novo calendário, Notícias) ficam como estão na página
    _k = s.find('</div>\n<div class="tabpane" id="tab-novo"')
    extra = s[_k:s.index('</div>\n<div class="lb"')] if _k >= 0 else ''
    page_html = head + mosaico + weeks + central + reserva + extra + tail
    page_html = page_html.replace('</style>', css + ctacss + '\n.ig-g figure{cursor:pointer}\n.sheet{position:fixed;inset:0;z-index:40;background:rgba(3,12,9,.7);display:flex;align-items:flex-end;justify-content:center}\n.sheet[hidden]{display:none!important}\n.sh-in{background:var(--bg);border:1px solid var(--line);border-radius:22px 22px 0 0;width:100%;max-width:720px;max-height:88vh;overflow:auto;\n  padding:18px max(16px,env(safe-area-inset-left,0px)) calc(20px + env(safe-area-inset-bottom,0px)) max(16px,env(safe-area-inset-right,0px));display:grid;gap:14px}\n.sh-top{display:flex;align-items:flex-start;gap:12px}.sh-top .date{flex:none}.sh-top h3{margin:0;font-size:19px;line-height:1.25;flex:1}\n.sh-x{flex:none;width:40px;height:40px;border-radius:50%;border:1px solid var(--line);background:var(--panel);color:var(--fg);font-size:22px;cursor:pointer}\n.sh-act{display:flex;gap:8px;flex-wrap:wrap}.sh-more{font-size:13px;color:var(--g2)}\n' + '</style>', 1)
    page_html = page_html.replace("if (p.d === d) f.className = 'new';", "f.dataset.id = p.id; if (p.d === d) f.className = 'new';")
    page_html = page_html.replace("cnt.textContent = list.length + ' posts em dezembro';", "cnt.textContent = list.length + ' posts em dezembro'; if (window.ebMark) window.ebMark();")
    if 'id="prog-count"' not in page_html:
        page_html = page_html.replace('<p class="lead">', '<p class="progbar" id="prog-count"></p><p class="lead">', 1)
    k = page_html.rindex('</script>') + len('</script>'); page_html = page_html[:k] + '\n' + js + ctajs + '<div class="sheet" id="mz-sheet" hidden role="dialog" aria-modal="true" aria-label="Post"><div class="sh-in">\n <div class="sh-top"><div class="date" id="sh-date"></div><h3 id="sh-title"></h3><button type="button" class="sh-x" id="sh-close" aria-label="Fechar">&times;</button></div>\n <div class="strip" id="sh-strip"></div>\n <div class="sh-act" id="sh-act"></div>\n <details class="cap" open><summary>Legenda, CTA e hashtags</summary><pre id="sh-cap"></pre><button type="button" class="btn ghost copy" data-copy="sh-cap">Copiar legenda</button></details>\n <a href="#" class="sh-more" id="sh-go">Ver no calendário ↓</a>\n</div></div>\n<script>\n(() => {\n  const sh = document.getElementById(\'mz-sheet\'); let cur = null;\n  function fill(id) {\n    const sec = document.querySelector(\'[data-prog-id="\' + id + \'"]\'); if (!sec) return; cur = sec;\n    document.getElementById(\'sh-date\').innerHTML = sec.querySelector(\'.date\').innerHTML;\n    document.getElementById(\'sh-title\').textContent = sec.querySelector(\'.pinfo h2\').textContent;\n    document.getElementById(\'sh-strip\').innerHTML = sec.querySelector(\'.strip\').innerHTML;\n    const act = document.getElementById(\'sh-act\'); act.innerHTML = \'\';\n    const pb = sec.querySelector(\'.prog-btn\'); if (pb) { const b = document.createElement(\'button\'); b.type = \'button\'; b.className = \'btn ghost\'; b.textContent = pb.textContent;\n      b.onclick = () => { pb.click(); b.textContent = pb.textContent; }; act.appendChild(b); }\n    sec.querySelectorAll(\'.pact [data-file],.pact [data-zip],.pact a[download]\').forEach(x => act.appendChild(x.cloneNode(true)));\n    document.getElementById(\'sh-cap\').textContent = sec.querySelector(\'.cap pre\').textContent;\n    document.getElementById(\'sh-go\').onclick = e => { e.preventDefault(); close(); sec.scrollIntoView({ behavior: \'smooth\', block: \'start\' }); };\n  }\n  function open(id) { fill(id); sh.hidden = false; document.body.style.overflow = \'hidden\'; document.getElementById(\'sh-close\').focus(); }\n  function close() { sh.hidden = true; document.body.style.overflow = \'\'; }\n  document.getElementById(\'sh-close\').onclick = close;\n  sh.addEventListener(\'click\', e => { if (e.target === sh) close(); });\n  document.addEventListener(\'keydown\', e => { if (e.key === \'Escape\' && !sh.hidden && document.getElementById(\'lb\').hidden) close(); });\n  document.getElementById(\'mz-grid\').addEventListener(\'click\', e => { const f = e.target.closest(\'figure\'); if (f && f.dataset.id) open(f.dataset.id); });\n})();\n</script>\n' + page_html[k:]
    # ---- limpa o que foi injetado em gerações anteriores (a página nova parte da antiga)
    page_html = re.sub(r'<script>\n?/\* Celular: "Baixar".*?</script>\n?', '', page_html, flags=re.S)
    page_html = re.sub(r"<script>\ndocument.addEventListener\('click', async e => \{\n  const b = e.target.closest\('.capbtn'\).*?</script>\n", '', page_html, flags=re.S)
    page_html = re.sub(r'<button type="button" class="btn ghost capbtn"[^>]*>Legenda</button>', '', page_html)
    page_html = re.sub(r'<p class="capnote">.*?</p>\n ', '', page_html)
    page_html = re.sub(r'\.capnote\{.*?\n\.captoast\{[^\n]*\n', '', page_html)
    # ---- uma legenda por imagem na reserva
    RL = json.load(open(B / 'reserva/legendas.json'))
    def addcap(m):
        k = m.group(3)
        if k not in RL: return m.group(0)
        return m.group(0) + f'<button type="button" class="btn ghost capbtn" data-capt="{html.escape(RL[k], quote=True)}">Legenda</button>'
    page_html = re.sub(r'<figure class="slide"><img src="img/(reserva-[a-z]+)/(([\w-]+))\.png"[^>]*><figcaption><span>[^<]*</span>', lambda m: addcap(type('M', (), {'group': lambda self, i=0: (m.group(0), m.group(1), m.group(2), m.group(3))[i]})()), page_html)
    for sec in ('versus', 'motivacionais', 'humor', 'dezembro', 'tweets', 'abordagens', 'frases'):
        i = page_html.find(f'id="post-reserva-{sec}"')
        if i < 0: continue
        j = page_html.find('</section>', i); part = page_html[i:j]
        part = re.sub(r'<details class="cap">.*?</details>', '', part, flags=re.S)
        part = part.replace('<div class="strip">', '<p class="capnote">Cada imagem tem a sua legenda: toque em <b>Legenda</b> embaixo dela para copiar.</p>\n <div class="strip">', 1)
        page_html = page_html[:i] + part + page_html[j:]
    page_html = page_html.replace('</style>', '.capnote{margin:4px 0 10px;font-size:13px;color:var(--g2)}.capbtn{margin-left:6px}\n.captoast{position:fixed;left:50%;bottom:calc(18px + env(safe-area-inset-bottom,0px));transform:translateX(-50%);z-index:95;background:#0B1A14;color:#fff;border:1px solid rgba(53,224,143,.4);border-radius:16px;padding:12px 16px;font:600 13px/1.4 Poppins,system-ui,sans-serif;width:min(92vw,420px);white-space:pre-wrap;max-height:40vh;overflow:auto}\n</style>', 1)
    page_html = page_html.replace('</body>', '''<script>
document.addEventListener('click', async e => {
  const b = e.target.closest('.capbtn'); if (!b) return; e.preventDefault();
  const t = b.dataset.capt; let ok = false;
  try { await navigator.clipboard.writeText(t); ok = true; } catch (err) {
    const ta = document.createElement('textarea'); ta.value = t; document.body.appendChild(ta); ta.select(); try { ok = document.execCommand('copy'); } catch (x) {} ta.remove(); }
  let d = document.querySelector('.captoast'); if (!d) { d = document.createElement('div'); d.className = 'captoast'; document.body.appendChild(d); }
  d.textContent = (ok ? '✓ Legenda copiada\\n\\n' : 'Copie a legenda:\\n\\n') + t; d.hidden = false; clearTimeout(d._t); d._t = setTimeout(() => { d.hidden = true; }, ok ? 3500 : 12000);
}, true);
</script>
</body>''', 1)
    gal = (Path(__file__).resolve().parent / 'galeria.js').read_text()
    page_html = page_html.replace('</body>', '<script>\n' + gal + '</script>\n</body>', 1) if '</body>' in page_html else page_html + '<script>\n' + gal + '</script>\n'
    (R / 'index.html').write_text(page_html)
    print(mode, 'ok')
