"""Genera el sitio de moralesrossbach.com.

dist/     -> sitio final para GitHub Pages (documentos completos)
preview/  -> vista previa como artifact (la portada va sin <html>/<head>)
"""
import os, shutil
from mg_page import mg_body

ROOT = os.path.dirname(os.path.abspath(__file__))
WA_NUM = "525530167165"
WA_TXT = "55 3016 7165"
MAIL = "manuel.morales@moralesrossbach.com"
YEAR = "2026"

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">'
         '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Jost:wght@500;600&display=swap" rel="stylesheet">')


def head(title, desc):
    return (f'<title>{title}</title>\n'
            f'<meta name="description" content="{desc}">\n'
            '<meta name="claude:viewport-fit-sides" content="cover">\n'
            f'<meta property="og:title" content="{title}">\n'
            f'<meta property="og:description" content="{desc}">\n'
            '<meta property="og:image" content="assets/logo-mr-480.png">\n'
            '<link rel="icon" href="assets/favicon.png">\n'
            f'{FONTS}\n<link rel="stylesheet" href="styles.css">\n')


def header(current):
    items = [("index.html#areas", "Áreas", "areas"), ("index.html#sectores", "Sectores", "sectores"),
             ("mg-rent.html", "MG Rent", "mg"), ("index.html#nosotros", "Nosotros", "nosotros"), ("index.html#equipo", "Equipo", "equipo"),
             ("index.html#contacto", "Contacto", "contacto"), ("aviso-de-privacidad.html", "Aviso de privacidad", "aviso")]
    links = "".join(f'<a href="{h}"{" aria-current=\"page\"" if k == current else ""}>{t}</a>' for h, t, k in items)
    return ('<header class="head"><div class="wrap">'
            '<a class="brand" href="index.html"><img src="assets/mr-mark.png" alt="">Morales Rossbach</a>'
            f'<nav class="nav" aria-label="Principal">{links}</nav></div></header>\n')


FOOTER = (f'<footer class="foot band"><div class="wrap">'
          f'<span>© {YEAR} Morales Rossbach. Nombre comercial de Neyra Fernandez Vega Asociados, S.C.</span>'
          f'<span><a href="aviso-de-privacidad.html">Aviso de privacidad</a> · <a href="mailto:{MAIL}">{MAIL}</a></span>'
          '</div></footer>\n')

AREAS = [
    ("Corporativo", ["Contratos civiles y mercantiles", "Constitución de sociedades, asambleas y libros corporativos",
                     "Due diligence legal y contable", "Fideicomisos, coinversiones e inversión extranjera"]),
    ("Litigio civil y mercantil", ["Juicios civiles, mercantiles y ejecutivos", "Amparo",
                                   "Cobranza judicial y extrajudicial", "Denuncias y querellas en asuntos patrimoniales y mercantiles"]),
    ("Administrativo", ["Visitas de verificación (PROFECO, Protección Civil y otras autoridades)",
                        "Términos y condiciones y registro de contratos de adhesión", "Licitaciones y contratación pública",
                        "Juicios de nulidad y recursos administrativos"]),
    ("Familiar", ["Divorcios y convenios", "Juicios sucesorios", "Acuerdos patrimoniales entre familiares"]),
    ("Inmobiliario y arrendamiento", ["Compraventas y revisión de títulos", "Prescripción positiva (usucapión)",
                                      "Contratos de arrendamiento y póliza jurídica MG Rent", "Desocupación y cobro de rentas"]),
    ("Escrituración y asesoría notarial", ["Preparación y seguimiento de escrituras ante notario",
                                           "Adjudicaciones por herencia", "Poderes, actas y documentos para inscripción"]),
    ("Laboral", ["Contratos individuales y colectivos", "Reglamentos interiores de trabajo",
                 "Renuncias, despidos y finiquitos", "Altas ante el IMSS y obligaciones patronales"]),
    ("Marcas y propiedad intelectual", ["Registro y seguimiento de marcas ante el IMPI", "Declaraciones de uso y control de vencimientos",
                                        "Licencias y cesiones de marca", "Procedimientos ante el IMPI y el INDAUTOR"]),
    ("Contabilidad y fiscal", ["Contabilidad de personas físicas y morales", "Declaraciones y timbrado de nómina",
                               "Inscripción en el RFC y trámites ante el SAT", "Registro en el REPSE"]),
]

SECTORES = [
    ("Alimentos y bebidas", "alimentos", "Contratos de distribución, inocuidad, importación y exportación, y apertura y operación de restaurantes, bodegas y puntos de venta.",
     "Acompañamos a restaurantes, cafeterías, productores y distribuidores desde la apertura hasta la operación diaria: avisos y licencias de funcionamiento, uso de suelo y protección civil, contratos con proveedores, distribuidores y franquiciatarios, registro de marcas, etiquetado e inocuidad, y defensa en visitas de verificación."),
    ("Tecnología", "tecnologia", "Contratos de desarrollo y licencia de software, confidencialidad, contratación electrónica, activos digitales y propiedad intelectual.",
     "Redactamos y negociamos contratos de desarrollo, licencia y servicios de software, acuerdos de confidencialidad y de niveles de servicio, términos y condiciones y avisos de privacidad para plataformas. Protegemos marcas, código y contenidos ante el IMPI y el INDAUTOR, y asesoramos en firma electrónica, contratación en línea y activos digitales."),
    ("Sector financiero", "financiero", "Estructura legal de financiamientos inmobiliarios, bancarios, de consumo y de seguros; recuperación de cartera y procedimientos ante reguladores.",
     "Estructuramos financiamientos inmobiliarios, bancarios y de consumo con sus garantías: hipotecas, prendas, fideicomisos y pagarés. Revisamos contratos de adhesión y de seguros, recuperamos cartera por la vía extrajudicial y judicial, y atendemos procedimientos ante la CNBV, la CONDUSEF y otros reguladores."),
    ("Construcción", "construccion", "Contratos de obra pública y privada (incluidas APP), licencias y permisos, financiamiento de proyectos y negociaciones colectivas.",
     "Redactamos y revisamos contratos de obra a precio alzado y a precios unitarios, de proyecto y de supervisión. Tramitamos licencias, permisos y manifestaciones de construcción, acompañamos asociaciones público-privadas y financiamiento de proyectos, y resolvemos reclamaciones por atrasos, obra cancelada o pagos pendientes."),
]


AREA_IMG = ["corporativo", "litigio", "administrativo", "familiar", "inmobiliario", "notarial", "laboral", "marcas", "fiscal"]


def areas_html():
    cards = "".join(f'<article><img class="aimg" src="assets/area-{AREA_IMG[n]}.jpg" alt="" loading="lazy"><h3>{t}</h3><ul class="list">{"".join(f"<li>{i}</li>" for i in items)}</ul></article>' for n, (t, items) in enumerate(AREAS))
    return cards


def sectores_html():
    return "".join(f'<article class="sec" style="background-image:url(assets/sector-{img}.jpg)"><details><summary><h3>{t}</h3><p>{d}</p><span class="more">Ver más</span></summary><p class="long">{l}</p></details></article>' for t, img, d, l in SECTORES)


INDEX_BODY = f"""
<main>
<section class="hero band"><div class="wrap">
<div class="copy">
<h1>Abogados para empresas y particulares</h1>
<p class="lead">Asesoramos y litigamos desde 2015 en Ciudad de México y Monterrey: corporativo, litigio, inmobiliario, familiar, fiscal y marcas.</p>
<div class="cta"><a class="btn solid" href="https://wa.me/{WA_NUM}">WhatsApp {WA_TXT}</a><a class="btn ghost" href="mailto:{MAIL}">Escribir un correo</a></div>
<div class="facts"><span>Lunes a viernes, 9:00 a 17:00</span><span>Col. Del Valle Sur, Ciudad de México</span></div>
</div>
</div></section>

<section class="band" id="areas"><div class="wrap">
<h2>Áreas de práctica</h2>
<p class="lead">Un mismo equipo atiende el asunto desde la consulta hasta la sentencia o la firma ante notario.</p>
<div class="grid3">{areas_html()}</div>
</div></section>

<section class="band" id="sectores" style="padding-top:0"><div class="wrap">
<h2>Sectores</h2>
<p class="lead">Conocemos la operación de los giros que más atendemos. Toca cada uno para ver qué hacemos.</p>
<div class="grid4">{sectores_html()}</div>
</div></section>

<section class="photo quote band" aria-label="Nuestra forma de trabajar"><div class="wrap">
<p>Un aliado para tu negocio, no un costo fijo más.</p>
</div></section>

<section class="mg band" id="mg"><div class="wrap">
<div><img class="logo" src="assets/logo-mgrent-520.png" alt="MG Rent"></div>
<div>
<h2>MG Rent: tu renta, protegida</h2>
<p class="lead">MG Rent es el área de arrendamientos del despacho. Redactamos el contrato y, con la póliza jurídica, te representamos si el inquilino incumple.</p>
<div class="points">
<div><b>Un litigio cubierto</b>Demanda, recursos, amparo y ejecución, hasta el lanzamiento y el cobro.</div>
<div><b>Gastos aparte</b>La póliza cubre honorarios; copias, derechos, peritos y mudanza los paga el propietario.</div>
<div><b>Con escritura</b>Para demandar necesitamos copia de la escritura o título de propiedad.</div>
</div>
<a class="btn ghost" href="mg-rent.html">Precios, cobertura y cotizador</a>
</div>
</div></section>

<section class="about band" id="nosotros"><div class="wrap">
<div>
<h2>Nosotros</h2>
<p class="lead">Morales Rossbach nació en 2015 para ser un aliado de los negocios de sus clientes, no un costo fijo más.</p>
<p>Trabajamos con empresas, desarrolladores, propietarios y familias. Preferimos resolver en la negociación o en la primera audiencia, y llegamos a sentencia cuando el asunto lo exige.</p>
<p>Atendemos en nuestras oficinas de Ciudad de México y a distancia en Monterrey y el resto del país.</p>
</div>
<img class="side" src="assets/foto-acuerdo.jpg" alt="Dos personas cierran un acuerdo con un apretón de manos" loading="lazy">
</div></section>


<section class="band team" id="equipo" style="padding-top:0"><div class="wrap">
<h2>Equipo</h2>
<p class="lead">Las personas que llevan tu asunto.</p>
<div class="grid3 people four">
<article><img class="pic" src="assets/equipo-manuel.jpg" alt="Dr. Manuel Fernández Morales" loading="lazy"><h3>Dr. Manuel Fernández Morales</h3><p class="role">Socio director</p><p class="tags"><span>Mercantil</span><span>Inmobiliario</span><span>Propiedad intelectual</span></p><ul class="list">
<li>Socio director desde 2015: litigio y consultoría civil, mercantil y corporativa</li>
<li>Abogado general y miembro de consejos de administración de empresas de los sectores financiero, inmobiliario y de servicios</li>
<li>Secretario técnico de la Comisión de Participación Ciudadana del Congreso de la Ciudad de México y asesor de la Primera Legislatura en iniciativas y dictámenes</li>
<li>Práctica notarial en la Notaría 116 de la Ciudad de México</li>
<li>Litigio y proyectos de energía con el Estudio Jurídico López-Ibor Mayor y Asociados</li>
<li>Capacitador de jueces federales en el Código Nacional de Procedimientos Civiles y Familiares</li>
<li>Doctor en Derecho por la UNAM, con mención honorífica; profesor en el Tecnológico de Monterrey y en el Centro de Estudios Garrigues, Madrid</li>
<li>Trabaja en español, inglés, portugués e italiano</li>
<li>Cédula profesional 7957236</li></ul></article>
<article><div class="pic ini" aria-hidden="true">RA</div><h3>Dr. Roberto Ávila Ornelas</h3><p class="role">Abogado asociado</p><p class="tags"><span>Amparo</span><span>Constitucional</span><span>Responsabilidad de servidores públicos</span></p><ul class="list"><li>Secretario de la Presidencia de la Suprema Corte de Justicia de la Nación con el ministro Juan N. Silva Meza</li><li>Titular del Órgano de Quejas de la Secretaría de la Función Pública</li><li>Doctor en Derecho y profesor de posgrado en la Facultad de Derecho de la UNAM desde 2009</li><li>Autor de «La Suprema Corte de Justicia de la Nación y la transición democrática» y de la «Compilación de la normativa del Poder Judicial de la Federación»</li><li>Coautor de la «Constitución Política de los Estados Unidos Mexicanos comentada y con jurisprudencia»</li><li>Derecho constitucional, amparo y argumentación jurídica</li></ul></article>
<article><img class="pic" src="assets/equipo-alejandra.jpg" alt="Lic. Alejandra Águila Mora" loading="lazy"><h3>Lic. Alejandra Águila Mora</h3><p class="role">Abogada</p><p class="tags"><span>Laboral</span><span>Administrativo</span></p><ul class="list"><li>Licenciada en Derecho por la Universidad Iberoamericana Puebla</li><li>Especialista en derecho laboral, cumplimiento regulatorio y migratorio</li><li>Litigio civil, mercantil y familiar</li><li>Cédula profesional 8599866</li></ul></article>
<article><div class="pic ini" aria-hidden="true">MC</div><h3>Mtro. Marco Antonio Cabañas</h3><p class="role">Encargado del área contable</p><p class="tags"><span>Fiscal</span><span>Servicios contables</span></p><ul class="list"><li>Maestro por la Universidad Internacional de La Rioja (UNIR)</li><li>Asesor de proyectos de inversión y consorcios empresariales</li><li>Contabilidad, nómina y cumplimiento fiscal ante el SAT de personas físicas y morales</li></ul></article>
</div>
</div></section>

<section class="contact photo band" id="contacto"><div class="wrap">
<div>
<h2>Contacto</h2>
<p class="lead">Cuéntanos tu caso por WhatsApp o por correo y te proponemos una cita.</p>
<div class="cta"><a class="btn light" href="https://wa.me/{WA_NUM}">Enviar WhatsApp</a><a class="btn ghost" href="mailto:{MAIL}" style="color:#fff">Escribir un correo</a></div>
</div>
<div class="card">
<dl class="data">
<dt>WhatsApp</dt><dd>{WA_TXT}</dd>
<dt>Correo</dt><dd><a href="mailto:{MAIL}">{MAIL}</a></dd>
<dt>Oficina</dt><dd>Calle San Francisco 1626, oficinas 305 y 306, colonia Del Valle Sur, Demarcación Territorial Benito Juárez, 03104, Ciudad de México</dd>
<dt>Horario</dt><dd>Lunes a viernes, 9:00 a 17:00</dd>
</dl>
<p class="note">Usamos los datos que nos envíes solo para atender tu consulta. Consulta el <a href="aviso-de-privacidad.html">aviso de privacidad</a>.</p>
</div>
</div></section>
</main>
"""

MG_BODY = mg_body(None)

AVISO_BODY = f"""
<main>
<section class="band"><div class="wrap doc">
<h1>Aviso de privacidad</h1>
<p class="meta">Última actualización: 30 de noviembre de 2026</p>

<h2>Responsable</h2>
<p>Neyra Fernandez Vega Asociados, S.C., que opera con el nombre comercial Morales Rossbach (el «Despacho»), con domicilio para oír y recibir notificaciones en Calle San Francisco 1626, oficinas 305 y 306, colonia Del Valle Sur, Demarcación Territorial Benito Juárez, código postal 03104, Ciudad de México, es responsable del tratamiento de tus datos personales conforme a la Ley Federal de Protección de Datos Personales en Posesión de los Particulares.</p>

<h2>Datos que tratamos</h2>
<ul>
<li>Identificación y contacto: nombre, teléfono, correo electrónico, domicilio y RFC.</li>
<li>Datos del asunto: la información y los documentos que nos entregues para atenderlo, que pueden incluir datos patrimoniales o financieros.</li>
<li>Datos de terceros relacionados con tu asunto, como contrapartes, inquilinos o coarrendatarios, que nos proporciones bajo tu responsabilidad.</li>
</ul>
<p>Los datos patrimoniales y financieros se tratan con tu consentimiento expreso. Si un asunto requiere datos sensibles, por ejemplo en materia familiar, te pediremos tu consentimiento expreso y por escrito.</p>
<p>Este sitio no usa cookies ni herramientas de rastreo.</p>

<h2>Para qué los usamos</h2>
<p>Finalidades necesarias para la relación con el Despacho:</p>
<ul>
<li>Atender tu consulta, cotizar y prestar los servicios jurídicos y contables que contrates.</li>
<li>Representarte ante autoridades judiciales, administrativas, notarios y registros.</li>
<li>Facturar y cumplir obligaciones legales, fiscales y de prevención de operaciones con recursos de procedencia ilícita.</li>
</ul>
<p>Finalidades adicionales, que puedes rechazar sin afectar los servicios: enviarte notas informativas sobre cambios normativos e invitaciones a conferencias. Para rechazarlas, escríbenos al correo indicado abajo.</p>

<h2>Con quién los compartimos</h2>
<p>Solo cuando tu asunto lo requiere: con autoridades judiciales y administrativas, notarios, corredores públicos, registros públicos y peritos. No vendemos ni cedemos tus datos.</p>

<h2>Tus derechos</h2>
<p>Puedes acceder a tus datos, rectificarlos, cancelarlos u oponerte a su tratamiento (derechos ARCO), así como revocar tu consentimiento o limitar el uso de tus datos. Envía tu solicitud a <a href="mailto:{MAIL}">{MAIL}</a> con:</p>
<ol>
<li>Tu nombre y un medio para responderte.</li>
<li>Copia de tu identificación oficial o, en su caso, de la representación.</li>
<li>La descripción de los datos y del derecho que quieres ejercer.</li>
</ol>
<p>Te responderemos en un plazo máximo de 20 días hábiles y, si procede, haremos efectiva la solicitud dentro de los 15 días hábiles siguientes.</p>

<h2>Cambios a este aviso</h2>
<p>Publicaremos cualquier cambio en esta página, con su fecha de actualización.</p>
<p>Si consideras que tu derecho a la protección de datos fue vulnerado, puedes acudir a la Secretaría Anticorrupción y Buen Gobierno.</p>

<h2>Contacto</h2>
<p>Calle San Francisco 1626, oficinas 305 y 306, colonia Del Valle Sur, Benito Juárez, 03104, Ciudad de México. Correo: <a href="mailto:{MAIL}">{MAIL}</a>. WhatsApp: {WA_TXT}.</p>
</div></section>
</main>
"""

PAGES = {
    "index.html": ("Morales Rossbach · Abogados", "Despacho de abogados en Ciudad de México y Monterrey: corporativo, litigio, inmobiliario, familiar, fiscal y marcas.", "", INDEX_BODY),
    "mg-rent.html": ("MG Rent · Arrendamiento con respaldo legal", "MG Rent, área de arrendamientos de Morales Rossbach: contratos, póliza jurídica desde $3,000, tabulador, cobertura, litigio y cotizador en línea.", "mg", MG_BODY),
    "aviso-de-privacidad.html": ("Aviso de privacidad · Morales Rossbach", "Aviso de privacidad de Neyra Fernandez Vega Asociados, S.C. (Morales Rossbach).", "aviso", AVISO_BODY),
    "404.html": ("Página no encontrada · Morales Rossbach", "Página no encontrada.", "",
                 '<main><section class="band"><div class="wrap doc"><h1>No encontramos esta página</h1><p class="lead">Puede que la dirección haya cambiado.</p><a class="btn dark" href="index.html">Ir al inicio</a></div></section></main>'),
}


def full_doc(title, desc, cur, body):
    return ('<!doctype html>\n<html lang="es-MX">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
            + head(title, desc) + '</head>\n' + ("<body class=\"mgsite\">\n" if cur == "mg" else '<body>\n') + header(cur) + body + FOOTER + '</body>\n</html>\n')


def build():
    for out in ("dist", "preview"):
        d = os.path.join(ROOT, out)
        shutil.rmtree(d, ignore_errors=True)
        os.makedirs(d)
        shutil.copytree(os.path.join(ROOT, "assets"), os.path.join(d, "assets"))
        shutil.copy(os.path.join(ROOT, "styles.css"), d)
        for name, (t, desc, cur, body) in PAGES.items():
            if out == "preview" and name == "index.html":
                html = head("Sitio Morales Rossbach", desc) + header(cur) + body + FOOTER
                html = html.replace('href="index.html#', 'href="#')
            else:
                html = full_doc(t, desc, cur, body)
            open(os.path.join(d, name), "w", encoding="utf-8").write(html)
    open(os.path.join(ROOT, "dist", "CNAME"), "w").write("www.moralesrossbach.com\n")


if __name__ == "__main__":
    build()
    print("ok")
