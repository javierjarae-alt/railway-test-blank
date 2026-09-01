"""
Servicio minimo para probar si Railway esta cortando las respuestas HTML.
Version 2: ahora con el MISMO css que la app real, mas emojis y letras con
tilde/enie, para ver si eso es lo que dispara el corte.
"""
import functools
import secrets

from flask import Flask, Response, request
from werkzeug.middleware.proxy_fix import ProxyFix

app = Flask(__name__)
app.wsgi_app = ProxyFix(app.wsgi_app, x_proto=1, x_host=1)

DASHBOARD_USER = "test"
DASHBOARD_PASSWORD = "test1234"


def requiere_login(vista):
    @functools.wraps(vista)
    def envoltorio(*args, **kwargs):
        auth = request.authorization
        credenciales_ok = (
            auth
            and secrets.compare_digest(auth.username, DASHBOARD_USER)
            and secrets.compare_digest(auth.password, DASHBOARD_PASSWORD)
        )
        if not credenciales_ok:
            return Response(
                "Acceso restringido.", 401,
                {"WWW-Authenticate": 'Basic realm="Panel de prueba"'},
            )
        return vista(*args, **kwargs)
    return envoltorio

CSS = """
  :root {
    --azul: #16324f;
    --azul-claro: #22496f;
    --dorado: #d99a00;
    --rojo: #c0392b;
    --verde: #3f8f5f;
    --gris-fondo: #f2f3f6;
    --gris-borde: #e3e5ea;
    --gris-texto: #6b7280;
    --texto: #1c2126;
  }
  * { box-sizing: border-box; -webkit-tap-highlight-color: transparent; }
  html, body { height: 100%; }
  body {
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
    margin: 0; background: var(--gris-fondo); color: var(--texto);
    padding-bottom: calc(64px + env(safe-area-inset-bottom));
  }
  a { color: var(--azul-claro); }
  header.topbar {
    background: linear-gradient(135deg, var(--azul), var(--azul-claro));
    color: #fff; padding: calc(14px + env(safe-area-inset-top)) 18px 16px;
    position: sticky; top: 0; z-index: 5;
    box-shadow: 0 2px 8px rgba(0,0,0,.12);
  }
  header.topbar h1 { margin: 0; font-size: 19px; font-weight: 700; letter-spacing: .2px; }
  header.topbar .sub { font-size: 12.5px; opacity: .85; margin-top: 2px; }
  .franja { padding: 9px 18px; background:#fff; border-bottom:1px solid var(--gris-borde); font-size:13px; display:flex; align-items:center; gap:8px; flex-wrap:wrap; }
  .franja.ok { color: var(--verde); }
  .franja a { font-weight: 600; }
  .franja .aviso { color: var(--rojo); font-weight: 600; }
  .contenido { padding: 14px 16px 24px; max-width: 720px; margin: 0 auto; }
  .filtros { display: flex; gap: 8px; padding: 4px 0 14px; flex-wrap: wrap; }
  select {
    padding: 8px 10px; border-radius: 10px; border: 1px solid var(--gris-borde);
    background: #fff; font-size: 13.5px; color: var(--texto);
  }
  .vacio { padding: 60px 16px; text-align:center; color: var(--gris-texto); font-size: 14.5px; }
  button, .btn {
    border:none; padding:8px 13px; border-radius:9px; font-size:12.5px; font-weight:600;
    cursor:pointer; background: var(--azul); color:#fff; transition: transform .05s ease, opacity .15s ease;
  }
  button:active, .btn:active { transform: scale(.96); }
  button.secundario { background: #eef0f3; color: var(--texto); }
  button.peligro { background: #fdeceb; color: var(--rojo); }
  button.dorado { background: #fdf1d8; color: #8a6100; }
  nav.tabbar {
    position: fixed; left: 0; right: 0; bottom: 0; z-index: 10;
    background: #fff; border-top: 1px solid var(--gris-borde);
    display: flex; padding-bottom: env(safe-area-inset-bottom);
    box-shadow: 0 -2px 10px rgba(0,0,0,.05);
  }
  nav.tabbar a {
    flex: 1; text-align: center; padding: 9px 4px 8px; text-decoration: none;
    color: var(--gris-texto); font-size: 11px; font-weight: 600;
  }
  nav.tabbar a .icono { display:block; font-size: 20px; margin-bottom: 2px; }
  nav.tabbar a.activo { color: var(--azul); }
"""

# Reclamos de prueba con acentos, enies y emojis, como los reales.
RECLAMOS = [
    ("Núñez 1234", "López", "Pérdida de agua en baño común, urgente ⚠️"),
    ("San Martín 850", "Rodríguez", "Portón eléctrico no cierra bien"),
    ("Yrigoyen 650", "Gómez", "Ascensor con ruido raro, revisión técnica pendiente"),
    ("Güemes 220", "Fernández", "Filtración en el subsuelo, olor a humedad"),
]

FILAS = "\n".join(
    f'<div class="franja"><b>{edif}</b> — {resp}: {texto} (#{i})</div>'
    for i in range(150)
    for edif, resp, texto in RECLAMOS
)

HTML = f"""<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<title>Test Railway 3</title>
<link rel="manifest" href="/static/manifest.json">
<meta name="theme-color" content="#16324f">
<link rel="apple-touch-icon" href="/static/icon-192.png">
<link rel="icon" href="/static/icon-192.png">
<style>
{CSS}
</style>
</head>
<body>
<header class="topbar">
  <h1>Trabajos y reclamos — edición de prueba</h1>
</header>

<div class="contenido">
<h2>Si ves este texto completo, la página NO se cortó. 🎉</h2>
{FILAS}
<p>Fin de la página de prueba. Si esto se corta antes de llegar acá, el problema es de Railway.</p>
</div>

<nav class="tabbar">
  <a href="/"><span class="icono">📋</span>Trabajos</a>
  <a href="/"><span class="icono">📅</span>Calendario</a>
  <a href="/"><span class="icono">📷</span>Fotos</a>
</nav>
</body>
</html>
"""


@app.route("/")
@requiere_login
def home():
    return HTML


if __name__ == "__main__":
    import os
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
