// Santería Yemaya y Obatala - Premium Interactive Engine

document.addEventListener('DOMContentLoaded', () => {
  initMysticCanvas();
  initMobileDrawer();
  initHeaderScroll();
  initGalleryFilter();
  initLightbox();
  initConsultationAssistant();
  initScrollAnimations();
  initDeveloperCardModal();
});

// 1. Subtle Celestial & Sea Sparkles Canvas
function initMysticCanvas() {
  const canvas = document.getElementById('mysticCanvas');
  if (!canvas) return;
  const ctx = canvas.getContext('2d');
  let width, height;
  let particles = [];

  function resize() {
    width = canvas.width = window.innerWidth;
    height = canvas.height = window.innerHeight;
  }
  window.addEventListener('resize', resize);
  resize();

  // Create subtle floating motes of light
  const particleCount = window.innerWidth < 768 ? 35 : 65;
  for (let i = 0; i < particleCount; i++) {
    particles.push({
      x: Math.random() * width,
      y: Math.random() * height,
      size: Math.random() * 2 + 0.6,
      speedX: (Math.random() - 0.5) * 0.4,
      speedY: -Math.random() * 0.5 - 0.1,
      color: Math.random() > 0.4 ? 'rgba(212, 175, 55,' : 'rgba(56, 189, 248,',
      alpha: Math.random() * 0.7 + 0.2,
      pulse: Math.random() * 0.02 + 0.005
    });
  }

  function render() {
    ctx.clearRect(0, 0, width, height);

    for (let p of particles) {
      p.x += p.speedX;
      p.y += p.speedY;
      p.alpha += p.pulse;

      if (p.alpha > 0.85 || p.alpha < 0.2) {
        p.pulse = -p.pulse;
      }

      if (p.y < 0) {
        p.y = height + 10;
        p.x = Math.random() * width;
      }
      if (p.x < 0) p.x = width;
      if (p.x > width) p.x = 0;

      ctx.beginPath();
      ctx.arc(p.x, p.y, p.size, 0, Math.PI * 2);
      ctx.fillStyle = `${p.color} ${Math.max(0.1, p.alpha)})`;
      ctx.shadowBlur = 8;
      ctx.shadowColor = p.color === 'rgba(212, 175, 55,' ? '#d4af37' : '#38bdf8';
      ctx.fill();
    }
    requestAnimationFrame(render);
  }
  render();
}

// 2. Mobile Drawer
function initMobileDrawer() {
  const toggleBtn = document.getElementById('mobileMenuToggle');
  const drawer = document.getElementById('mobileDrawer');
  const links = document.querySelectorAll('.mobile-nav-link');

  if (!toggleBtn || !drawer) return;

  function toggleMenu(open) {
    const shouldOpen = typeof open === 'boolean' ? open : !drawer.classList.contains('active');
    if (shouldOpen) {
      drawer.classList.add('active');
      toggleBtn.classList.add('is-active');
      toggleBtn.setAttribute('aria-expanded', 'true');
      document.body.style.overflow = 'hidden';
    } else {
      drawer.classList.remove('active');
      toggleBtn.classList.remove('is-active');
      toggleBtn.setAttribute('aria-expanded', 'false');
      document.body.style.overflow = '';
    }
  }

  toggleBtn.addEventListener('click', () => toggleMenu());

  links.forEach(l => {
    l.addEventListener('click', () => {
      toggleMenu(false);
    });
  });

  // Close when clicking outside drawer
  document.addEventListener('click', (e) => {
    if (drawer.classList.contains('active') && !drawer.contains(e.target) && !toggleBtn.contains(e.target)) {
      toggleMenu(false);
    }
  });
}

// 3. Header Scroll
function initHeaderScroll() {
  const header = document.querySelector('.site-header');
  if (!header) return;

  window.addEventListener('scroll', () => {
    if (window.scrollY > 40) {
      header.style.padding = '0.4rem 0';
      header.style.boxShadow = '0 10px 30px rgba(0, 0, 0, 0.4)';
    } else {
      header.style.padding = '';
      header.style.boxShadow = 'none';
    }
  });
}

// 4. Gallery Category Filter
function initGalleryFilter() {
  const buttons = document.querySelectorAll('.tab-btn');
  const items = document.querySelectorAll('.gallery-card');

  buttons.forEach(btn => {
    btn.addEventListener('click', () => {
      buttons.forEach(b => b.classList.remove('active'));
      btn.classList.add('active');

      const filter = btn.dataset.filter;

      items.forEach(card => {
        const cat = card.dataset.category;
        if (filter === 'all' || cat === filter) {
          card.style.display = 'block';
          setTimeout(() => {
            card.style.opacity = '1';
            card.style.transform = 'scale(1)';
          }, 30);
        } else {
          card.style.opacity = '0';
          card.style.transform = 'scale(0.95)';
          setTimeout(() => {
            card.style.display = 'none';
          }, 250);
        }
      });
    });
  });
}

// 5. Lightbox Modal
function initLightbox() {
  const modal = document.getElementById('lightboxModal');
  const modalImg = document.getElementById('lightboxImg');
  const closeBtn = document.getElementById('lightboxClose');
  const cards = document.querySelectorAll('.gallery-card, .service-thumb, .mosaic-item');

  if (!modal || !modalImg || !closeBtn) return;

  cards.forEach(card => {
    card.addEventListener('click', () => {
      const img = card.querySelector('img');
      if (!img) return;
      modalImg.src = img.src;
      modal.classList.add('active');
      document.body.style.overflow = 'hidden';
    });
  });

  const closeModal = () => {
    modal.classList.remove('active');
    document.body.style.overflow = '';
  };

  closeBtn.addEventListener('click', closeModal);
  modal.addEventListener('click', (e) => {
    if (e.target === modal) closeModal();
  });
  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && modal.classList.contains('active')) closeModal();
  });
}

// 6. Interactive WhatsApp Consultation Assistant
function initConsultationAssistant() {
  const chips = document.querySelectorAll('.chip');
  const serviceInput = document.getElementById('selectedServiceInput');
  const nameInput = document.getElementById('clientNameInput');
  const notesInput = document.getElementById('clientNotesInput');
  const sendBtn = document.getElementById('submitWaCustom');

  if (!chips.length || !sendBtn) return;

  chips.forEach(chip => {
    chip.addEventListener('click', () => {
      chips.forEach(c => c.classList.remove('selected'));
      chip.classList.add('selected');
      if (serviceInput) {
        serviceInput.value = chip.dataset.service || chip.textContent.trim();
      }
    });
  });

  sendBtn.addEventListener('click', (e) => {
    e.preventDefault();
    const service = serviceInput ? serviceInput.value : 'Consulta General';
    const name = nameInput && nameInput.value.trim() ? nameInput.value.trim() : 'Estimado/a cliente';
    const notes = notesInput && notesInput.value.trim() ? notesInput.value.trim() : '';

    let text = `¡Hola Santería Yemayá y Obatalá! 🙏\n\nMi nombre es *${name}*.\nMe gustaría solicitar información y disponibilidad para:\n✨ *Servicio:* ${service}`;
    if (notes) {
      text += `\n💬 *Mensaje / Consulta:* ${notes}`;
    }
    text += `\n\n¿Podrían indicarme cómo agendar o visitarlos en su tienda de Parla? ¡Muchas gracias!`;

    const encoded = encodeURIComponent(text);
    const waUrl = `https://wa.me/34673579946?text=${encoded}`;
    window.open(waUrl, '_blank');
  });
}

// 7. Scroll Reveal Animations
function initScrollAnimations() {
  const elements = document.querySelectorAll(
    '.section-head, .about-text-col, .mosaic-item, .service-card, .feature-box, .info-card, .video-card, .gallery-card, .reviews-scroller-wrapper, .wa-consultation-builder, .footer-container > div'
  );

  const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        entry.target.classList.add('is-visible');
        observer.unobserve(entry.target);
      }
    });
  }, { threshold: 0.08, rootMargin: '0px 0px -30px 0px' });

  elements.forEach((el, index) => {
    el.classList.add('reveal-on-scroll');
    el.style.transitionDelay = `${(index % 4) * 0.08}s`;
    observer.observe(el);
    // Clear delay after reveal so hover transitions stay instant
    el.addEventListener('transitionend', () => {
      if (el.classList.contains('is-visible')) {
        el.style.transitionDelay = '0s';
      }
    }, { once: true });
  });
}

// 8. Developer Profile Card Modal
function initDeveloperCardModal() {
  const openBtn = document.getElementById('openDevCardBtn');
  const closeBtn = document.getElementById('closeDevCardBtn');
  const modal = document.getElementById('devProfileModal');

  if (!openBtn || !closeBtn || !modal) return;

  const openModal = () => {
    modal.classList.add('active');
    modal.setAttribute('aria-hidden', 'false');
    document.body.style.overflow = 'hidden';
  };

  const closeModal = () => {
    modal.classList.remove('active');
    modal.setAttribute('aria-hidden', 'true');
    document.body.style.overflow = '';
  };

  openBtn.addEventListener('click', openModal);
  closeBtn.addEventListener('click', closeModal);

  modal.addEventListener('click', (e) => {
    if (e.target === modal) closeModal();
  });

  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && modal.classList.contains('active')) {
      closeModal();
    }
  });
}
