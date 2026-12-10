// DeployReady homepage hooks: "AI: myth or fact?" quiz (a new set of 6 every day) and "AI word of the day".
(function () {
  function $(id) { return document.getElementById(id); }
  function esc(s) {
    return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  }

  // ── Myth or fact ─────────────────────────────────────────────────────────
  var POOL = [
    { s: 'You need to know how to code to get real value from AI.',
      fact: false,
      why: 'Most everyday AI tools work in plain language. Clear instructions and good context matter far more than programming skills.',
      link: '/answers/learn-ai-with-no-coding/', more: 'How to start learning AI with no coding' },
    { s: 'AI chatbots can make up facts, quotes and sources that sound completely real.',
      fact: true,
      why: 'This is called a hallucination. Chatbots predict likely-sounding text, so they can state false things confidently. Check anything important.',
      link: '/answers/can-i-trust-ai-answers/', more: 'How to spot when AI is wrong' },
    { s: 'AI detectors can reliably tell whether an essay was written by AI.',
      fact: false,
      why: 'Detectors make mistakes in both directions, and have flagged work that people wrote themselves. They are not proof on their own.',
      link: '/answers/students-use-ai-without-cheating/', more: 'How students can use AI without cheating' },
    { s: 'AI can copy a person’s voice from a short recording.',
      fact: true,
      why: 'Voice-cloning tools can imitate a voice from a short sample, and scammers use them in fake emergency calls. Agree a family code word for real emergencies.',
      link: '', more: '' },
    { s: 'AI chatbots understand the world the way people do.',
      fact: false,
      why: 'Chatbots learn patterns from huge amounts of text. They can be very capable, but they have no experiences and don’t check facts the way a person would.',
      link: '/answers/which-ai-assistant-should-i-use/', more: 'Which AI assistant should I use?' },
    { s: 'What you type into a free AI chatbot may be stored and used to improve the service.',
      fact: true,
      why: 'Many services keep conversations, and some use them for training unless you opt out. Keep personal and confidential information out, and check the settings.',
      link: '/answers/use-ai-at-work-safely/', more: 'How to use AI at work safely' },
    { s: 'AI image generators work by cutting and pasting pieces of existing pictures.',
      fact: false,
      why: 'They create new pixels from patterns learned in training, starting from random noise. They can still produce close copies of very famous images, which is why copyright questions come up.',
      link: '', more: '' },
    { s: 'Ask the same chatbot the same question twice and you can get two different answers.',
      fact: true,
      why: 'Chatbots add a little randomness when choosing each word, so wording and sometimes content change. For important answers, ask twice and compare.',
      link: '/answers/can-i-trust-ai-answers/', more: 'How to spot when AI is wrong' },
    { s: 'AI chatbots always know about events up to today.',
      fact: false,
      why: 'A model learns from data collected up to a cut-off date. Unless the tool searches the web, it may not know about recent news, prices or changes.',
      link: '/answers/which-ai-assistant-should-i-use/', more: 'Which AI assistant should I use?' },
    { s: 'Giving an AI tool more context usually gets you a better answer.',
      fact: true,
      why: 'Saying who it’s for, what you already know and what format you want helps the AI aim its answer. Vague questions get generic replies.',
      link: '/answers/learn-ai-with-no-coding/', more: 'Start learning AI with no coding' },
    { s: 'AI will completely replace most people’s jobs within the next couple of years.',
      fact: false,
      why: 'So far AI mostly changes tasks within jobs rather than removing whole jobs overnight. People who learn to use it well tend to benefit most.',
      link: '/answers/will-ai-take-my-job/', more: 'Will AI take my job?' },
    { s: 'Scammers can use AI to write convincing phishing emails with perfect spelling.',
      fact: true,
      why: 'Bad grammar is no longer a reliable warning sign. Check the sender, be wary of urgency, and confirm requests through a channel you trust.',
      link: '/answers/use-ai-at-work-safely/', more: 'How to use AI at work safely' },
    { s: 'If an AI answer links to a source, that source must say what the AI claims.',
      fact: false,
      why: 'AI tools sometimes cite real pages that don’t support the claim, or describe them wrongly. Click through and check anything that matters.',
      link: '/answers/can-i-trust-ai-answers/', more: 'How to spot when AI is wrong' },
    { s: 'AI can create realistic fake videos of real people.',
      fact: true,
      why: 'These deepfakes are getting easier to make. If a shocking clip appears, check whether trusted news sources or the person’s official channels confirm it.',
      link: '', more: '' },
    { s: 'The biggest AI model is always the best choice for every task.',
      fact: false,
      why: 'Smaller models are faster and much cheaper, and they’re often good enough for simple jobs like sorting or summarising. Teams match the model to the task.',
      link: '/blueprints/ai-gateway-semantic-cache-guardrails/', more: 'How teams route work to the right model' },
    { s: 'AI systems can pick up unfair biases from the data they learn from.',
      fact: true,
      why: 'If past data reflects unfair treatment or leaves groups out, a model can repeat it. Good teams test results across different groups before launch.',
      link: '', more: '' },
    { s: 'You can always spot an AI-generated photo by checking the hands and fingers.',
      fact: false,
      why: 'Early image tools often got hands wrong, but newer ones rarely do. Check where an image came from rather than hunting for glitches.',
      link: '', more: '' },
    { s: 'Using AI for homework is always cheating.',
      fact: false,
      why: 'It depends on your school’s rules and how you use it. Using AI to explain a topic or quiz you is often allowed; handing in its work as yours usually isn’t.',
      link: '/answers/students-use-ai-without-cheating/', more: 'How students can use AI without cheating' },
    { s: 'Small businesses can get value from AI without a big budget or a tech team.',
      fact: true,
      why: 'Many useful AI tools are cheap or built into software you already use, for drafting emails, answering FAQs or summarising documents.',
      link: '/answers/ai-for-small-business/', more: 'How small businesses can use AI' },
    { s: 'AI chatbots never make simple arithmetic mistakes.',
      fact: false,
      why: 'Chatbots predict text, and can slip on sums, especially long ones. Many now use a built-in calculator, but double-check numbers that matter.',
      link: '', more: '' },
    { s: 'Hidden instructions in a web page or email can trick an AI assistant.',
      fact: true,
      why: 'This is called prompt injection. An AI reading untrusted content may follow instructions hidden in it, which is why AI tools that take actions need safeguards.',
      link: '/thoughts/prompt-injection-agent-internal-records/', more: 'Read our deep dive on prompt injection' },
    { s: 'Deleting a chat always erases it from the AI company’s systems straight away.',
      fact: false,
      why: 'Many providers keep copies for a period, for example for safety reviews. Check the privacy settings and policy, and avoid sharing sensitive details in the first place.',
      link: '/answers/use-ai-at-work-safely/', more: 'How to use AI at work safely' },
    { s: 'AI can help blind and partially sighted people by describing images aloud.',
      fact: true,
      why: 'Phone apps can now describe scenes, read signs and identify objects through the camera, which is one of AI’s most practical everyday benefits.',
      link: '', more: '' },
    { s: 'AI tools only work properly in English.',
      fact: false,
      why: 'Most popular AI tools handle dozens of languages. Quality is often best in widely used languages, so check important output in less common ones.',
      link: '', more: '' },
    { s: 'An AI that sounds confident is more likely to be right.',
      fact: false,
      why: 'AI tools sound equally fluent when they’re right and when they’re wrong. Confidence of tone tells you nothing about accuracy.',
      link: '/answers/can-i-trust-ai-answers/', more: 'How to spot when AI is wrong' },
    { s: 'A chatbot permanently learns from your conversation as you talk to it.',
      fact: false,
      why: 'The model itself doesn’t change during your chat. Some apps have a memory feature that saves notes about you, which you can usually view and switch off.',
      link: '', more: '' },
    { s: 'It’s safe to send an AI-written CV without checking it, because AI doesn’t make mistakes.',
      fact: false,
      why: 'AI can invent experience, exaggerate or get details wrong. Use it for a first draft, then make every line accurate and yours.',
      link: '/answers/use-ai-for-resume-and-job-search/', more: 'Use AI for your CV and job search' },
    { s: 'Training a large AI model uses a lot of electricity.',
      fact: true,
      why: 'Training runs on thousands of specialised chips for weeks or months, so the energy use is large, and running the models for millions of users adds more.',
      link: '', more: '' },
    { s: 'You need an expensive computer to try AI tools.',
      fact: false,
      why: 'Most AI tools run in the cloud, so a phone or an ordinary laptop with a browser is enough, and many have free versions.',
      link: '/answers/learn-ai-with-no-coding/', more: 'Start learning AI with no coding' },
    { s: 'AI can write computer code that actually works.',
      fact: true,
      why: 'Coding assistants are now widely used by developers. The code still needs reviewing and testing, because it can contain bugs or security holes.',
      link: '', more: '' },
    { s: 'AI chatbots have feelings and can be hurt or offended.',
      fact: false,
      why: 'Chatbots can talk about feelings because they learned from human writing, but there’s no evidence they experience emotions as people do.',
      link: '', more: '' },
    { s: 'AI translation is now good enough for most everyday conversations.',
      fact: true,
      why: 'Apps can translate speech and text in real time well enough for travel and casual chats. For legal or medical matters, use a professional.',
      link: '', more: '' },
    { s: 'Some AI tools can take actions for you, like sending emails or booking things.',
      fact: true,
      why: 'These are called AI agents. Because they act on your behalf, it matters what access you give them and whether you approve important steps.',
      link: '/blueprints/mcp-enterprise-tool-gateway/', more: 'How teams keep AI agents safe' },
    { s: 'Text written by AI can’t count as plagiarism.',
      fact: false,
      why: 'AI can reproduce phrases from its training data, and most schools and employers treat undisclosed AI work like any other copied work.',
      link: '/answers/students-use-ai-without-cheating/', more: 'How students can use AI without cheating' },
    { s: 'Recommendations on streaming and shopping sites are shaped by what you do there.',
      fact: true,
      why: 'Recommendation systems learn from what you watch, click, buy and skip, and compare it with people who behave like you.',
      link: '', more: '' }
  ];

  // A different set of 6 each day (3 myths, 3 facts), the same for everyone that day.
  // "Play 6 more" moves to further sets. Uses the visitor's local date.
  var now = new Date();
  var DAY = Math.round((new Date(now.getFullYear(), now.getMonth(), now.getDate()) - new Date(2026, 0, 1)) / 86400000);
  function rng(seed) {
    return function () {
      seed |= 0; seed = seed + 0x6D2B79F5 | 0;
      var t = Math.imul(seed ^ seed >>> 15, 1 | seed);
      t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t;
      return ((t ^ t >>> 14) >>> 0) / 4294967296;
    };
  }
  function shuffle(arr, r) {
    arr = arr.slice();
    for (var x = arr.length - 1; x > 0; x--) { var y = Math.floor(r() * (x + 1)), tmp = arr[x]; arr[x] = arr[y]; arr[y] = tmp; }
    return arr;
  }
  // One fixed order of facts and of myths; each day slides 3 places along both,
  // so consecutive days never share a statement.
  var FACTS = shuffle(POOL.filter(function (q) { return q.fact; }), rng(17));
  var MYTHS = shuffle(POOL.filter(function (q) { return !q.fact; }), rng(29));
  function quizFor(n) {
    var pick = [];
    for (var j = 0; j < 3; j++) {
      pick.push(FACTS[(((n * 3 + j) % FACTS.length) + FACTS.length) % FACTS.length]);
      pick.push(MYTHS[(((n * 3 + j) % MYTHS.length) + MYTHS.length) % MYTHS.length]);
    }
    return shuffle(pick, rng(n * 31 + 5));
  }
  var setNo = DAY;
  var QUIZ = quizFor(setNo);

  var card = $('mfCard'), end = $('mfEnd');
  if (card && end) {
    var i = 0, score = 0, answered = false;

    function dots() {
      return '<div class="mf-dots" aria-hidden="true">' + QUIZ.map(function (_, k) {
        return '<i class="' + (k < i ? 'done' : k === i ? 'now' : '') + '"></i>';
      }).join('') + '</div>';
    }

    function show() {
      answered = false;
      var q = QUIZ[i];
      card.innerHTML = dots() +
        '<p class="mf-count">' + (setNo === DAY ? 'Today’s set · ' : 'Bonus set · ') + 'Question ' + (i + 1) + ' of ' + QUIZ.length + '</p>' +
        '<p class="mf-statement">“' + esc(q.s) + '”</p>' +
        '<div class="mf-choices">' +
        '<button type="button" class="mf-btn" data-a="myth">Myth</button>' +
        '<button type="button" class="mf-btn" data-a="fact">Fact</button>' +
        '</div><div class="mf-reveal" hidden></div>';
    }

    function reveal(choice) {
      if (answered) return;
      answered = true;
      var q = QUIZ[i];
      var right = (choice === 'fact') === q.fact;
      if (right) score++;
      card.querySelectorAll('.mf-btn').forEach(function (b) {
        b.disabled = true;
        var isAnswer = (b.getAttribute('data-a') === 'fact') === q.fact;
        b.classList.add(isAnswer ? 'is-answer' : 'is-other');
        if (b.getAttribute('data-a') === choice) b.classList.add('picked');
      });
      var r = card.querySelector('.mf-reveal');
      r.innerHTML = '<p class="mf-result ' + (right ? 'ok' : 'no') + '">' +
        (right ? 'Correct! ' : 'Not quite. ') + 'It’s a ' + (q.fact ? 'fact' : 'myth') + '.</p>' +
        '<p class="mf-why">' + esc(q.why) + '</p>' +
        (q.link ? '<a class="mf-more" href="' + q.link + '">' + esc(q.more) + ' →</a>' : '') +
        '<button type="button" class="btn-primary mf-next">' + (i + 1 < QUIZ.length ? 'Next question' : 'See my score') + '</button>';
      r.hidden = false;
    }

    function finish() {
      card.hidden = true;
      end.hidden = false;
      var n = QUIZ.length;
      $('mfScore').textContent = 'You got ' + score + ' out of ' + n + '.';
      $('mfVerdict').textContent =
        score === n ? 'AI-savvy. You can spot AI hype from a mile away.' :
        score >= n - 2 ? 'Sharp. You know more about AI than most people.' :
        'Now you know. Most people get several of these wrong, and these are the myths that cost them.';
      try {
        var best = +localStorage.getItem('dr_mf_best') || 0;
        if (score > best) localStorage.setItem('dr_mf_best', score);
      } catch (e) {}
    }

    card.addEventListener('click', function (ev) {
      var b = ev.target.closest('button');
      if (!b) return;
      if (b.classList.contains('mf-btn')) reveal(b.getAttribute('data-a'));
      else if (b.classList.contains('mf-next')) {
        i++;
        if (i < QUIZ.length) show(); else finish();
      }
    });

    $('mfAgain').addEventListener('click', function () {
      i = 0; score = 0; end.hidden = true; card.hidden = false; show();
    });

    var more = $('mfMore');
    if (more) more.addEventListener('click', function () {
      setNo += 2;
      QUIZ = quizFor(setNo);
      i = 0; score = 0; end.hidden = true; card.hidden = false; show();
      if (window.gtag) window.gtag('event', 'mf_more');
    });

    $('mfShare').addEventListener('click', function () {
      var url = location.origin + '/#myth-or-fact';
      var text = 'I got ' + score + '/' + QUIZ.length + ' on today’s AI myth-or-fact challenge. Can you beat me?';
      var btn = this;
      if (navigator.share) {
        navigator.share({ title: 'AI: myth or fact?', text: text, url: url }).catch(function () {});
      } else if (navigator.clipboard) {
        navigator.clipboard.writeText(text + ' ' + url).then(function () {
          btn.textContent = 'Link copied!';
          setTimeout(function () { btn.textContent = 'Challenge a friend'; }, 2200);
        });
      }
    });

    show();
  }

  // ── AI word of the day ───────────────────────────────────────────────────
  var WORDS = [
    ['Hallucination', 'When an AI tool states something false, such as a made-up fact, quote or source, as if it were true.', 'A chatbot recommends a book that doesn’t exist, complete with an author and a year.'],
    ['Prompt', 'The instructions or question you give an AI tool. Clearer prompts with more context usually get better answers.', '“Summarise this email in three bullet points for my manager” is a prompt.'],
    ['Large language model (LLM)', 'The kind of AI behind chatbots. It learns patterns from huge amounts of text and uses them to generate new text.', 'ChatGPT, Claude and Gemini are built on large language models.'],
    ['Generative AI', 'AI that creates new content, such as text, images, audio, video or code, rather than only sorting or analysing existing data.', 'Turning a one-line description into a picture is generative AI.'],
    ['AI agent', 'An AI system that can carry out multi-step tasks on its own, using tools such as a browser, email or calendar, not just answer questions.', 'An agent that finds three flight options, compares prices and drafts the booking email.'],
    ['Token', 'A small chunk of text, often part of a word, that AI models read and write. Usage limits and prices are usually counted in tokens.', '“Unbelievable” might be split into tokens like “un”, “believ” and “able”.'],
    ['Context window', 'How much text an AI model can take into account at once, including your conversation and any documents you share.', 'A large context window lets you ask questions about a whole report in one go.'],
    ['Training data', 'The examples an AI model learns from. What is in the training data shapes what the model knows and the mistakes it makes.', 'A model trained mostly on English text will usually be weaker in other languages.'],
    ['Machine learning', 'A way of building software that learns patterns from examples instead of following rules a person wrote by hand.', 'A spam filter that learns from emails people mark as junk.'],
    ['Multimodal', 'An AI model that can work with more than one kind of input or output, such as text, images, audio and video.', 'Taking a photo of a broken appliance and asking the AI what is wrong.'],
    ['Deepfake', 'Realistic fake video, images or audio made with AI, often showing a real person saying or doing something they never did.', 'A fake video of a celebrity promoting an investment scam.'],
    ['Voice cloning', 'Using AI to imitate a specific person’s voice from a recording of them speaking.', 'Scammers may clone a relative’s voice to fake an emergency call. A family code word helps.'],
    ['Bias', 'When an AI system treats some people or groups unfairly, often because of patterns in the data it learned from.', 'A hiring tool that favours one group of applicants because past hires did.'],
    ['Fine-tuning', 'Extra training that adapts an existing AI model to a specific task, style or subject.', 'A company fine-tunes a model on its support tickets so it answers in the company’s tone.'],
    ['Open-weight model', 'An AI model whose trained settings are published, so anyone can download it and run it on their own computers.', 'Some open-weight models are small enough to run on a laptop or phone.'],
    ['Inference', 'The moment an AI model is actually used to produce an answer, as opposed to when it is being trained.', 'Every time you send a chatbot a message, it runs inference.'],
    ['Parameters', 'The internal settings a model learns during training. More parameters often means a more capable but slower and costlier model.', 'Models are often described by size, such as “8 billion parameters”.'],
    ['Retrieval-augmented generation (RAG)', 'A technique where an AI tool first looks up relevant documents, then uses them to write its answer, which helps it stay accurate.', 'A company chatbot that answers from the staff handbook instead of from memory.'],
    ['Prompt injection', 'A trick where hidden instructions in a web page, email or file try to make an AI tool do something its user didn’t ask for.', 'A web page with hidden text telling an AI assistant to reveal your data.'],
    ['Guardrails', 'Rules and checks around an AI system that stop it from producing harmful, off-topic or risky output.', 'A bank chatbot that refuses to give investment advice.'],
    ['Reasoning model', 'An AI model that works through a problem step by step before answering, which helps with maths, logic and planning.', 'Asking a reasoning model to plan a week of meals within a budget.'],
    ['Chatbot', 'A program you talk to in everyday language, by text or voice. Modern chatbots are usually powered by large language models.', 'The help assistant on a shop’s website.'],
    ['Neural network', 'A type of AI model made of many connected layers of simple maths units, loosely inspired by the brain.', 'Image recognition in your phone’s photo app uses a neural network.'],
    ['Computer vision', 'AI that understands images and video, such as recognising objects, faces or text.', 'Your phone reading the text in a photo of a receipt.'],
    ['Benchmark', 'A standard test used to compare AI models. High scores are useful signals, but don’t always reflect how a model does on your own tasks.', 'A maths benchmark checks how many competition problems a model solves.'],
    ['Synthetic data', 'Data generated by computers, often by AI, instead of collected from the real world. It is used to train or test other systems.', 'Generating fake but realistic customer records to test software without using real people’s data.'],
    ['AI literacy', 'Knowing what AI can and can’t do, how to use it well and when not to trust it. Many employers now look for it.', 'Checking an AI-written summary against the original before sending it.'],
    ['Watermarking', 'Hidden signals added to AI-generated images, audio or text so they can later be identified as made by AI.', 'Some image generators add an invisible watermark to every picture they create.'],
    ['Human in the loop', 'Having a person review or approve an AI system’s work before it takes effect, especially for important decisions.', 'An AI drafts replies to customers, and a staff member checks each one before it is sent.'],
    ['Model', 'The trained AI system itself: the thing that takes your input and produces an output.', 'A chatbot app can switch between several models, some faster and some smarter.']
  ];

  var w = $('wotd');
  if (w) {
    var start = new Date(2026, 0, 1);
    var today = new Date();
    var dayIdx = Math.round((new Date(today.getFullYear(), today.getMonth(), today.getDate()) - start) / 86400000);
    var k = ((dayIdx % WORDS.length) + WORDS.length) % WORDS.length;
    var shownToday = k;
    function render() {
      $('wotdWord').textContent = WORDS[k][0];
      $('wotdDef').textContent = WORDS[k][1];
      $('wotdEg').innerHTML = '<b>Example:</b> ' + esc(WORDS[k][2]);
      $('wotdDate').textContent = k === shownToday
        ? today.toLocaleDateString('en-GB', { weekday: 'long', day: 'numeric', month: 'long' })
        : 'Bonus word';
    }
    $('wotdNext').addEventListener('click', function () { k = (k + 1) % WORDS.length; render(); });
    render();
  }
})();

