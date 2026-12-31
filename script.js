const menuToggle = document.querySelector('.menu-toggle');
const nav = document.querySelector('.main-nav');

if (menuToggle && nav) {
  menuToggle.addEventListener('click', () => {
    const isOpen = nav.classList.toggle('open');
    menuToggle.setAttribute('aria-expanded', String(isOpen));
    menuToggle.setAttribute('aria-label', isOpen ? 'Close navigation' : 'Open navigation');
  });
}

document.querySelectorAll('.main-nav a').forEach(link => {
  link.addEventListener('click', () => {
    if (nav) nav.classList.remove('open');
    if (menuToggle) menuToggle.setAttribute('aria-expanded', 'false');
  });
});

document.querySelectorAll('[data-service]').forEach(link => {
  link.addEventListener('click', () => {
    const serviceSelect = document.querySelector('select[name="service"]');
    if (serviceSelect) serviceSelect.value = link.dataset.service;
  });
});

function buildBookingMessage(fields) {
  const lines = [
    'Hello Cleaning Services Kenya, I would like to request a cleaning quote.',
    '',
    `Name: ${fields.name}`,
    `My phone number: ${fields.phone}`,
    `Service: ${fields.service}`,
  ];
  const contractType = String(fields.contractType || '').trim();
  if (contractType) {
    const commercial = contractType.indexOf('Commercial') === 0;
    lines.push(`Lead type: ${commercial ? 'COMMERCIAL CONTRACT' : 'RESIDENTIAL ONE-OFF'}`);
    lines.push(`Contract: ${contractType}`);
    if (commercial) {
      lines.push(`Visit frequency: ${String(fields.frequency || '').trim() || 'Not specified'}`);
      lines.push(`Business type: ${String(fields.businessType || '').trim() || 'Not specified'}`);
    }
  }
  lines.push(`Property location: ${fields.location}`);
  if (fields.otherLocation) {
    lines.push(`Other town / location: ${fields.otherLocation}`);
  }
  lines.push(
    `Preferred date: ${fields.date || 'Not specified'}`,
    `Additional details: ${fields.details || 'None provided'}`,
    '',
    'Please let me know availability and the next steps. Thank you.'
  );
  return lines.join('\n');
}

function syncContractFields(form) {
  const extra = form.querySelector('[data-contract-fields]');
  if (!extra) return;
  const picked = form.querySelector('input[name="contract_type"]:checked');
  const commercial = picked && String(picked.value).indexOf('Commercial') === 0;
  extra.hidden = !commercial;
}

document.querySelectorAll('form#booking').forEach(form => {
  form.querySelectorAll('input[name="contract_type"]').forEach(input => {
    input.addEventListener('change', () => syncContractFields(form));
  });
  syncContractFields(form);
});

const bookingForm = document.getElementById('booking');
if (bookingForm) bookingForm.addEventListener('submit', event => {
  event.preventDefault();
  const formData = new FormData(bookingForm);
  const name = String(formData.get('name') || '').trim();
  const phone = String(formData.get('phone') || '').trim();
  const service = String(formData.get('service') || '').trim();
  const location = String(formData.get('location') || '').trim();
  const otherLocation = String(formData.get('other_location') || '').trim();
  const date = String(formData.get('date') || '').trim();
  const details = String(formData.get('details') || '').trim();
  const error = document.querySelector('.form-error');

  if (!name || !phone || !service || !location) {
    if (error) error.textContent = 'Please complete your name, phone number, service and location.';
    return;
  }
  if (error) error.textContent = '';
  const message = buildBookingMessage({
    name,
    phone,
    service,
    location,
    otherLocation,
    date,
    details,
    contractType: formData.get('contract_type'),
    frequency: formData.get('frequency'),
    businessType: formData.get('business_type'),
  });

  window.open(`https://wa.me/254740292662?text=${encodeURIComponent(message)}`, '_blank', 'noopener');
});

function trackContactClick(eventName) {
  const pagePath = window.location.pathname;
  if (typeof gtag === 'function') {
    gtag('event', eventName, { page_path: pagePath });
  } else {
    window.dataLayer = window.dataLayer || [];
    window.dataLayer.push({ event: eventName, page_path: pagePath });
  }
}

document.addEventListener('click', event => {
  const link = event.target.closest && event.target.closest('a[href]');
  if (!link) return;
  const href = link.getAttribute('href') || '';
  if (href.indexOf('tel:') === 0) {
    trackContactClick('call_click');
  } else if (href.indexOf('wa.me/') !== -1 || href.indexOf('whatsapp.com/') !== -1) {
    trackContactClick('whatsapp_click');
  }
});

const yearElement = document.getElementById('year');
if (yearElement) yearElement.textContent = new Date().getFullYear();

const otherLocationSelect = document.querySelector('select[name="other_location"]');
if (otherLocationSelect) {
  otherLocationSelect.addEventListener('change', () => {
    const locInput = document.querySelector('input[name="location"]');
    if (locInput && otherLocationSelect.value && otherLocationSelect.value !== 'Other / Not listed') {
      locInput.value = otherLocationSelect.value;
    }
  });
}
