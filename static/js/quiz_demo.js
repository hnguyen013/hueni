/** Quiz: select answers, confirm, then show feedback and a final score. */
(function () {
  'use strict';

  var SELECTED = ['ring-2', 'ring-primary', 'border-primary'];
  var CORRECT = ['bg-secondary-container', 'text-on-secondary-container', 'border-secondary'];
  var WRONG = ['bg-error-container', 'text-on-error-container', 'border-error'];

  function initQuizCard(card) {
    var questions = Array.from(card.querySelectorAll('.quiz-question'));
    var progressLabel = card.querySelector('.quiz-progress');
    var progressBar = card.querySelector('.quiz-progress-bar');
    var doneEl = card.querySelector('.quiz-done');
    var scoreEl = card.querySelector('.quiz-score');
    var tallyEl = card.querySelector('.quiz-tally');
    var score = 0;
    var answered = 0;

    function updateTally() {
      tallyEl.textContent = 'Đúng: ' + score + ' câu · Sai: ' + (answered - score)
        + ' câu · Đã trả lời: ' + answered + '/' + questions.length;
    }
    if (!questions.length) return;

    function showQuestion(index) {
      questions.forEach(function (q, i) { q.classList.toggle('hidden', i !== index); });
      doneEl.classList.add('hidden');
      progressLabel.textContent = 'Câu ' + (index + 1) + '/' + questions.length;
      progressBar.style.width = ((index + 1) / questions.length * 100) + '%';
    }

    questions.forEach(function (question, index) {
      var choices = Array.from(question.querySelectorAll('.quiz-choice'));
      var multiple = choices.filter(function (c) { return c.dataset.correct === 'true'; }).length > 1;
      var submit = question.querySelector('.quiz-submit');
      var next = question.querySelector('.quiz-next');
      var feedback = question.querySelector('.quiz-feedback');
      var explanation = question.querySelector('.quiz-explanation');
      question.querySelector('.quiz-instruction').textContent = multiple
        ? 'Chọn tất cả đáp án đúng, rồi bấm Kiểm tra đáp án.'
        : 'Chọn một đáp án, rồi bấm Kiểm tra đáp án.';

      choices.forEach(function (choice) {
        choice.addEventListener('click', function () {
          if (question.dataset.answered === 'true') return;
          var selected = choice.getAttribute('aria-pressed') !== 'true';
          if (!multiple) {
            choices.forEach(function (c) {
              c.setAttribute('aria-pressed', 'false');
              c.classList.remove.apply(c.classList, SELECTED);
            });
          }
          choice.setAttribute('aria-pressed', String(selected));
          SELECTED.forEach(function (name) { choice.classList.toggle(name, selected); });
          submit.disabled = !choices.some(function (c) { return c.getAttribute('aria-pressed') === 'true'; });
        });
      });

      submit.addEventListener('click', function () {
        if (question.dataset.answered === 'true' || submit.disabled) return;
        question.dataset.answered = 'true';
        var correct = choices.every(function (c) {
          return (c.getAttribute('aria-pressed') === 'true') === (c.dataset.correct === 'true');
        });
        answered += 1;
        if (correct) score += 1;
        updateTally();
        choices.forEach(function (c) {
          c.disabled = true;
          c.classList.remove.apply(c.classList, SELECTED);
          c.classList.remove('border-outline-variant');
          var right = c.dataset.correct === 'true';
          var selected = c.getAttribute('aria-pressed') === 'true';
          if (right) c.classList.add.apply(c.classList, CORRECT);
          else if (selected) c.classList.add.apply(c.classList, WRONG);
          else c.classList.add('opacity-60');
        });
        feedback.textContent = correct ? 'Chính xác! +1 điểm.'
          : 'Chưa chính xác. Các đáp án đúng được tô xanh. Cần chọn đủ đáp án đúng và không chọn đáp án sai.';
        if (explanation) explanation.classList.remove('hidden');
        submit.classList.add('hidden');
        next.classList.remove('hidden');
      });

      next.addEventListener('click', function () {
        if (question.dataset.answered !== 'true') return;
        if (index < questions.length - 1) showQuestion(index + 1);
        else {
          questions.forEach(function (q) { q.classList.add('hidden'); });
          scoreEl.textContent = 'Đúng: ' + score + ' câu · Sai: ' + (questions.length - score)
            + ' câu · Tổng: ' + questions.length + ' câu — Điểm: ' + (score / questions.length * 10).toLocaleString('vi-VN', { maximumFractionDigits: 1 }) + '/10';
          doneEl.classList.remove('hidden');
          progressLabel.textContent = 'Hoàn thành';
        }
      });
    });

    card.querySelector('.quiz-restart').addEventListener('click', function () {
      score = 0;
      answered = 0;
      updateTally();
      scoreEl.textContent = '';
      questions.forEach(function (question) {
        question.dataset.answered = 'false';
        question.querySelectorAll('.quiz-choice').forEach(function (c) {
          c.disabled = false;
          c.setAttribute('aria-pressed', 'false');
          c.classList.remove.apply(c.classList, SELECTED.concat(CORRECT, WRONG, ['opacity-60']));
          c.classList.add('border-outline-variant');
        });
        question.querySelector('.quiz-feedback').textContent = '';
        question.querySelector('.quiz-submit').disabled = true;
        question.querySelector('.quiz-submit').classList.remove('hidden');
        question.querySelector('.quiz-next').classList.add('hidden');
        var explanation = question.querySelector('.quiz-explanation');
        if (explanation) explanation.classList.add('hidden');
      });
      showQuestion(0);
    });
    updateTally();
    showQuestion(0);
  }

  function init() { document.querySelectorAll('.quiz-card').forEach(initQuizCard); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
})();
