// Santería Yemaya y Obatala - Premium Interactive Engine

document.addEventListener('DOMContentLoaded', () => {
  initFloatingOceanDecor();
  initMobileDrawer();
  initHeaderScroll();
  initActiveNavTracking();
  initGalleryFilter();
  initLightbox();
  initConsultationAssistant();
  initScrollAnimations();
  initOffscreenAnimationPause();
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

// 3. Header Scroll & Active Nav Highlighting
function initHeaderScroll() {
  const header = document.querySelector('.site-header');
  if (!header) return;

  const onScroll = () => {
    if (window.scrollY > 36) {
      header.classList.add('scrolled');
    } else {
      header.classList.remove('scrolled');
    }
  };
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();
}

function initActiveNavTracking() {
  const navLinks = document.querySelectorAll('.desktop-nav .nav-link');
  const sections = document.querySelectorAll('section[id]');
  if (!navLinks.length || !sections.length) return;

  const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        const id = entry.target.getAttribute('id');
        navLinks.forEach(link => {
          link.classList.toggle('active', link.getAttribute('href') === `#${id}`);
        });
      }
    });
  }, { rootMargin: '-35% 0px -55% 0px', threshold: 0 });

  sections.forEach(sec => observer.observe(sec));
}

// 3b. Global Floating Spiritual Ocean Decor (SVG Sprite)
function initFloatingOceanDecor() {
  const isMobile = window.innerWidth < 768;
  const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  const sectionConfigs = {
    'inicio': [
      { id: 'motif-star', x: '6%', y: '18%', size: 16, op: 0.6, anim: 'decorTwinkle', dur: 3.6, delay: 0.1 },
      { id: 'motif-star', x: '44%', y: '14%', size: 14, op: 0.52, anim: 'decorTwinkle', dur: 4.2, delay: 0.8 },
      { id: 'motif-bubble', x: '8%', y: '72%', size: 18, op: 0.5, anim: 'bubbleRise', dur: 5.2, delay: 0.3 },
      { id: 'motif-droplet', x: '89%', y: '74%', size: 16, op: 0.55, anim: 'bubbleRise', dur: 4.8, delay: 1.1 },
      { id: 'motif-feather', x: '93%', y: '16%', size: 22, op: 0.48, anim: 'decorFloatA', dur: 5.8, delay: 0.4 },
      { id: 'motif-crown', x: '47%', y: '86%', size: 18, op: 0.52, anim: 'decorFloatB', dur: 5.0, delay: 0.7 },
      { id: 'motif-diamond', x: '3%', y: '44%', size: 13, op: 0.55, anim: 'decorTwinkle', dur: 3.4, delay: 1.2 }
    ],
    'sobre-nosotros': [
      { id: 'motif-pearl', x: '3%', y: '16%', size: 13, op: 0.62, anim: 'decorFloatA', dur: 5.0, delay: 0.2 },
      { id: 'motif-crown', x: '94%', y: '14%', size: 20, op: 0.5, anim: 'decorFloatB', dur: 5.4, delay: 0.6 },
      { id: 'motif-feather', x: '92%', y: '84%', size: 21, op: 0.45, anim: 'decorFloatB', dur: 6.2, delay: 0.4 },
      { id: 'motif-diamond', x: '5%', y: '86%', size: 12, op: 0.52, anim: 'decorTwinkle', dur: 3.8, delay: 1.0 },
      { id: 'motif-wave', x: '48%', y: '6%', size: 22, op: 0.4, anim: 'decorFloatA', dur: 5.6, delay: 0.3 }
    ],
    'servicios': [
      { id: 'motif-star', x: '4%', y: '12%', size: 15, op: 0.6, anim: 'decorTwinkle', dur: 3.5, delay: 0.2 },
      { id: 'motif-droplet', x: '95%', y: '22%', size: 17, op: 0.5, anim: 'bubbleRise', dur: 5.0, delay: 0.7 },
      { id: 'motif-diamond', x: '33%', y: '48%', size: 11, op: 0.48, anim: 'decorTwinkle', dur: 3.9, delay: 1.1 },
      { id: 'motif-orb', x: '66%', y: '52%', size: 13, op: 0.6, anim: 'decorFloatB', dur: 4.8, delay: 0.5 },
      { id: 'motif-spiral-shell', x: '3%', y: '88%', size: 21, op: 0.5, anim: 'decorFloatA', dur: 6.0, delay: 0.9 },
      { id: 'motif-pearl', x: '93%', y: '86%', size: 12, op: 0.58, anim: 'decorFloatB', dur: 5.2, delay: 0.2 }
    ],
    'galeria': [
      { id: 'motif-diamond', x: '4%', y: '10%', size: 14, op: 0.55, anim: 'decorTwinkle', dur: 3.6, delay: 0.4 },
      { id: 'motif-wave', x: '93%', y: '12%', size: 22, op: 0.42, anim: 'decorFloatA', dur: 5.8, delay: 0.2 },
      { id: 'motif-spiral-shell', x: '2.5%', y: '64%', size: 18, op: 0.55, anim: 'decorFloatB', dur: 5.0, delay: 0.9 },
      { id: 'motif-star', x: '95%', y: '78%', size: 16, op: 0.56, anim: 'decorTwinkle', dur: 4.0, delay: 1.2 }
    ],
    'resenas': [
      { id: 'motif-star', x: '18%', y: '10%', size: 16, op: 0.65, anim: 'decorTwinkle', dur: 3.4, delay: 0.2 },
      { id: 'motif-crown', x: '80%', y: '12%', size: 18, op: 0.52, anim: 'decorFloatA', dur: 5.2, delay: 0.8 },
      { id: 'motif-feather', x: '4%', y: '20%', size: 21, op: 0.44, anim: 'decorFloatA', dur: 6.4, delay: 0.5 },
      { id: 'motif-bubble', x: '94%', y: '84%', size: 17, op: 0.48, anim: 'bubbleRise', dur: 5.4, delay: 0.7 }
    ],
    'contacto': [
      { id: 'motif-droplet', x: '4%', y: '18%', size: 17, op: 0.5, anim: 'bubbleRise', dur: 5.2, delay: 0.3 },
      { id: 'motif-star', x: '93%', y: '16%', size: 16, op: 0.58, anim: 'decorTwinkle', dur: 3.7, delay: 0.8 },
      { id: 'motif-pearl', x: '6%', y: '84%', size: 13, op: 0.62, anim: 'decorFloatB', dur: 4.8, delay: 0.5 },
      { id: 'motif-shell', x: '92%', y: '82%', size: 21, op: 0.48, anim: 'decorFloatA', dur: 5.8, delay: 1.0 }
    ]
  };

  Object.entries(sectionConfigs).forEach(([secId, items]) => {
    const sec = document.getElementById(secId);
    if (!sec) return;
    const layer = document.createElement('div');
    layer.className = 'ocean-decor-layer';
    layer.setAttribute('aria-hidden', 'true');

    const activeItems = isMobile ? items.slice(0, 3) : items;
    activeItems.forEach(item => {
      const svg = document.createElementNS('http://www.w3.org/2000/svg', 'svg');
      svg.setAttribute('class', 'ocean-decor-item');
      svg.style.left = item.x;
      svg.style.top = item.y;
      svg.style.width = `${item.size}px`;
      svg.style.height = `${item.size}px`;
      svg.style.opacity = String(item.op);
      if (!reducedMotion) {
        svg.style.animation = `${item.anim} ${item.dur}s ease-in-out ${item.delay}s infinite alternate`;
      }
      const use = document.createElementNS('http://www.w3.org/2000/svg', 'use');
      use.setAttributeNS('http://www.w3.org/1999/xlink', 'xlink:href', `#${item.id}`);
      use.setAttribute('href', `#${item.id}`);
      svg.appendChild(use);
      layer.appendChild(svg);
    });

    sec.insertBefore(layer, sec.firstChild);
  });
}

function initOffscreenAnimationPause() {
  const sections = document.querySelectorAll('section[id], footer.site-footer');
  if (!sections.length) return;

  const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
      entry.target.classList.toggle('is-offscreen', !entry.isIntersecting);
    });
  }, { rootMargin: '120px 0px 120px 0px', threshold: 0 });

  sections.forEach(sec => observer.observe(sec));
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
      let visibleIndex = 0;

      items.forEach(card => {
        const cat = card.dataset.category;
        if (filter === 'all' || cat === filter) {
          const delay = (visibleIndex % 8) * 35;
          visibleIndex++;
          card.style.display = 'block';
          card.style.opacity = '0';
          card.style.transform = 'translateY(12px) scale(0.95)';
          setTimeout(() => {
            card.style.opacity = '1';
            card.style.transform = 'translateY(0) scale(1)';
          }, 25 + delay);
        } else {
          card.style.opacity = '0';
          card.style.transform = 'scale(0.94)';
          setTimeout(() => {
            card.style.display = 'none';
          }, 240);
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
    el.style.transitionDelay = `${(index % 4) * 0.04}s`;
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
