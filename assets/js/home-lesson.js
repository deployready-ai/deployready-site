// DeployReady: "AI lesson of the day" on the homepage. One AI concept a day, explained in
// plain words with an everyday example, so anyone can follow it. Changes at midnight
// (visitor's local time); ?lesson=<slug> opens a specific lesson for sharing.
(function () {
  var box = document.getElementById('lesson');
  if (!box) return;

  // t: term, c: category, one: one-line answer, how: how it works in plain words,
  // eg: everyday example, seen: where you'll meet it.
  var LESSONS = [
    { t: 'Random forest', c: 'Machine learning method',
      one: 'A way of making predictions by asking many simple decision trees and going with the majority.',
      how: 'One decision tree is a chain of yes/no questions, and on its own it can be fooled by quirks in the data. A random forest builds hundreds of slightly different trees, each trained on a random slice of the examples, then lets them vote. The mistakes of individual trees tend to cancel out, so the group is more reliable than any single tree.',
      eg: 'Imagine guessing whether it will rain tomorrow. Instead of trusting one friend, you ask 100 friends who each looked at slightly different clues (clouds, wind, the forecast, their knee aches) and you go with the majority answer.',
      seen: 'Banks deciding whether a transaction looks like fraud, doctors’ tools estimating health risks, and shops predicting which customers might leave.' },
    { t: 'Large language model (LLM)', c: 'Generative AI',
      one: 'The AI behind chatbots: a model that writes text by predicting the most likely next word, again and again.',
      how: 'An LLM is trained on a huge amount of text and learns which words tend to follow which. When you ask a question, it doesn’t look up a stored answer. It builds a reply one small piece at a time, each time choosing a likely continuation. That’s why it sounds fluent, and also why it can sound confident when it’s wrong.',
      eg: 'Think of your phone’s keyboard suggesting the next word, scaled up enormously. It has read so much that it can continue a whole essay, email or recipe, not just one word.',
      seen: 'Chat assistants, writing tools in email and documents, customer service chat, and coding assistants.' },
    { t: 'Overfitting', c: 'Machine learning concept',
      one: 'When an AI model memorises its training examples instead of learning the general pattern, so it fails on new data.',
      how: 'A model learns from examples. If it becomes too closely tuned to those exact examples, including their noise and accidents, it looks brilliant in testing on data it has seen but does badly in the real world. Engineers guard against this by always testing on examples the model has never seen.',
      eg: 'A student memorises last year’s exam answers word for word. They’d score 100% on that exact paper, but a new question on the same topic leaves them stuck.',
      seen: 'Any AI that works great in a demo and disappoints in real use. It’s one of the most common reasons AI pilots fail.' },
    { t: 'Embeddings', c: 'How AI understands meaning',
      one: 'A way of turning words, sentences or images into lists of numbers so that similar meanings end up close together.',
      how: 'Computers can’t compare meanings directly, but they can compare numbers. An embedding model converts each piece of text into a long list of numbers, like coordinates on a map. Texts about similar things land near each other, even if they use completely different words.',
      eg: 'On a map of meanings, “puppy” and “young dog” sit almost on top of each other, “kitten” is nearby, and “invoice” is far away in another region.',
      seen: 'Search that understands what you mean, “similar products” suggestions, and AI assistants that search company documents.' },
    { t: 'Decision tree', c: 'Machine learning method',
      one: 'A model that makes a decision by asking a series of yes/no questions, like a flowchart.',
      how: 'The computer looks at past examples and works out which question splits them best: for example, “Is income above 30,000?” Then it asks the next best question on each branch, and so on, until it reaches an answer. It’s popular because people can read the logic.',
      eg: 'Deciding what to wear: Is it raining? Yes → take a coat. No → Is it above 20°C? Yes → T-shirt. No → jumper.',
      seen: 'Loan approvals, insurance pricing and medical triage checklists, anywhere a decision needs to be explainable.' },
    { t: 'Prompt engineering', c: 'Using AI well',
      one: 'The skill of writing instructions to an AI tool so it gives you useful, accurate results.',
      how: 'AI tools only know what you tell them plus what they learned in training. Good prompts give context (who it’s for, what you already know), a clear task, the format you want and examples. Small changes in wording can change results a lot, so testing and refining matters.',
      eg: '“Write about dogs” gets something generic. “Write a 100-word note for a primary-school newsletter on keeping dogs calm during fireworks, in a friendly tone” gets something you can actually use.',
      seen: 'Every chat assistant, AI writing and image tools, and in the instructions businesses build into their AI products.' },
    { t: 'Supervised vs unsupervised learning', c: 'Machine learning concept',
      one: 'Supervised learning learns from examples with the right answers attached; unsupervised learning finds patterns with no answers given.',
      how: 'In supervised learning, every training example has a label, such as “spam” or “not spam”, and the model learns to predict the label. In unsupervised learning there are no labels; the model groups or organises the data by itself, and people then interpret the groups.',
      eg: 'Supervised: a parent shows a child pictures and says “cat”, “dog”, “cat”. Unsupervised: you tip a box of mixed Lego onto the floor and sort it into piles by colour and shape without anyone telling you the categories.',
      seen: 'Spam filters and photo tagging (supervised), and customer segmentation in marketing (unsupervised).' },
    { t: 'Hallucination', c: 'AI limitations',
      one: 'When an AI tool states something false, such as a made-up fact, quote or source, as if it were true.',
      how: 'Language models generate text that sounds plausible; they don’t check facts against a database by default. When they don’t know, they can still produce a confident, well-formed answer. Giving the AI trusted documents to quote from, and checking important facts yourself, reduces the risk.',
      eg: 'Ask for “three books about the history of umbrellas” and you might get one real book and two convincing titles, authors and years that don’t exist.',
      seen: 'Any chatbot or AI writing tool, which is why legal, medical and financial answers always need checking.' },
    { t: 'Clustering (k-means)', c: 'Machine learning method',
      one: 'A method that automatically sorts things into groups of similar items, without being told what the groups are.',
      how: 'You choose how many groups you want (that’s the “k”). The algorithm places k centre points, assigns every item to the closest centre, moves each centre to the middle of its group, and repeats until the groups stop changing.',
      eg: 'A new café owner plots every customer by how often they visit and how much they spend. Clustering reveals three groups: daily coffee regulars, weekend brunch families and occasional big spenders, each worth a different offer.',
      seen: 'Customer segments in marketing, grouping news stories by topic, and organising photos.' },
    { t: 'Retrieval-augmented generation (RAG)', c: 'Building AI systems',
      one: 'A technique where an AI first looks up relevant documents, then writes its answer using them.',
      how: 'On its own, a language model answers from memory, which can be outdated or wrong. With RAG, your question is first used to search a set of trusted documents. The best matches are handed to the model along with your question, so it can answer from them and point to its sources.',
      eg: 'An open-book exam instead of a closed-book one. The student still writes the answer, but they can check the textbook first and quote the right page.',
      seen: 'Company help desks and HR assistants that answer from internal policies, and chatbots that cite their sources.' },
    { t: 'Linear regression', c: 'Machine learning method',
      one: 'One of the simplest prediction methods: drawing the best straight line through data to estimate a number.',
      how: 'You give the computer pairs of values, such as house size and price. It finds the straight line that comes closest to all the points. To predict a new price, you look up the size on that line. It only captures straight-line relationships, but it’s fast and easy to explain.',
      eg: 'You notice your electricity bill rises by about £8 for every extra hour the heater runs each day. That “£8 per hour” is the slope of the line, and you can use it to estimate next month’s bill.',
      seen: 'Sales forecasts, pricing estimates and many business reports, often as the first model anyone tries.' },
    { t: 'Neural network', c: 'Machine learning method',
      one: 'A model made of many layers of simple connected units that together learn complex patterns.',
      how: 'Each unit does a tiny calculation and passes the result on. Early layers pick up simple features; later layers combine them into more complex ones. During training, the strength of every connection is adjusted bit by bit to reduce mistakes, until the network gets good at the task.',
      eg: 'Recognising a face: the first layers spot edges and colours, the middle layers spot eyes, noses and mouths, and the final layers recognise whose face it is, much like assembling a jigsaw from pieces.',
      seen: 'Face unlock on phones, voice assistants, translation apps and every modern chatbot.' },
    { t: 'Tokens', c: 'How AI reads text',
      one: 'The small chunks of text, often parts of words, that AI models read and write.',
      how: 'Before a model processes text, it breaks it into tokens. Common words are often one token; rarer words are split into pieces. Models have limits on how many tokens they can handle at once, and many AI services charge per token, so tokens are the “unit of measure” for AI usage.',
      eg: '“Unbelievable” might be split into “un”, “believ” and “able”. A typical English page of about 500 words is roughly 650 tokens.',
      seen: 'AI pricing pages, usage limits in chat tools and “message too long” errors.' },
    { t: 'Reinforcement learning', c: 'Machine learning method',
      one: 'Learning by trial and error: an AI tries actions and gets rewards or penalties, and gradually learns what works.',
      how: 'Nobody gives the AI the right answers. Instead it acts, sees what happens and receives a score. Over thousands or millions of attempts, it learns which choices lead to higher rewards in the long run.',
      eg: 'Training a dog with treats. Sit when asked → treat. Jump on the sofa → no treat. Over time the dog learns which behaviours pay off, without ever being shown a rulebook.',
      seen: 'Game-playing AI, robots learning to walk, and fine-tuning chatbots to give more helpful answers.' },
    { t: 'Context window', c: 'How AI reads text',
      one: 'How much text an AI model can take into account at once, including your conversation and any documents.',
      how: 'Everything the model “sees” in a request (instructions, chat history, pasted files and its own reply) has to fit in the context window, measured in tokens. Anything outside it is invisible to the model, which is why very long chats can “forget” early details.',
      eg: 'Like a desk: you can only work with the papers that fit on it. A bigger desk lets you spread out a whole report, but if it overflows, the oldest pages fall off the edge.',
      seen: 'Long chats that lose track, limits on how big a file you can upload, and pricing for large documents.' },
    { t: 'Precision and recall', c: 'Measuring AI',
      one: 'Two ways to measure how good a detector is: how often its alarms are right, and how many real cases it catches.',
      how: 'Precision asks: of everything the AI flagged, how much was really a hit? Recall asks: of all the real hits, how many did the AI find? Improving one often hurts the other, so teams choose the balance that suits the job.',
      eg: 'A spam filter with high precision rarely sends real emails to spam, but may let some spam through. One with high recall catches nearly all spam, but sometimes buries an important email.',
      seen: 'Fraud detection, medical screening and content moderation, where missing a case and raising a false alarm have different costs.' },
    { t: 'Transformer', c: 'How modern AI works',
      one: 'The neural network design behind today’s chatbots and most modern AI, built around a mechanism called attention.',
      how: 'Older models read text one word at a time and struggled with long sentences. A transformer looks at all the words together and works out which words matter most to each other. That made it possible to train much bigger models on much more data, which led to modern AI assistants.',
      eg: 'In “The trophy didn’t fit in the suitcase because it was too big,” a transformer can link “it” to “trophy” by weighing every word in the sentence at once, just as you do without thinking.',
      seen: 'The “T” in GPT. Chatbots, translation, image generators and speech recognition all use it.' },
    { t: 'Fine-tuning', c: 'Building AI systems',
      one: 'Extra training that adapts an existing AI model to a specific task, style or subject.',
      how: 'Training a large model from scratch is hugely expensive. Fine-tuning starts from a model that already understands language and trains it a little more on a smaller, focused set of examples, so it picks up your terms, tone or task.',
      eg: 'A qualified chef joining a sushi restaurant doesn’t relearn cooking. They spend a few weeks learning that kitchen’s recipes and style.',
      seen: 'Customer service bots trained on a company’s past replies, and models specialised for medical or legal language.' },
    { t: 'Anomaly detection', c: 'Machine learning use',
      one: 'Using AI to spot things that are unusual compared with normal patterns.',
      how: 'The model learns what “normal” looks like from lots of everyday data. Then it flags anything that doesn’t fit, such as a transaction, sensor reading or login that’s out of character, so a person can check it.',
      eg: 'Your bank texts you when your card is suddenly used in another country at 3 a.m. for an expensive purchase, because it doesn’t match your usual spending.',
      seen: 'Card fraud alerts, factory machines that warn before they break, and IT security systems.' },
    { t: 'Diffusion model', c: 'Generative AI',
      one: 'The kind of AI behind most image generators: it creates pictures by gradually turning random noise into an image.',
      how: 'During training, the model watches real images get slowly covered in noise, and learns to reverse each step. To create a new image, it starts from pure static and removes noise step by step, guided by your text description, until a clear picture appears.',
      eg: 'Like a sculptor who starts with a rough block and chips away a little at a time, checking against the description, until the statue emerges.',
      seen: 'AI image tools, AI photo editing, and increasingly AI video generation.' },
    { t: 'Training, validation and test data', c: 'Machine learning concept',
      one: 'Splitting data into separate sets: one to learn from, one to tune with and one to give a fair final grade.',
      how: 'If you test a model on the same examples it learned from, it will look better than it really is. So teams hold back data. The training set teaches the model, the validation set helps choose settings, and the test set is used once at the end to estimate real-world performance.',
      eg: 'A teacher uses homework to teach, practice quizzes to see what needs work, and a final exam with new questions to see what students really learned.',
      seen: 'Every serious AI project. “What was it tested on?” is one of the best questions to ask about any AI claim.' },
    { t: 'Recommendation system', c: 'Machine learning use',
      one: 'AI that suggests what you might like next, based on what you and people like you have done.',
      how: 'One common approach notices that people who liked the same things in the past tend to agree in future, and recommends what your “taste twins” enjoyed. Another looks at the features of things you liked and finds similar items. Most services mix both.',
      eg: 'A good bookshop owner who knows you loved two detective novels and says, “Customers who enjoyed those both raved about this one.”',
      seen: 'Streaming “because you watched”, online shops’ “you may also like”, and social media feeds.' },
    { t: 'AI agent', c: 'Building AI systems',
      one: 'An AI system that can carry out multi-step tasks itself, using tools such as a browser, email or other apps.',
      how: 'A chatbot answers; an agent acts. It breaks a goal into steps, chooses a tool for each step, looks at the result and decides what to do next, looping until the task is done. Because agents take actions, they need limits, approvals and logs.',
      eg: 'Asking an assistant to “find three hotels near the venue under £150 and put them in a table” and watching it search, compare and build the table, instead of just telling you how to do it.',
      seen: 'AI tools that book, file, code or research on your behalf, and automation inside business software.' },
    { t: 'Sentiment analysis', c: 'Machine learning use',
      one: 'Using AI to tell whether a piece of text is positive, negative or neutral.',
      how: 'The model is trained on many examples of text labelled with feelings. It learns which words, phrases and patterns signal happiness, anger or disappointment. Modern models also handle context, such as “not bad at all” being positive.',
      eg: 'A restaurant chain reads 10,000 online reviews in seconds and learns that complaints jumped at one branch the week the menu changed.',
      seen: 'Customer feedback dashboards, social media monitoring and call-centre analytics.' },
    { t: 'Temperature', c: 'Using AI well',
      one: 'A setting that controls how predictable or creative an AI model’s answers are.',
      how: 'When the model picks its next word, it has a list of options with probabilities. Low temperature makes it almost always pick the most likely option, giving consistent, focused answers. High temperature lets it pick less likely options more often, giving more variety, and more risk of nonsense.',
      eg: 'Low temperature is a cautious cook who always follows the recipe. High temperature is an adventurous cook who improvises: sometimes brilliant, sometimes strange.',
      seen: 'Settings in AI developer tools; apps use low values for factual tasks and higher ones for brainstorming.' },
    { t: 'Gradient boosting', c: 'Machine learning method',
      one: 'A method that builds many small models one after another, each fixing the mistakes of the ones before it.',
      how: 'The first simple model makes predictions and gets some wrong. The next model focuses on those errors, and the next on what’s still wrong, and so on. Added together, these small corrections produce a very accurate model. It’s a favourite for data in tables.',
      eg: 'Learning a song on the piano: you play it through, note the bars you got wrong, practise just those, play again, and fix the next weakest part, until the whole piece is right.',
      seen: 'Credit scoring, insurance pricing, demand forecasting and many winning entries in data science competitions.' },
    { t: 'Computer vision', c: 'Machine learning use',
      one: 'AI that understands images and video, such as recognising objects, faces, text or defects.',
      how: 'A model is trained on huge numbers of labelled images and learns visual patterns, from edges and textures up to whole objects. It can then label what’s in a new image, find where things are, or read text in a photo.',
      eg: 'Pointing your phone camera at a restaurant menu in another language and seeing it translated on screen.',
      seen: 'Face unlock, self-checkout scanners, quality checks in factories, medical scans and self-driving features.' },
    { t: 'Knowledge distillation', c: 'Building AI systems',
      one: 'Training a small, cheap AI model to copy a large, expensive one.',
      how: 'The big “teacher” model answers lots of questions, and the small “student” model is trained to match those answers. The student ends up much smaller and faster, and keeps much of the teacher’s skill for the tasks it was trained on.',
      eg: 'A senior expert writes a short, practical handbook for new staff. The handbook doesn’t contain everything the expert knows, but it covers most day-to-day questions quickly.',
      seen: 'AI that runs on your phone, and the “mini” or “fast” versions of AI models that cost less.' },
    { t: 'Bias in AI', c: 'Responsible AI',
      one: 'When an AI system treats some people or groups unfairly, usually because of patterns in its training data.',
      how: 'AI learns from past data, and the past contains unfairness, gaps and imbalances. If a group is under-represented or was treated unfairly in the data, the model can repeat that. Teams test for bias by comparing results across groups and fixing the data or the model.',
      eg: 'A hiring tool trained mostly on past hires from one background may score equally qualified applicants from other backgrounds lower, simply because they look less like the past.',
      seen: 'Hiring tools, lending decisions, face recognition and medical AI, where fairness checks are now expected.' },
    { t: 'Few-shot prompting', c: 'Using AI well',
      one: 'Showing an AI a few examples of what you want inside your prompt, so it copies the pattern.',
      how: 'Instead of only describing the task, you include two or three worked examples. The model picks up the format, tone and level of detail from them, which is often more reliable than instructions alone.',
      eg: 'Rather than explaining your filing system to a new assistant, you show them three folders you’ve already labelled. They get the idea and label the rest the same way.',
      seen: 'Writing product descriptions in a consistent style, sorting emails into categories and extracting data in a fixed format.' },
    { t: 'Model drift', c: 'AI in production',
      one: 'When an AI model gets worse over time because the world it predicts has changed.',
      how: 'A model learns from data from a certain period. When customer habits, prices, language or the economy shift, its assumptions go out of date, and accuracy slowly drops. Teams monitor live performance and retrain when it slips.',
      eg: 'A sat-nav with a map from five years ago: still useful, but it keeps sending you down a road that’s now closed, and it doesn’t know about the new bypass.',
      seen: 'Fraud models after scammers change tactics, demand forecasts after a big event, and spam filters facing new spam.' },
    { t: 'Natural language processing (NLP)', c: 'Machine learning use',
      one: 'The branch of AI that helps computers understand and produce human language.',
      how: 'NLP covers tasks like translating, summarising, answering questions, spotting names and dates, and judging tone. Modern NLP mostly uses large language models, but older techniques are still used for simple, cheap tasks.',
      eg: 'Your email app suggesting “Sounds good, see you then!” as a reply, or your phone turning a voice note into text.',
      seen: 'Translation, voice assistants, autocomplete, chatbots and document search.' },
    { t: 'Explainable AI', c: 'Responsible AI',
      one: 'Methods that show why an AI system made a particular decision.',
      how: 'Many powerful models are hard to inspect directly. Explainability tools highlight which inputs pushed a decision one way or the other, such as which factors most affected a loan score, so people can check, challenge and trust the result.',
      eg: 'Instead of a bank simply saying “loan declined”, it can say the main reasons were a short credit history and high existing debt, so you know what to change.',
      seen: 'Lending, insurance, healthcare and hiring, where people have a right to understand decisions about them.' },
    { t: 'Transfer learning', c: 'Machine learning concept',
      one: 'Reusing what a model learned on one task to get a head start on a related task.',
      how: 'A model trained on a big general task, like recognising millions of everyday photos, has already learned useful basics such as edges, shapes and textures. You can reuse it and train it briefly on a smaller, specific task, needing far less data and time.',
      eg: 'Someone who already plays the guitar learns the ukulele much faster than a complete beginner, because they already understand chords and rhythm.',
      seen: 'Medical imaging tools built from general image models, and nearly every modern AI product built on a large pre-trained model.' },
    { t: 'Vector database', c: 'Building AI systems',
      one: 'A database built to store embeddings and quickly find the items closest in meaning to a query.',
      how: 'Normal databases find exact matches, like a customer ID. A vector database stores the number-lists (embeddings) that represent meaning, and finds the nearest ones to your question, even among millions of items, in a fraction of a second.',
      eg: 'Asking a librarian for “something like that book about a boy wizard at a magic school” and getting handed the right shelf, even though you never said the title.',
      seen: 'Behind AI assistants that search company documents, semantic search on websites and image similarity search.' },
    { t: 'Human in the loop', c: 'Responsible AI',
      one: 'Having a person review or approve an AI system’s work before it takes effect.',
      how: 'AI handles the volume, such as drafting, sorting or flagging, and a person checks the cases that matter before anything final happens. Their corrections can also be fed back to improve the system over time.',
      eg: 'An AI drafts replies to customer complaints, but a support agent reads and edits each one before it’s sent.',
      seen: 'Medical diagnosis support, loan decisions, content moderation and most well-run AI rollouts.' },
    { t: 'Chain-of-thought reasoning', c: 'How modern AI works',
      one: 'When an AI works through a problem step by step before giving its final answer.',
      how: 'Jumping straight to an answer works for easy questions but fails on multi-step ones. Encouraging, or training, a model to lay out intermediate steps lets it break the problem down and catch mistakes. “Reasoning models” do this automatically.',
      eg: 'Asked “If a shirt costs £20 after a 20% discount, what was the original price?”, a model that rushes might say £24. One that reasons step by step finds £20 is 80% of the price, so the original was £25.',
      seen: 'Reasoning modes in chat assistants, maths and coding help, and complex planning tasks.' },
    { t: 'Synthetic data', c: 'Machine learning concept',
      one: 'Data generated by computers, often by AI, instead of collected from the real world.',
      how: 'Real data can be scarce, expensive or private. Synthetic data imitates the patterns of real data without copying real people, so teams can train and test AI more safely. It needs checking, because mistakes in how it’s generated get learned too.',
      eg: 'A self-driving car company creates millions of simulated rainy night-time road scenes, including rare emergencies, instead of waiting years to film them for real.',
      seen: 'Training self-driving and robotics systems, testing software with realistic fake customer records, and medical research.' },
    { t: 'Quantisation', c: 'Building AI systems',
      one: 'Shrinking an AI model by storing its numbers with less precision, so it runs faster and cheaper.',
      how: 'A model is made of billions of numbers. Storing each with fewer digits makes the model much smaller and quicker, usually with only a small loss in quality. It’s a key reason some AI can run on laptops and phones.',
      eg: 'Like saving a photo as a smaller file: you can barely see the difference on your screen, but it takes a fraction of the space and sends much faster.',
      seen: 'AI features that work offline on phones, and cheaper AI models running on ordinary computers.' },
    { t: 'A/B testing', c: 'Measuring AI',
      one: 'Comparing two versions by randomly showing each to different people and measuring which works better.',
      how: 'Users are split at random into group A and group B. Each sees a different version, such as an old and a new AI feature, and you measure a result like sales or satisfaction. Random splitting makes it a fair comparison, so you know the change caused the difference.',
      eg: 'A coffee shop alternates two window signs on random days for a month and counts how many people come in, instead of just guessing which sign is better.',
      seen: 'Websites and apps testing new features, and teams proving an AI feature actually improves results.' }
  ];

  function slug(t) { return t.toLowerCase().replace(/\(.*?\)/g, '').replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, ''); }
  function $(id) { return document.getElementById(id); }

  var today = new Date();
  var start = new Date(2026, 0, 1);
  var dayIdx = Math.round((new Date(today.getFullYear(), today.getMonth(), today.getDate()) - start) / 86400000);
  var todayK = ((dayIdx % LESSONS.length) + LESSONS.length) % LESSONS.length;
  var k = todayK;
  var asked = new URLSearchParams(location.search).get('lesson');
  var sharedK = -1;
  if (asked) LESSONS.forEach(function (l, i) { if (slug(l.t) === asked) sharedK = i; });
  // Don't repeat the AI word of the day (home-hooks.js runs first): skip ahead if they match.
  var wordEl = document.getElementById('wotdWord');
  var norm = function (x) { return String(x || '').toLowerCase().replace(/\(.*?\)/g, '').replace(/s\b/g, '').replace(/[^a-z]/g, '').slice(0, 8); };
  if (wordEl) for (var n = 0; n < LESSONS.length && norm(LESSONS[todayK].t) === norm(wordEl.textContent); n++) todayK = (todayK + 17) % LESSONS.length;
  k = sharedK >= 0 ? sharedK : todayK;

  function render() {
    var l = LESSONS[k];
    $('lessonTerm').textContent = l.t;
    $('lessonCat').textContent = l.c;
    $('lessonOne').textContent = l.one;
    $('lessonHow').textContent = l.how;
    $('lessonEg').textContent = l.eg;
    $('lessonSeen').textContent = l.seen;
    $('lessonDate').textContent = k === todayK
      ? 'Today · ' + today.toLocaleDateString('en-GB', { weekday: 'long', day: 'numeric', month: 'long' })
      : k === sharedK ? 'A lesson someone shared with you' : 'Bonus lesson ' + (k + 1) + ' of ' + LESSONS.length;
  }

  $('lessonNext').addEventListener('click', function () {
    k = (k + 1) % LESSONS.length;
    render();
    if (window.gtag) window.gtag('event', 'lesson_next', { term: LESSONS[k].t });
  });
  $('lessonShare').addEventListener('click', function () {
    var l = LESSONS[k], btn = this;
    var url = 'https://deployready.ai/?lesson=' + slug(l.t) + '#lesson';
    var text = 'AI lesson of the day: ' + l.t + '. ' + l.one;
    if (window.gtag) window.gtag('event', 'lesson_share', { term: l.t });
    if (navigator.share) { navigator.share({ title: l.t + ' explained simply', text: text, url: url }).catch(function () {}); return; }
    if (navigator.clipboard) {
      navigator.clipboard.writeText(text + ' ' + url).then(function () {
        btn.textContent = 'Link copied';
        setTimeout(function () { btn.textContent = 'Share this lesson'; }, 2200);
      });
    }
  });

  window.__lessons = { LESSONS: LESSONS, slug: slug };
  render();
})();
