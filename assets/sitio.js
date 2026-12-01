'use strict';
// Nadie puede escribirnos (WhatsApp, correo o formulario) sin aceptar antes el aviso de privacidad.
(function () {
  var cajas = document.querySelectorAll('.gate-ok'), gates = document.querySelectorAll('[data-gate]');
  function aceptado() { return Array.prototype.some.call(cajas, function (c) { return c.checked; }); }
  function pintar() {
    var ok = aceptado();
    gates.forEach(function (g) { if (g.tagName === 'BUTTON') g.disabled = !ok; else g.classList.toggle('bloq', !ok); g.setAttribute('aria-disabled', String(!ok)); });
  }
  cajas.forEach(function (c) { c.addEventListener('change', function () { cajas.forEach(function (o) { o.checked = c.checked; }); pintar(); }); });
  gates.forEach(function (g) {
    g.addEventListener('click', function (e) {
      if (aceptado()) return;
      e.preventDefault();
      var caja = cajas[0]; if (!caja) return;
      caja.closest('label').classList.add('pide'); caja.focus(); caja.scrollIntoView({ behavior: 'smooth', block: 'center' });
      setTimeout(function () { caja.closest('label').classList.remove('pide'); }, 1800);
    });
  });
  pintar();

  var LANG = (document.documentElement.lang || 'es').slice(0, 2);
  var T = ({
    es: { aviso: 'Acepta el aviso de privacidad para continuar.', nombre: 'Escribe tu nombre.', hola: 'Hola, Morales Rossbach. Soy ', tema: '. Tema: ', acepte: '(Acepté el aviso de privacidad en su sitio.)' },
    en: { aviso: 'Please accept the privacy notice to continue.', nombre: 'Please enter your name.', hola: 'Hello, Morales Rossbach. My name is ', tema: '. Subject: ', acepte: '(I accepted the privacy notice on your website.)' },
    pt: { aviso: 'Aceite o aviso de privacidade para continuar.', nombre: 'Escreva seu nome.', hola: 'Olá, Morales Rossbach. Sou ', tema: '. Assunto: ', acepte: '(Aceitei o aviso de privacidade no site de vocês.)' },
    it: { aviso: "Accetta l'informativa privacy per continuare.", nombre: 'Scrivi il tuo nome.', hola: 'Buongiorno, Morales Rossbach. Sono ', tema: '. Argomento: ', acepte: "(Ho accettato l'informativa privacy sul vostro sito.)" }
  })[LANG] || null;
  if (!T) T = { aviso: 'Acepta el aviso de privacidad para continuar.', nombre: 'Escribe tu nombre.', hola: 'Hola, Morales Rossbach. Soy ', tema: '. Tema: ', acepte: '(Acepté el aviso de privacidad en su sitio.)' };
  var f = document.getElementById('fContacto');
  if (f) f.addEventListener('submit', function (e) {
    e.preventDefault();
    var err = document.getElementById('cErr'), nombre = document.getElementById('cNombre').value.trim();
    if (!aceptado()) { err.textContent = T.aviso; err.hidden = false; return; }
    if (nombre.length < 2) { err.textContent = T.nombre; err.hidden = false; return; }
    err.hidden = true;
    var tema = document.getElementById('cArea').value, msg = document.getElementById('cMsg').value.trim();
    var texto = T.hola + nombre + T.tema + tema + '.' + (msg ? '\n' + msg : '') + '\n' + T.acepte;
    window.location.href = 'https://wa.me/' + (window.MR_WA || '') + '?text=' + encodeURIComponent(texto);
  });
})();
