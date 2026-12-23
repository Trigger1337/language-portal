const rates = { economy: 700, comfort: 900, premium: 1200 };
function calculatePrice(duration, count, tariff) {
  if (![45, 60, 90].includes(duration) || !Number.isInteger(count) || count < 1 || count > 100 || !Object.hasOwn(rates, tariff)) return null;
  const unit = rates[tariff] * duration / 60;
  return { unit, total: unit * count };
}
function validate(data) {
  const errors = {};
  if (!/^[А-Яа-яЁё]+(?: +[А-Яа-яЁё]+)*$/.test(data.full_name) || data.full_name.length > 160) errors.full_name = 'Введите ФИО кириллицей, используя только буквы и пробелы.';
  if (!/^\+7\([0-9]{3}\)-[0-9]{3}-[0-9]{2}-[0-9]{2}$/.test(data.phone)) errors.phone = 'Введите номер в формате +7(XXX)-XXX-XX-XX.';
  if (!/^[^\s@]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$/.test(data.email) || data.email.length > 254) errors.email = 'Введите корректный адрес электронной почты.';
  if (!['en','fr','de'].includes(data.course)) errors.course = 'Выберите курс.';
  if (data.consent !== true) errors.consent = 'Необходимо согласие на обработку данных.';
  return errors;
}
if (typeof module !== 'undefined') module.exports = { calculatePrice, validate };
if (typeof document !== 'undefined') {
  const reviews = [
    ['«Мне стало проще говорить по-английски в поездках.»', 'Анна'],
    ['«Нравится, что в небольшой группе каждый успевает поговорить.»', 'Дмитрий'],
    ['«Удобно совмещать уроки с учебой и работой.»', 'Мария']
  ];
  let slide = 0;
  if (document.getElementById('next')) {
    function showReview(step) {
      slide = (slide + step + reviews.length) % reviews.length;
      document.getElementById('review-text').textContent = reviews[slide][0];
      document.getElementById('review-author').textContent = reviews[slide][1];
      document.getElementById('review-count').textContent = '0' + (slide + 1) + ' / 03';
    }
    document.getElementById('prev').onclick = () => showReview(-1);
    document.getElementById('next').onclick = () => showReview(1);
  }
  const duration = document.getElementById('duration');
  if (duration) {
    const count = document.getElementById('count');
    const format = number => new Intl.NumberFormat('ru-RU').format(number) + ' ₽';
    function updatePrice() {
      const result = calculatePrice(Number(duration.value), Number(count.value), document.querySelector('[name=tariff]:checked').value);
      document.getElementById('result').textContent = result ? format(result.total) : '–';
      document.getElementById('formula').textContent = result ? format(result.unit) + ' × ' + count.value + ' занятий' : 'Проверьте количество занятий';
      document.getElementById('calc-error').textContent = result ? '' : 'Введите целое число от 1 до 100.';
    }
    duration.onchange = updatePrice; count.oninput = updatePrice;
    document.querySelectorAll('[name=tariff]').forEach(t => t.onchange = updatePrice);
    updatePrice();
  }
  const form = document.getElementById('signup');
  if (form) {
    const course = new URLSearchParams(location.search).get('course');
    if (['en','fr','de'].includes(course)) form.elements.course.value = course;
    const fields = ['full_name','phone','email','course','consent'];
    const status = document.getElementById('status');
    function showErrors(errors) {
      fields.forEach(name => {
        document.getElementById(name + '-error').textContent = errors[name] || '';
        form.elements[name].setAttribute('aria-invalid', String(Boolean(errors[name])));
      });
    }
    form.addEventListener('submit', async event => {
      event.preventDefault();
      status.textContent = ''; status.className = 'status';
      const data = Object.fromEntries(new FormData(form));
      fields.slice(0, 4).forEach(name => { data[name] = (data[name] || '').trim(); });
      data.consent = form.elements.consent.checked;
      const errors = validate(data);
      showErrors(errors);
      const first = Object.keys(errors)[0];
      if (first) { form.elements[first].focus(); return; }
      const button = form.querySelector('button'); button.disabled = true;
      try {
        const response = await fetch('/api/applications', {method:'POST', headers:{'Content-Type':'application/json'}, body:JSON.stringify(data)});
        const result = await response.json();
        if (!response.ok) {
          showErrors(result.errors || {});
          status.textContent = result.message || 'Проверьте данные.'; status.className = 'status error';
        } else {
          status.textContent = 'Заявка №' + result.id + ' сохранена. Спасибо!';
          form.reset();
        }
      } catch {
        status.textContent = 'Не удалось сохранить заявку. Проверьте запуск сервера.'; status.className = 'status error';
      } finally { button.disabled = false; }
    });
  }
}
