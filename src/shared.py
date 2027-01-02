# Script shared by every generated page: clicking an Email link copies the
# address and shows a short "Email copied" message instead of opening mail.
COPY_EMAIL_JS = """
  <div class="toast" id="toast" role="status" aria-live="polite"></div>
  <script>
    (function() {
      var toast = document.getElementById('toast'), timer;
      function show(msg) {
        toast.textContent = msg; toast.classList.add('show');
        clearTimeout(timer); timer = setTimeout(function() { toast.classList.remove('show'); }, 1800);
      }
      function fallback(text) {
        var ta = document.createElement('textarea');
        ta.value = text; ta.setAttribute('readonly', ''); ta.style.position = 'fixed'; ta.style.opacity = '0';
        document.body.appendChild(ta); ta.select();
        var ok = false; try { ok = document.execCommand('copy'); } catch (e) {}
        document.body.removeChild(ta); return ok;
      }
      document.querySelectorAll('[data-copy-email]').forEach(function(a) {
        a.addEventListener('click', function(e) {
          var email = a.getAttribute('data-copy-email');
          e.preventDefault();
          if (navigator.clipboard && window.isSecureContext) {
            navigator.clipboard.writeText(email).then(function() { show('Email copied'); }, function() {
              if (fallback(email)) show('Email copied'); else window.location.href = a.href;
            });
          } else if (fallback(email)) { show('Email copied'); }
          else { window.location.href = a.href; }
        });
      });
    })();
  </script>"""
