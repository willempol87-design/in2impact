/* Offerteformulier: verstuurt via FormSubmit, met mailto als terugval. */
(function(){
  var MAIL = 'in2impact@outlook.com';
  var f = document.getElementById('offerte');
  if (!f) return;
  var k = new URLSearchParams(location.search).get('dienst');
  if (k) { var o = f.querySelector('option[data-k="'+k+'"]'); if (o) o.selected = true; }
  f.addEventListener('submit', function(e){
    e.preventDefault();
    var s = document.getElementById('f-status');
    var v = function(id){ return document.getElementById(id).value.trim(); };
    s.hidden = false;
    if (!v('f-naam') || !v('f-mail')) { s.textContent = 'Vul uw naam en e-mailadres in, dan nemen we contact met u op.'; return; }
    var data = { naam: v('f-naam'), organisatie: v('f-org'), email: v('f-mail'), telefoon: v('f-tel'), berekening: v('f-type'), bericht: v('f-msg'),
      _subject: 'Nieuwe aanvraag via in2impact.nl: ' + v('f-type'), _replyto: v('f-mail'), _template: 'table', _captcha: 'false' };
    var btn = f.querySelector('button'); btn.disabled = true; s.textContent = 'Bezig met versturen...';
    var mailto = function(){
      var body = 'Naam: '+data.naam+'\nOrganisatie: '+data.organisatie+'\nE-mail: '+data.email+'\nTelefoon: '+data.telefoon+'\nInteresse: '+data.berekening+'\n\n'+data.bericht;
      location.href = 'mailto:'+MAIL+'?subject='+encodeURIComponent(data._subject)+'&body='+encodeURIComponent(body);
      s.textContent = 'Uw mailprogramma wordt geopend met uw aanvraag. Lukt dat niet? Mail ons op '+MAIL+'.';
    };
    fetch('https://formsubmit.co/ajax/'+MAIL, { method:'POST', headers:{'Content-Type':'application/json','Accept':'application/json'}, body: JSON.stringify(data) })
      .then(function(r){ return r.json().then(function(j){ if (!r.ok || String(j.success) !== 'true') throw 0; }); })
      .then(function(){ s.textContent = 'Bedankt! We hebben uw aanvraag ontvangen en reageren binnen één werkdag.'; f.reset(); })
      .catch(mailto)
      .then(function(){ btn.disabled = false; });
  });
})();
