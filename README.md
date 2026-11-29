# destrabaia.com

Web estática de Destraba IA en **GitHub Pages** (no depende del servidor de Hetzner: si se muda, la web ni se entera).

- `fuentes/guardia.html` → se edita aquí. `py construir.py` genera `guardia/index.html` y la portada. Commit + push y GitHub la publica.
- Dominio: `www.destrabaia.com` (CNAME en DonDominio → `ivanpavonmaizkolmogorov.github.io`); `destrabaia.com` (ANAME al mismo) redirige a www. El correo (MX) sigue en DonDominio.
- El formulario manda los leads a `https://facturas.destrabaia.com/api/facturas/leads/entrada` (CRM de la app, aviso por Telegram). En el servidor: `LEADS_FORMULARIO=si` y `LEADS_ORIGENES=https://www.destrabaia.com,https://destrabaia.com` en `facturas.env`.
- Enlaces con UTM para saber de dónde llega cada lead, p. ej. `https://www.destrabaia.com/guardia/?utm_source=whatsapp&utm_medium=referido&utm_content=lourdes`.
- **Regla:** nada apunta a una IP, todo a nombres.
