/* ============================================
   1. HEADER + PROGRESSO + BOTÃO TOPO
============================================ */
const header   = document.getElementById('header');
const progress = document.getElementById('progress');
const toTop    = document.getElementById('toTop');

function onScroll(){
  const y = window.scrollY;
  header.classList.toggle('scrolled', y > 40);
  toTop.classList.toggle('show', y > 500);
  const max = document.documentElement.scrollHeight - window.innerHeight;
  progress.style.width = (max > 0 ? (y / max) * 100 : 0) + '%';
}

window.addEventListener('scroll', onScroll, { passive: true });
onScroll();

toTop.addEventListener('click', () => {
  window.scrollTo({ top: 0, behavior: 'smooth' });
});

/* ============================================
   2. MENU MOBILE
============================================ */
const burger = document.getElementById('burger');
const nav    = document.getElementById('nav');

function toggleMenu(force){
  const open = force !== undefined ? force : !nav.classList.contains('open');
  nav.classList.toggle('open', open);
  burger.classList.toggle('active', open);
  document.body.style.overflow = open ? 'hidden' : '';
}

burger.addEventListener('click', () => toggleMenu());

nav.querySelectorAll('a').forEach(link => {
  link.addEventListener('click', () => toggleMenu(false));
});

/* ============================================
   3. FILTRO DO CARDÁPIO
============================================ */
const tabs  = document.querySelectorAll('.tab');
const cards = document.querySelectorAll('.pizza-card');

tabs.forEach(tab => {
  tab.addEventListener('click', () => {
    tabs.forEach(t => t.classList.remove('active'));
    tab.classList.add('active');

    const filter = tab.dataset.filter;

    cards.forEach(card => {
      const match = filter === 'all' || card.dataset.cat === filter;
      card.style.display = match ? '' : 'none';
      if (match){
        card.classList.remove('in');
        requestAnimationFrame(() => card.classList.add('in'));
      }
    });
  });
});

/* ============================================
   4. CARRINHO + TOAST
============================================ */
let cartQty = 0;
const cartCount = document.getElementById('cartCount');
const toast     = document.getElementById('toast');
let toastTimer;

function showToast(text){
  toast.textContent = text;
  toast.classList.add('show');
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => toast.classList.remove('show'), 2200);
}

document.querySelectorAll('.add-btn').forEach(btn => {
  btn.addEventListener('click', () => {
    cartQty++;
    cartCount.textContent = cartQty;
    cartCount.classList.add('show');
    showToast(`✓ ${btn.dataset.name} adicionada!`);
  });
});

document.getElementById('cartBtn').addEventListener('click', () => {
  if (cartQty === 0){
    showToast('Seu carrinho está vazio 🍕');
  } else {
    showToast(`Você tem ${cartQty} ${cartQty === 1 ? 'item' : 'itens'} no pedido!`);
  }
});

/* ============================================
   5. ANIMAÇÃO REVEAL
============================================ */
const revealEls = document.querySelectorAll('.reveal');

const observer = new IntersectionObserver((entries) => {
  entries.forEach((entry, i) => {
    if (entry.isIntersecting){
      entry.target.style.transitionDelay = (i % 4) * 80 + 'ms';
      entry.target.classList.add('in');
      observer.unobserve(entry.target);
    }
  });
}, { threshold: 0.12, rootMargin: '0px 0px -60px 0px' });

revealEls.forEach(el => observer.observe(el));

/* ============================================
   6. FORMULÁRIO DE RESERVA (envia pro Flask)
============================================ */
const form    = document.getElementById('reservaForm');
const formMsg = document.getElementById('formMsg');

form.addEventListener('submit', async (e) => {
  e.preventDefault();

  const btn = form.querySelector('button[type="submit"]');
  const original = btn.textContent;
  btn.textContent = 'Enviando...';
  btn.disabled = true;

  const payload = {
    nome:        document.getElementById('nome').value,
    telefone:    document.getElementById('tel').value,
    pessoas:     document.getElementById('pessoas').value,
    observacoes: document.getElementById('obs').value,
  };

  try {
    const res  = await fetch('/reserva', {
      method:  'POST',
      headers: { 'Content-Type': 'application/json' },
      body:    JSON.stringify(payload),
    });
    const data = await res.json();

    if (data.ok){
      formMsg.textContent = '✓ ' + data.mensagem;
      formMsg.style.color = '';
      form.reset();
      btn.textContent = '✓ Reserva confirmada';
    } else {
      formMsg.textContent = '⚠ ' + (data.erro || 'Erro ao enviar.');
      formMsg.style.color = '#ff7d63';
      btn.textContent = original;
    }
    formMsg.classList.add('show');
  } catch (err) {
    formMsg.textContent = '⚠ Erro de conexão. Tente novamente.';
    formMsg.style.color = '#ff7d63';
    formMsg.classList.add('show');
    btn.textContent = original;
  } finally {
    setTimeout(() => {
      btn.textContent = original;
      btn.disabled = false;
      formMsg.classList.remove('show');
    }, 3000);
  }
});