import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlsplit
from html import escape
PAGE = """<!doctype html><html lang="ru"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-title" content="Universal"><title>Universal Downloader</title><style>body{background:#101116;color:#eee;font:16px system-ui;margin:0}main{max-width:640px;margin:auto;padding:28px 18px}section{background:#1c2030;padding:22px;border-radius:20px;margin:18px 0}input,button{box-sizing:border-box;width:100%;padding:15px;border-radius:12px;font:inherit;margin:8px 0}input{background:#111521;border:1px solid #50546a;color:white}button{background:#7954e8;color:white;border:0;font-weight:bold}a{color:#baa5ff}small,p{color:#b0b4c6}video{width:100%;max-height:55vh}label{display:flex;gap:10px;align-items:center}label input{width:auto}</style><main><small>UNIVERSAL PRO / WEB PILOT</small><h1>Видео на iPhone</h1><p>Автономная веб-версия. Прямые разрешённые HTTPS-видео.</p><section><input id="url" type="url" placeholder="https://…/video.mp4"><label><input id="ok" type="checkbox">У меня есть разрешение на скачивание</label><button id="check">Проверить ссылку</button><p id="status" role="status"></p><div id="result"></div></section><section><h2>Локальный видеоплеер</h2><p>Выберите видео из приложения «Файлы».</p><input id="local" type="file" accept="video/*"><video id="player" controls playsinline preload="metadata"></video></section><p>Safari: Поделиться → На экран Домой. Для сохранения прямого файла используйте меню Safari. Ссылки на страницы сериалов пока не скачиваются.</p></main><script>
const $=id=>document.getElementById(id);let objectUrl;
$('check').onclick=()=>{const s=$('status'),r=$('result');r.replaceChildren();try{if(!$('ok').checked)throw Error('Подтвердите разрешение');const u=new URL($('url').value);if(u.protocol!=='https:'||u.username||u.password)throw Error('Нужна HTTPS-ссылка');if(!/\\.(mp4|m4v|mov|webm)$/i.test(u.pathname))throw Error(u.hostname.endsWith('mydramawave.com')?'DramaWave: это страница эпизода. Адаптер пока не готов.':'Нужна прямая ссылка на видеофайл');s.textContent='Формат ссылки распознан. Доступность файла проверит Safari.';const a=document.createElement('a');a.href=u.href;a.textContent='Открыть видео в Safari';a.target='_blank';a.rel='noopener noreferrer';r.append(a)}catch(e){s.textContent=e.message}};
$('local').onchange=()=>{if(objectUrl)URL.revokeObjectURL(objectUrl);const f=$('local').files[0];if(f){objectUrl=URL.createObjectURL(f);$('player').src=objectUrl}};
</script></html>"""
class Handler(BaseHTTPRequestHandler):
    def do_HEAD(self):
        self.do_GET()
    def do_GET(self):
        path = urlsplit(self.path).path
        if path == '/health':
            body=b'ok'; typ='text/plain'
        elif path in ('/', '/index.html'):
            body=PAGE.encode(); typ='text/html; charset=utf-8'
        else:
            self.send_error(404); return
        self.send_response(200)
        self.send_header('Content-Type',typ)
        self.send_header('Content-Length',str(len(body)))
        self.send_header('X-Content-Type-Options','nosniff')
        self.send_header('Referrer-Policy','no-referrer')
        self.end_headers()
        if self.command != 'HEAD':
            self.wfile.write(body)
if __name__ == '__main__':
    ThreadingHTTPServer(('0.0.0.0',int(os.environ.get('PORT','10000'))),Handler).serve_forever()
