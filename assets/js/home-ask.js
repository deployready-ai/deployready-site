/* Homepage ask box: the placeholder types out real questions people ask, one after another,
   so visitors see the range of things they can ask. It stops as soon as the box has focus or text,
   and with reduced motion it swaps whole questions instead of typing them. */
(function () {
  var input = document.getElementById("heroQ");
  if (!input) return;

  var QUESTIONS = [
    "Which AI skills should I learn to stay employable?",
    "Will AI take my job, and what can I do about it?",
    "Is ChatGPT or Claude better for my work?",
    "How do I use AI to write a better resume?",
    "Can I learn AI without knowing how to code?",
    "Where should my small business start with AI?",
    "Is it safe to paste company data into AI tools?",
    "Why is our AI pilot not making it to production?",
    "Which AI course is actually worth paying for?",
    "How do I get my team to actually use AI?",
    "What does an AI agent do that a chatbot can't?",
    "How much does it cost to build an AI chatbot?"
  ];
  var PREFIX = "e.g. ";
  var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var i = 0, timer = null;

  function idle() { return document.activeElement !== input && !input.value; }
  function set(text) { input.setAttribute("placeholder", PREFIX + text); }
  function later(fn, ms) { clearTimeout(timer); timer = setTimeout(fn, ms); }

  function type(q, n) {
    if (!idle()) return;
    set(q.slice(0, n) + (n < q.length ? "▍" : ""));
    if (n < q.length) later(function () { type(q, n + 1); }, 38);
    else later(erase.bind(null, q, q.length), 2600);
  }
  function erase(q, n) {
    if (!idle()) return;
    set(q.slice(0, n));
    if (n > 0) later(function () { erase(q, n - 1); }, 14);
    else { i = (i + 1) % QUESTIONS.length; later(function () { type(QUESTIONS[i], 0); }, 300); }
  }
  function swap() {
    if (!idle()) return;
    i = (i + 1) % QUESTIONS.length;
    set(QUESTIONS[i]);
    later(swap, 4000);
  }
  function start() {
    clearTimeout(timer);
    if (reduce) later(swap, 4000);
    else later(erase.bind(null, QUESTIONS[i], QUESTIONS[i].length), 2600);
  }

  // While someone is typing, show a steady example; when they leave an empty box, start again.
  input.addEventListener("focus", function () { clearTimeout(timer); set(QUESTIONS[i]); });
  input.addEventListener("blur", function () { if (!input.value) start(); });
  document.addEventListener("visibilitychange", function () {
    if (document.hidden) clearTimeout(timer); else if (idle()) start();
  });

  set(QUESTIONS[0]);
  start();
})();
