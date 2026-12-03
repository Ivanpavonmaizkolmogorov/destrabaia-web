"""Construye la web estática de destrabaia.com a partir de `fuentes/` (GitHub Pages la sirve tal cual).

    py construir.py      → guardia/index.html, index.html, CNAME, .nojekyll

`fuentes/guardia.html` es el fragmento que se edita (también se previsualiza como artifact de Claude): aquí se le pone
el esqueleto HTML y la dirección del formulario. **Nada apunta a una IP**: el formulario va a facturas.destrabaia.com,
así que mudar el servidor es cambiar ese nombre en DonDominio y la web ni se entera.
"""
import json
import pathlib

RAIZ = pathlib.Path(__file__).parent
FORMULARIO = 'https://facturas.destrabaia.com/api/facturas/leads/entrada'
DOMINIO = 'www.destrabaia.com'
#: Contador de visitas sin cookies (GoatCounter, cuenta «destrabaia»): no hace falta aviso de cookies. Cuenta visitas por
#: página y por campaña (`utm_campaign`), que es donde va el código neutro de cada referido (r01, r02…).
#: Las visitas de Iván no cuentan: abriendo una vez `?soyyo` en cada navegador queda `skipgc` en ese navegador, que es
#: la marca con la que GoatCounter se salta el recuento (`?soyyo=no` lo quita). Va antes del contador, para que ya cuente
#: esa misma carga.
CONTADOR = ('<script>try{var q=new URLSearchParams(location.search).get("soyyo");'
            'if(q!==null){q==="no"?localStorage.removeItem("skipgc"):localStorage.setItem("skipgc","t");'
            'history.replaceState(null,"",location.pathname+location.hash)}}catch(e){}</script>'
            '<script data-goatcounter="https://destrabaia.goatcounter.com/count" async '
            'src="https://gc.zgo.at/count.js"></script>')

CABECERA = """<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="description" content="{desc}">
<meta property="og:title" content="{titulo}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:url" content="https://{dominio}{ruta}">
<link rel="icon" href="/marca/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/marca/favicon-32.png" sizes="32x32">
<link rel="apple-touch-icon" href="/marca/apple-touch-icon-180.png">
<style>body{{margin:0}}img{{max-width:100%}}[hidden]{{display:none!important}}</style>
"""


def pagina(fragmento, titulo, desc, ruta):
    corte = fragmento.index('<header')
    cabeza, cuerpo = fragmento[:corte], fragmento[corte:]
    cuerpo = cuerpo.replace('<script>', '<script>window.GUARDIA_ENDPOINT = %r;\n' % FORMULARIO, 1)
    return (CABECERA.format(titulo=titulo, desc=desc, dominio=DOMINIO, ruta=ruta) + cabeza +
            '</head>\n<body>\n' + cuerpo + '\n' + CONTADOR + '\n</body>\n</html>\n')


#: La escena del fin de semana (seis momentos, mensajes, agenda y lista de espera) vive en fuentes/escena.json, y de
#: ahí sale también el vídeo del móvil (videosclaude: `node scripts/finde.mjs`). Aquí se escribe dentro del fragmento,
#: entre las dos marcas, para que el fragmento siga viéndose solo (como artifact) y la página no dependa de un fetch.
MARCA_INI = '// ESCENA:inicio'
MARCA_FIN = '// ESCENA:fin'


def con_escena(fragmento):
    escena = json.loads((RAIZ / 'fuentes' / 'escena.json').read_text(encoding='utf-8'))
    datos = {k: escena[k] for k in ('agendas', 'esperas', 'tareas', 'momentos')}
    js = ('{0} · GENERADO por construir.py desde fuentes/escena.json. No se edita aquí: se edita el JSON.\n'
          'const ESCENA={1};\n'
          'const TAREAS=ESCENA.tareas,_A=ESCENA.agendas,_E=ESCENA.esperas;\n'
          'const M=ESCENA.momentos.map(m=>Object.assign({{}},m,{{ag:_A[m.ag],es:_E[m.es],'
          'agk:m.agk&&m.agk.map(([n,k])=>[n,_A[k]]),esk:m.esk&&m.esk.map(([n,k])=>[n,_E[k]])}}));\n'
          ).format(MARCA_INI, json.dumps(datos, ensure_ascii=False, separators=(',', ':')))
    i = fragmento.index(MARCA_INI)
    j = fragmento.index(MARCA_FIN, i)
    return fragmento[:i] + js + fragmento[j:]


def main():
    fuente = RAIZ / 'fuentes' / 'guardia.html'
    g = con_escena(fuente.read_text(encoding='utf-8'))
    fuente.write_text(g, encoding='utf-8', newline='\n')
    (RAIZ / 'guardia').mkdir(exist_ok=True)
    (RAIZ / 'guardia' / 'index.html').write_text(pagina(
        g, 'El Guardia · Destraba IA',
        'Cuando cerráis, el WhatsApp de vuestra clínica sigue atendiendo: recordatorios, cancelaciones y lista de espera.',
        '/guardia/'), encoding='utf-8', newline='\n')
    # Portada: de momento lleva al Guardia; más adelante será el escaparate de Destraba IA.
    (RAIZ / 'index.html').write_text("""<!doctype html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Destraba IA · Iván Pavón</title><link rel="icon" href="/marca/favicon.svg" type="image/svg+xml"><meta http-equiv="refresh" content="0; url=/guardia/">
<link rel="canonical" href="https://%s/guardia/"></head>
<body style="font-family:system-ui,sans-serif;padding:2rem"><a href="/guardia/">El Guardia · Destraba IA</a></body></html>
""" % DOMINIO, encoding='utf-8', newline='\n')
    (RAIZ / 'CNAME').write_text(DOMINIO + '\n', encoding='utf-8', newline='\n')
    (RAIZ / '.nojekyll').write_text('', encoding='utf-8')
    print('construida: guardia/index.html, index.html, CNAME')


if __name__ == '__main__':
    main()
