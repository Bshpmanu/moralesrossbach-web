'use strict';
// Botón flotante de WhatsApp. Un clic abre el chat; la primera vez pide aceptar el aviso de privacidad.
(function () {
  var s = document.currentScript, num = (s && s.getAttribute('data-wa')) || window.MR_WA || '';
  if (!num) return;
  var mg = document.body.classList.contains('mgsite');
  var CLAVE = 'mr_aviso_ok';
  var L = ({
    es: { hola: (mg ? 'Hola, MG Rent.' : 'Hola, Morales Rossbach.') + ' Quisiera información.\n(Acepté el aviso de privacidad en su sitio.)', pop: 'Te atendemos por WhatsApp. Al continuar aceptas nuestro', aviso: 'aviso de privacidad', ok: 'Acepto y abrir WhatsApp', aria: 'Escríbenos por WhatsApp' },
    en: { hola: 'Hello, Morales Rossbach. I would like some information.\n(I accepted the privacy notice on your website.)', pop: 'We can help you on WhatsApp. By continuing you accept our', aviso: 'privacy notice', ok: 'Accept and open WhatsApp', aria: 'Message us on WhatsApp' },
    pt: { hola: 'Olá, Morales Rossbach. Gostaria de informações.\n(Aceitei o aviso de privacidade no site de vocês.)', pop: 'Atendemos você pelo WhatsApp. Ao continuar, você aceita o nosso', aviso: 'aviso de privacidade', ok: 'Aceitar e abrir o WhatsApp', aria: 'Fale conosco pelo WhatsApp' },
    it: { hola: "Buongiorno, Morales Rossbach. Vorrei delle informazioni.\n(Ho accettato l'informativa privacy sul vostro sito.)", pop: 'Ti rispondiamo su WhatsApp. Proseguendo accetti la nostra', aviso: 'informativa privacy', ok: 'Accetto e apri WhatsApp', aria: 'Scrivici su WhatsApp' }
  })[(document.documentElement.lang || 'es').slice(0, 2)];
  if (!L) L = { hola: 'Hola, Morales Rossbach. Quisiera información.\n(Acepté el aviso de privacidad en su sitio.)', pop: 'Te atendemos por WhatsApp. Al continuar aceptas nuestro', aviso: 'aviso de privacidad', ok: 'Acepto y abrir WhatsApp', aria: 'Escríbenos por WhatsApp' };
  var texto = L.hola;
  var url = 'https://wa.me/' + num + '?text=' + encodeURIComponent(texto);

  function leer() { try { return localStorage.getItem(CLAVE) === '1'; } catch (e) { return false; } }
  function guardar() { try { localStorage.setItem(CLAVE, '1'); } catch (e) {} }
  function aceptado() {
    return leer() || Array.prototype.some.call(document.querySelectorAll('.gate-ok'), function (c) { return c.checked; });
  }
  function abrir() { guardar(); window.open(url, '_blank', 'noopener'); cerrar(); }

  var caja = document.createElement('div');
  caja.className = 'waf';
  caja.innerHTML =
    '<div class="waf-pop" id="wafPop" role="dialog" aria-label="' + L.aria + '" hidden>' +
      '<p>' + L.pop + ' <a href="aviso-de-privacidad.html" target="_blank" rel="noopener">' + L.aviso + '</a>.</p>' +
      '<button type="button" class="waf-ok">' + L.ok + '</button>' +
    '</div>' +
    '<button type="button" class="waf-btn" aria-haspopup="dialog" aria-controls="wafPop" aria-label="' + L.aria + '">' +
      '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 18.5V6.8A2.8 2.8 0 0 1 6.8 4h10.4A2.8 2.8 0 0 1 20 6.8v6.9a2.8 2.8 0 0 1-2.8 2.8H8.6L4 20.5z"/><path d="M8.5 9.3h7M8.5 12.6h4.6"/></svg>' +
      '<span>WhatsApp</span>' +
    '</button>';
  document.body.appendChild(caja);

  var pop = caja.querySelector('.waf-pop'), btn = caja.querySelector('.waf-btn');
  function cerrar() { pop.hidden = true; btn.setAttribute('aria-expanded', 'false'); }
  btn.addEventListener('click', function () {
    if (aceptado()) { abrir(); return; }
    pop.hidden = !pop.hidden;
    btn.setAttribute('aria-expanded', String(!pop.hidden));
    if (!pop.hidden) caja.querySelector('.waf-ok').focus();
  });
  caja.querySelector('.waf-ok').addEventListener('click', abrir);
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') cerrar(); });
  document.addEventListener('click', function (e) { if (!caja.contains(e.target)) cerrar(); });
})();
