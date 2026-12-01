"""Genera las versiones en inglés, portugués e italiano del sitio (carpetas en/, pt/ e it/).

Uso: después de regenerar las páginas en español, correr
    python3 _fuente/traducir.py
Las traducciones viven en _fuente/i18n/<idioma>.json (texto en español -> traducción).
Si un texto en español no tiene traducción, se avisa en la consola y se deja en español.
"""
import json, os, re, sys
from bs4 import BeautifulSoup, NavigableString, Comment, Doctype

FUENTE = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(FUENTE)
SITIO = "https://www.moralesrossbach.com/"
PAGINAS = ["index.html", "publicaciones.html", "aviso-de-privacidad.html"]
IDIOMAS = {"en": ("en-GB", "en_GB"), "pt": ("pt-BR", "pt_BR"), "it": ("it", "it_IT")}
NOMBRES = [("es", "ES", "Español"), ("en", "EN", "English"), ("pt", "PT", "Português"), ("it", "IT", "Italiano")]
ATRIBUTOS = ["alt", "placeholder", "aria-label", "title"]
NO_TRADUCIR = {"script", "style", "svg", "path", "rect", "circle"}
NOTA_AVISO = {
    "en": ('This is a courtesy translation. In the event of any discrepancy, the ', 'Spanish version', ' prevails.'),
    "pt": ('Esta é uma tradução de cortesia. Em caso de divergência, prevalece a ', 'versão em espanhol', '.'),
    "it": ('Questa è una traduzione di cortesia. In caso di discrepanza prevale la ', 'versione in spagnolo', '.'),
}
SELECTOR = {"en": "Language", "pt": "Idioma", "it": "Lingua"}


def traducir_texto(texto, dic, faltan):
    limpio = texto.strip()
    if not limpio or not any(c.isalpha() for c in limpio):
        return texto
    if limpio in dic:
        ini = texto[: len(texto) - len(texto.lstrip())]
        fin = texto[len(texto.rstrip()):]
        return ini + dic[limpio] + fin
    faltan.add(limpio)
    return texto


def liga_local(v):
    """Ligas relativas a otra página o recurso del sitio: en la carpeta del idioma hay que subir un nivel."""
    if not v or re.match(r"^(https?:|mailto:|tel:|data:|#|//)", v):
        return v
    pagina = v.split("#")[0].split("?")[0]
    if pagina in PAGINAS:
        return v
    return "../" + v


def generar(codigo, nombre):
    lang, locale = IDIOMAS[codigo]
    dic = json.load(open(os.path.join(FUENTE, "i18n", codigo + ".json"), encoding="utf-8"))
    faltan = set()
    html = open(os.path.join(RAIZ, nombre), encoding="utf-8").read()
    soup = BeautifulSoup(html, "html.parser")

    soup.html["lang"] = lang
    for s in list(soup.find_all(string=True)):
        if isinstance(s, (Comment, Doctype)) or s.parent.name in NO_TRADUCIR:
            continue
        nuevo = traducir_texto(str(s), dic, faltan)
        if nuevo != str(s):
            s.replace_with(NavigableString(nuevo))
    for tag in soup.find_all(True):
        for a in ATRIBUTOS:
            if tag.has_attr(a):
                tag[a] = traducir_texto(tag[a], dic, faltan)
        if tag.name == "meta" and (tag.get("name") == "description" or tag.get("property") in ("og:title", "og:description")):
            tag["content"] = traducir_texto(tag.get("content", ""), dic, faltan)
        if tag.has_attr("style") and "url(" in tag["style"]:
            tag["style"] = re.sub(r"url\((['\"]?)(?!https?:|data:|/|\.\./)", r"url(\1../", tag["style"])
        for a in ("href", "src"):
            if tag.has_attr(a) and not (tag.name == "a" and tag.find_parent(class_="langs")):
                tag[a] = liga_local(tag[a])

    # Selector de idioma
    langs = soup.find(class_="langs")
    if langs:
        langs["aria-label"] = SELECTOR[codigo]
        for a in langs.find_all("a"):
            c = a["lang"]
            a["href"] = ("../" + nombre) if c == "es" else (nombre if c == codigo else f"../{c}/{nombre}")
            if c == codigo:
                a["aria-current"] = "true"
            elif a.has_attr("aria-current"):
                del a["aria-current"]

    # Versiones alternas para buscadores
    head = soup.head
    for c, _, _ in NOMBRES:
        url = SITIO + (nombre if c == "es" else f"{c}/{nombre}")
        head.append(soup.new_tag("link", rel="alternate", hreflang=c, href=url))
    head.append(soup.new_tag("meta", property="og:locale", content=locale))

    # Aviso de privacidad: nota de traducción de cortesía
    if nombre == "aviso-de-privacidad.html":
        meta = soup.find("p", class_="meta")
        if meta:
            a, liga, b = NOTA_AVISO[codigo]
            p = soup.new_tag("p", attrs={"class": "nota-trad"})
            p.append(a)
            enlace = soup.new_tag("a", href="../aviso-de-privacidad.html", hreflang="es")
            enlace.string = liga
            p.append(enlace)
            p.append(b)
            meta.insert_after(p)

    os.makedirs(os.path.join(RAIZ, codigo), exist_ok=True)
    open(os.path.join(RAIZ, codigo, nombre), "w", encoding="utf-8").write(str(soup))
    return faltan


def main():
    faltan_total = {}
    for codigo in IDIOMAS:
        for nombre in PAGINAS:
            for f in generar(codigo, nombre):
                faltan_total.setdefault(codigo, set()).add(f)
    for codigo, f in faltan_total.items():
        f = {x for x in f if x not in {"html"}}
        if f:
            print(f"[{codigo}] sin traducción ({len(f)}):")
            for x in sorted(f):
                print("   ", x)
    print("ok")


if __name__ == "__main__":
    main()
