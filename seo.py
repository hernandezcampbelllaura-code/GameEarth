"""Añade SEO (buscadores) a web/index.html y crea robots.txt y sitemap.xml."""
import re, json, sys

SITE = 'https://gamerslore.com/'
TITLE = 'GamersLore – la red social para gamers'
DESC = ('GamersLore es la red social para gamers: comparte fotos, clips y reels de tus juegos, '
        'sigue a otros jugadores, chatea, crea grupos y sube tu contenido. Gratis en la web y en Android.')
KEYS = ('GamersLore, Gamers Lore, gaming lore, red social gamer, red social para gamers, '
        'comunidad gamer, clips de videojuegos, reels gamer, gaming social network')

p = 'web/index.html'
s = open(p, encoding='utf-8').read()
s = re.sub(r'<title>[^<]*</title>', '<title>%s</title>' % TITLE, s, count=1)
s = re.sub(r'<meta name="description"[^>]*>', '', s)
s = re.sub(r'<html[^>]*>', '<html lang="es">', s, count=1)
ld = {
    '@context': 'https://schema.org',
    '@graph': [
        {'@type': 'WebSite', 'name': 'GamersLore', 'alternateName': ['Gamers Lore', 'Gaming Lore'],
         'url': SITE, 'inLanguage': ['es', 'en', 'fr', 'pt', 'de', 'ru']},
        {'@type': 'WebApplication', 'name': 'GamersLore', 'url': SITE,
         'applicationCategory': 'SocialNetworkingApplication',
         'operatingSystem': 'Web, Android', 'description': DESC,
         'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'USD'}},
    ],
}
head = f'''
<meta name="description" content="{DESC}">
<meta name="keywords" content="{KEYS}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="theme-color" content="#0B0F1A">
<link rel="canonical" href="{SITE}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="GamersLore">
<meta property="og:title" content="{TITLE}">
<meta property="og:description" content="{DESC}">
<meta property="og:url" content="{SITE}">
<meta property="og:image" content="{SITE}icons/Icon-512.png">
<meta name="twitter:card" content="summary">
<meta name="twitter:title" content="{TITLE}">
<meta name="twitter:description" content="{DESC}">
<meta name="twitter:image" content="{SITE}icons/Icon-512.png">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
'''
s = s.replace('</head>', head + '</head>', 1)
# Texto real para buscadores (la app de Flutter se dibuja en un lienzo y no tiene texto).
body = '''<div id="seo" style="position:absolute;left:-9999px;top:0;width:1px;height:1px;overflow:hidden">
<h1>GamersLore – la red social para gamers</h1>
<p>GamersLore es una red social gratuita para jugadores de videojuegos. Publica fotos y videos de tus partidas, sube reels, sigue a otros gamers, chatea, crea grupos y comparte tu contenido.</p>
<p>GamersLore is a free social network for gamers: share clips and photos of your games, follow other players, chat and join groups. Available on the web and on Android.</p>
<ul><li>Reels y clips gamer</li><li>Grupos y comunidades</li><li>Chat entre jugadores</li><li>Cuenta verificada</li><li>Disponible en español, inglés, francés, portugués, alemán y ruso</li></ul>
</div>
<noscript>GamersLore – red social para gamers. Activa JavaScript para usar la app.</noscript>'''
s = s.replace('<body>', '<body>' + body, 1)
open(p, 'w', encoding='utf-8').write(s)
open('web/robots.txt', 'w').write('User-agent: *\nAllow: /\nSitemap: %ssitemap.xml\n' % SITE)
open('web/sitemap.xml', 'w').write(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    '<url><loc>%s</loc><changefreq>daily</changefreq><priority>1.0</priority></url>\n</urlset>\n' % SITE)
print('SEO listo')
