"""
Servicio minimo para probar si Railway esta cortando las respuestas HTML
grandes/comprimidas. No tiene nada que ver con el bot real: es solo para
diagnostico. Devuelve siempre la misma pagina HTML de mas o menos el mismo
tamano que la pagina real que se corta.
"""
from flask import Flask

app = Flask(__name__)

# Bloque de relleno para que la pagina tenga un tamano parecido a la real
# (unos 5-6 KB), asi el test es representativo.
RELLENO = "\n".join(
    f"  .clase-{i} {{ padding: {i}px; margin: {i}px; color: #1c2126; background: #f2f3f6; }}"
    for i in range(80)
)

HTML = f"""<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<title>Test Railway</title>
<style>
{RELLENO}
</style>
</head>
<body>
<h1>Si ves este texto completo, la pagina NO se corto.</h1>
<p>Fin de la pagina de prueba. Si esto se corta antes de llegar aca, el problema es de Railway, no de la app real.</p>
</body>
</html>
"""


@app.route("/")
def home():
    return HTML


if __name__ == "__main__":
    import os
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
