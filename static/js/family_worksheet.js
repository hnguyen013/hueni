/* Practice-only worksheet: no submissions are sent to a server. */
(function () {
  'use strict';
  function normalize(value) {
    return value.normalize('NFC').trim().toLocaleLowerCase('vi-VN').replace(/\s+/g, ' ').replace(/[.!?]+$/, '');
  }
  function isCorrect(field, values) {
    if (field.answers) return field.answers.some(function (answer) { return normalize(answer) === normalize(values[0] || ''); });
    return values.length === field.correct.length && field.correct.every(function (answer) { return values.includes(String(answer)); });
  }
  function wordCount(value) { return value.trim() ? value.trim().split(/\s+/u).length : 0; }
  function validLength(field, value) {
    var count = wordCount(value);
    return (!field.min_words || count >= field.min_words) && (!field.max_words || count <= field.max_words);
  }
  if (typeof module !== 'undefined' && module.exports) { module.exports = { normalize: normalize, isCorrect: isCorrect, wordCount: wordCount, validLength: validLength }; return; }
  var root = document.getElementById('family-worksheet');
  if (!root) return;
  var tasks = JSON.parse(document.getElementById('worksheet-content').textContent);
  var form = document.getElementById('worksheet-form');
  var fields = tasks.flatMap(function (t) { return t.fields; });
  var graded = fields.filter(function (f) { return f.correct || f.answers; });
  var storageKey = root.dataset.storageKey || 'hueni-family-worksheet-v1';
  var result = document.getElementById('worksheet-result');
  var inputs = Array.from(root.querySelectorAll('input[name], textarea[name], select[name]'));
  function values(id) {
    return inputs.filter(function (input) { return input.name === id && (input.type !== 'checkbox' || input.checked); })
      .map(function (input) { return input.value.trim(); }).filter(Boolean);
  }
  function complete(field) {
    if (field.optional) return true;
    if (field.show_when && !values(field.show_when.field).includes(field.show_when.value)) return true;
    var answer = values(field.id);
    if (field.kind === 'commit') return answer.length === 3;
    if (field.required_count) return answer.length === field.required_count;
    return answer.length > 0 && validLength(field, answer[0]);
  }
  var matching = fields.filter(function (field) { return field.kind === 'match'; });
  var matchHomes = {};
  matching.forEach(function (field) {
    var group = root.querySelector('[data-field="' + field.id + '"]');
    var anchor = document.createElement('span'); anchor.hidden = true; group.before(anchor); matchHomes[field.id] = anchor;
    group.draggable = true;
    group.addEventListener('dragstart', function (event) {
      if (event.target.closest('select, button, input, textarea')) { event.preventDefault(); return; }
      event.dataTransfer.setData('text/plain', field.id); event.dataTransfer.effectAllowed = 'move';
    });
  });
  root.querySelectorAll('[data-match-zone]').forEach(function (zone) {
    zone.addEventListener('dragover', function (event) { event.preventDefault(); event.dataTransfer.dropEffect = 'move'; });
    zone.addEventListener('drop', function (event) {
      event.preventDefault(); var id = event.dataTransfer.getData('text/plain');
      if (!matching.some(function (field) { return field.id === id; })) return;
      var select = root.querySelector('[data-field="' + id + '"] select');
      select.value = zone.dataset.matchZone;
      select.dispatchEvent(new Event('input', {bubbles:true}));
    });
  });
  function completedTasks() { return tasks.filter(function (t) { return t.fields.every(complete); }).length; }
  function update() {
    fields.forEach(function (field) {
      if (field.show_when) root.querySelector('[data-field="' + field.id + '"]').hidden = !values(field.show_when.field).includes(field.show_when.value);
      if (field.min_words) {
        var count = wordCount(values(field.id)[0] || '');
        var counter = root.querySelector('[data-word-count="' + field.id + '"]');
        counter.textContent = count + ' từ · Yêu cầu ' + field.min_words + '–' + field.max_words + ' từ (đếm theo khoảng trắng)' + (validLength(field, values(field.id)[0] || '') ? ' · Đủ độ dài' : ' · Cần điều chỉnh độ dài');
      }
    });
    matching.forEach(function (field) {
      var group = root.querySelector('[data-field="' + field.id + '"]');
      var answer = values(field.id)[0];
      var zone = answer === undefined ? null : root.querySelector('[data-match-zone="' + answer + '"]');
      if (zone) { if (group.parentElement !== zone) zone.appendChild(group); }
      else matchHomes[field.id].after(group);
    });
    document.getElementById('worksheet-progress').textContent = 'Đã hoàn thành ' + completedTasks() + '/' + tasks.length + ' phần';
    root.querySelectorAll('[data-tree]').forEach(function (p) {
      var labels = {tree_tradition:'Truyền thống: ',tree_person:'Người truyền cảm hứng: ',tree_action:'Hành động của em: '};
      p.textContent = labels[p.dataset.tree] + (values(p.dataset.tree)[0] || 'Chưa điền');
    });
    root.querySelectorAll('[data-ideal]').forEach(function (p) {
      var labels = {goal:'Mục tiêu: ', goal_why:'Ý nghĩa: ', step_1:'1. ', step_2:'2. ', step_3:'3. ', difficulty:'Khó khăn: ', solution:'Cách vượt qua: '};
      p.textContent = labels[p.dataset.ideal] + (values(p.dataset.ideal)[0] || 'Chưa điền');
    });
    var chosen = values('commitment');
    var card = document.getElementById('commitment-card');
    if (card) {
      card.hidden = chosen.length !== 3;
      document.getElementById('commitment-name').textContent = values('student-name')[0] || 'em';
      var list = document.getElementById('commitment-list'); list.replaceChildren();
      chosen.forEach(function (index) { var li = document.createElement('li'); li.textContent = (index === '7' && values('other_action')[0]) || fields.find(function (f) { return f.id === 'commitment'; }).options[Number(index)]; list.appendChild(li); });
      var commitment = root.querySelector('[data-field="commitment"]');
      commitment.querySelectorAll('input').forEach(function (input) { input.disabled = chosen.length === 3 && !input.checked; });
      commitment.querySelector('.field-feedback').textContent = chosen.length === 3 ? 'Em đã chọn đủ 3 việc. Hãy biến cam kết thành hành động!' : 'Chọn thêm ' + Math.max(0, 3 - chosen.length) + ' việc để tạo thẻ cam kết.';
    }
  }
  function check(field) {
    var group = root.querySelector('[data-field="' + field.id + '"]');
    var feedback = group.querySelector('.field-feedback');
    var answer = values(field.id);
    if (!answer.length) { feedback.textContent = 'Em hãy chọn hoặc điền đáp án trước khi kiểm tra.'; feedback.dataset.state = ''; return; }
    var correct = isCorrect(field, answer);
    feedback.textContent = (correct ? 'Đúng! ' : 'Chưa đúng. ') + field.explanation;
    feedback.dataset.state = correct ? 'correct' : 'wrong';
  }
  function save() {
    try {
      var data = {}; inputs.forEach(function (input) { data[input.name] = values(input.name); });
      localStorage.setItem(storageKey, JSON.stringify(data));
      document.getElementById('save-status').textContent = 'Đã lưu trên trình duyệt này. Dùng “Làm lại” để xóa bài trên máy chung.';
    } catch (_) { document.getElementById('save-status').textContent = 'Trình duyệt không cho lưu bài. Em có thể in hoặc lưu PDF trước khi đóng trang.'; }
  }
  try {
    var stored = JSON.parse(localStorage.getItem(storageKey) || 'null');
    if (stored && typeof stored === 'object') inputs.forEach(function (input) {
      var answer = stored[input.name]; if (!Array.isArray(answer) || !answer.every(function (v) { return typeof v === 'string'; })) return;
      if (input.type === 'checkbox') input.checked = answer.includes(input.value);
      else input.value = (answer[0] || '').slice(0, input.maxLength > 0 ? input.maxLength : 5000);
    });
  } catch (_) { document.getElementById('save-status').textContent = 'Không khôi phục được bài đã lưu. Em vẫn có thể làm bài bình thường.'; }
  root.addEventListener('input', function (event) {
    var group = event.target.closest('[data-field]');
    if (group && group.hasAttribute('data-graded')) { var feedback = group.querySelector('.field-feedback'); feedback.textContent = ''; feedback.dataset.state = ''; }
    result.hidden = true; update(); save();
  });
  graded.forEach(function (field) { root.querySelector('[data-field="' + field.id + '"] [data-check]').addEventListener('click', function () { check(field); }); });
  form.addEventListener('submit', function (event) {
    event.preventDefault();
    var correct = graded.filter(function (f) { return isCorrect(f, values(f.id)); }).length;
    var unanswered = graded.filter(function (f) { return !values(f.id).length; }).length;
    graded.forEach(check);
    document.getElementById('result-score').textContent = 'Đúng: ' + correct + ' · Sai: ' + (graded.length - correct - unanswered) + ' · Chưa trả lời: ' + unanswered + ' / Tổng: ' + graded.length + ' câu. Điểm: ' + (correct / graded.length * 10).toLocaleString('vi-VN', {maximumFractionDigits:1}) + '/10';
    document.getElementById('result-progress').textContent = 'Hoàn thành ' + completedTasks() + '/' + tasks.length + ' phần. Các phần tự luận không tính vào điểm kiến thức. Em có thể sửa câu trả lời rồi kiểm tra lại.';
    result.hidden = false; result.focus(); save();
  });
  document.getElementById('worksheet-reset').addEventListener('click', function () {
    if (!window.confirm('Xóa toàn bộ bài làm và bắt đầu lại trên trình duyệt này?')) return;
    inputs.forEach(function (input) { if (input.type === 'checkbox') input.checked = false; else input.value = ''; input.disabled = false; });
    root.querySelectorAll('.field-feedback').forEach(function (p) { p.textContent = ''; p.dataset.state = ''; });
    result.hidden = true; update();
    try { localStorage.removeItem(storageKey); document.getElementById('save-status').textContent = 'Đã xóa bài đã lưu trên trình duyệt này.'; } catch (_) { document.getElementById('save-status').textContent = 'Không thể truy cập bộ nhớ trình duyệt.'; }
  });
  window.addEventListener('beforeprint', function () {
    root.querySelectorAll('textarea').forEach(function (input) {
      var copy = document.createElement('p'); copy.className = 'print-answer';
      copy.textContent = input.value || '(Chưa trả lời)'; input.after(copy);
    });
  });
  window.addEventListener('afterprint', function () {
    root.querySelectorAll('.print-answer').forEach(function (p) { p.remove(); });
  });
  document.getElementById('worksheet-print').addEventListener('click', function () { window.print(); });
  update();
})();
