// DeployReady: AI Strategy Lab. Three tracks (student, professional, executive).
// Each asks 5 profile questions, then turns the answers into personal guidance.
// Everything runs in the browser; answers are not sent or stored.
(function () {
  var root = document.getElementById('shipit');
  if (!root) return;

  var SITE = 'https://deployready.ai/ship-it/';

  // ── Shared reference data ──
  var INDUSTRY = {
    tech: { label: 'Technology & software', uses: ['AI coding assistants and automated code review', 'Customer support assistants', 'AI features inside your own product'] },
    fin: { label: 'Financial services & insurance', uses: ['Document processing for onboarding and claims', 'Fraud and anomaly detection', 'Assistants for advisers and service staff'] },
    health: { label: 'Healthcare & life sciences', uses: ['Clinical note and letter summarisation', 'Scheduling and patient communication', 'Research and literature search'] },
    retail: { label: 'Retail & e-commerce', uses: ['Product search and recommendations', 'Product descriptions and marketing content', 'Demand forecasting'] },
    mfg: { label: 'Manufacturing & energy', uses: ['Predictive maintenance', 'Quality inspection with computer vision', 'Assistants over manuals and procedures'] },
    public: { label: 'Public sector & education', uses: ['Answering citizen or student questions', 'Document and case processing', 'Personalised learning support'] },
    consult: { label: 'Consulting & professional services', uses: ['Research and proposal drafting', 'Contract and document review', 'Knowledge search across past work'] },
    other: { label: 'Another industry', uses: ['Drafting and summarising documents', 'Customer service assistants', 'Search across internal knowledge'] }
  };
  function industryOptions() { return Object.keys(INDUSTRY).map(function (k) { return { v: k, label: INDUSTRY[k].label }; }); }

  // ── Student ──
  var ROLES = {
    de: { name: 'Data Engineer',
      what: 'Builds the pipelines and platforms that move, clean and store data, so analysts, data scientists and AI systems can use it.',
      likes: { code: 3, systems: 3, data: 2 }, dislikes: { code: 3, cleaning: 2, ops: 2 }, field: { cs: 3, eng: 2, sci: 1 },
      now: ['SQL to an advanced level: joins and window functions', 'Python for working with data', 'How databases and files store data'],
      next: ['Pipelines with an orchestrator such as Airflow or Dagster', 'One cloud data platform (BigQuery, Snowflake, Databricks or similar)', 'Data modelling and data-quality tests'],
      later: ['Streaming data (Kafka or similar)', 'Preparing data for AI: chunking, embeddings and vector stores', 'Tuning cost and performance'],
      projects: ['A pipeline that pulls a public dataset every day, tests it and loads it into a warehouse, with a dashboard on top.', 'Turn a folder of PDFs into a searchable index that an AI assistant can answer questions from.'] },
    ds: { name: 'Data Scientist',
      what: 'Uses statistics and machine learning to answer questions, make predictions and measure whether things work.',
      likes: { math: 3, data: 3, research: 2 }, dislikes: { math: 3, ambiguity: 2, cleaning: 1 }, field: { sci: 3, cs: 2, eng: 1 },
      now: ['Statistics and probability: distributions, testing, confidence intervals', 'Python with pandas and a plotting library', 'SQL, so you can get your own data'],
      next: ['Machine learning with scikit-learn: regression, classification, validation', 'Experiment design and A/B testing', 'Explaining results to people who aren’t specialists'],
      later: ['Evaluating AI and LLM output: test sets, metrics, human review', 'Forecasting or causal inference', 'One deep-learning framework, such as PyTorch'],
      projects: ['Predict something real from a public dataset, and write up what didn’t work as well as what did.', 'Build a test set for an AI chatbot and measure how often it gets answers right.'] },
    mle: { name: 'ML / AI Engineer',
      what: 'Turns models, including large language models, into reliable products: APIs, AI assistants, agents, search over documents and the monitoring around them.',
      likes: { code: 3, systems: 2, research: 2, math: 1 }, dislikes: { code: 3, ops: 1 }, field: { cs: 3, eng: 2, sci: 1 },
      now: ['Strong Python and software habits: Git, tests, readable code', 'How LLMs work: tokens, context windows, prompting and limits', 'Calling model APIs and handling errors, cost and speed'],
      next: ['Retrieval (RAG): embeddings, vector search and reranking', 'Evaluation: test sets and automatic checks on AI output', 'Deploying a service: containers, an API, logging'],
      later: ['AI agents and tool use, with guardrails', 'Fine-tuning and making models smaller and cheaper', 'Monitoring, cost control and safety in production'],
      projects: ['An assistant that answers questions over a real set of documents, with citations and an evaluation report.', 'A small agent that uses two or three tools safely, logging every action it takes.'] },
    arch: { name: 'AI / Solutions Architect',
      what: 'Designs how AI fits into an organisation’s systems: which parts, how they connect, and how they stay secure, affordable and reliable.',
      likes: { systems: 3, biz: 2, people: 1, code: 1 }, dislikes: { people: 2, ambiguity: 2 }, field: { cs: 3, eng: 2 },
      now: ['Software and cloud basics: networks, APIs, databases', 'One programming language well (Python is a good choice)', 'How AI applications are built: RAG, agents, gateways'],
      next: ['Cloud architecture on AWS, Azure or Google Cloud', 'Security, identity and data protection', 'Explaining designs: diagrams, trade-offs and decision records'],
      later: ['Estimating what AI systems cost to run', 'Governance and responsible-AI controls', 'Talking trade-offs with business leaders'],
      projects: ['Design, and partly build, an AI assistant for an imaginary company: a diagram, a cost estimate, security notes and trade-offs.', 'Compare two ways to build the same AI feature and write a one-page decision record.'] },
    da: { name: 'Data / Business Analyst',
      what: 'Turns data into decisions: dashboards, analysis and clear recommendations for the business.',
      likes: { data: 3, biz: 3, people: 2 }, dislikes: { cleaning: 2, people: 2 }, field: { biz: 3, sci: 2, cs: 1 },
      now: ['Spreadsheets to an advanced level', 'SQL', 'Basic statistics: averages, distributions and trends'],
      next: ['A BI tool such as Power BI, Tableau or Looker', 'Telling a story with data: charts and short written recommendations', 'Using AI assistants to speed up analysis, and checking their work'],
      later: ['Python for analysis', 'Deep knowledge of one industry', 'Measuring the impact of AI projects'],
      projects: ['Analyse a public dataset and present three recommendations in a five-slide deck.', 'Build a dashboard, use an AI assistant to draft the insights, and note what it got wrong.'] },
    pm: { name: 'AI Product Manager',
      what: 'Decides which AI products to build and why, and guides the team from idea to launch: users, value, risks and measurement.',
      likes: { people: 3, biz: 3, systems: 1 }, dislikes: { people: 3, ambiguity: 3 }, field: { biz: 3, cs: 1, arts: 1, eng: 1 },
      now: ['How AI products work and fail: made-up answers, cost, speed', 'User research basics', 'Writing clear product requirements'],
      next: ['Prototyping with no-code and AI tools', 'Defining how to measure an AI feature’s success', 'Working closely with engineers and designers'],
      later: ['Responsible AI and risk', 'Pricing, and what AI features cost to run', 'Deep knowledge of one industry'],
      projects: ['Prototype an AI feature for an app you use, test it with five people and write up what you learned.', 'Write a one-page brief for an AI feature: who it’s for, how you’ll measure success and what could go wrong.'] }
  };
  var EDU_NOTE = {
    school: 'You have time on your side. Focus on maths and one programming language first, and choose a course that keeps your options open, such as computer science, maths, statistics or engineering.',
    ug: 'Use your remaining years to finish two portfolio projects and get one internship or part-time role close to data or AI.',
    pg: 'Make your thesis or research project your main portfolio piece, and pick a topic close to the role you want.',
    self: 'You can get there without a degree, but your portfolio has to do the talking. Aim for two finished, well-documented projects.'
  };
  var FIELD_LABEL = { cs: 'computer science', eng: 'engineering', sci: 'maths or science', biz: 'business', arts: 'arts or humanities', other: 'your field' };

  // ── Professional ──
  var FAMILY = {
    swe: { label: 'Software engineering', strength: 'You already write and ship software, which is the hardest part of building AI systems.' },
    data: { label: 'Data or analytics', strength: 'You know data, and data quality decides whether AI works.' },
    infra: { label: 'IT, cloud or infrastructure', strength: 'You know how to run systems securely and reliably, which is where most AI pilots struggle.' },
    prod: { label: 'Product or project management', strength: 'You know how to turn problems into products and keep stakeholders on side.' },
    ops: { label: 'Business, operations or finance', strength: 'You know the business processes AI is meant to improve, and how to measure them.' },
    mkt: { label: 'Sales, marketing or customer service', strength: 'You understand customers, and many of the first AI wins face customers.' },
    other: { label: 'Another non-technical role', strength: 'You bring domain knowledge that technical teams often lack.' }
  };
  var TARGETS = {
    mle: { name: 'ML / AI Engineer',
      path: { swe: 'natural', data: 'stretch', infra: 'stretch' },
      step: 'Many people move first into a data or automation role, then into AI engineering.',
      skills: [['Python and software engineering', ['swe', 'cs']], ['How LLMs work: context, prompting, limits', []], ['Retrieval (RAG) and vector search', ['data']], ['Evaluating AI output', ['data', 'sci']], ['Deploying and monitoring services', ['swe', 'infra']]],
      plan: ['Build a small app that calls an AI model, with tests and cost logging.', 'Add search over real documents from your industry, plus a test set of 30 real questions.', 'Deploy it, write it up, and offer to build something similar for your team.'],
      proof: 'A working AI system with an evaluation report.' },
    arch: { name: 'AI / Data Architect',
      path: { infra: 'natural', swe: 'natural', data: 'stretch', prod: 'stretch' },
      step: 'Most architects spend a few years as engineers first. A cloud or data engineering role is a good stepping stone.',
      skills: [['Cloud platforms and networking', ['infra', 'swe']], ['Data platforms and integration', ['data', 'infra']], ['AI application patterns: RAG, agents, gateways', []], ['Security, identity and governance', ['infra']], ['Cost estimates and trade-off decisions', ['ops', 'prod']]],
      plan: ['Study the main AI reference architectures and redraw one for your own company.', 'Prepare for a cloud architecture certification, focusing on its AI services.', 'Write a design and cost estimate for one real AI use case at work, and present it.'],
      proof: 'Design documents with diagrams, costs and trade-offs.' },
    aipm: { name: 'AI Product Manager',
      path: { prod: 'natural', swe: 'stretch', data: 'stretch', ops: 'stretch', mkt: 'stretch', infra: 'stretch' },
      step: 'Try owning one AI feature or internal tool in your current team first, then move into product.',
      skills: [['Product discovery and user research', ['prod', 'mkt']], ['How AI fails: made-up answers, cost, speed', ['swe', 'data']], ['Prototyping with AI tools', ['swe']], ['Measuring AI success', ['data', 'sci']], ['Managing stakeholders and risk', ['prod', 'ops', 'mkt']]],
      plan: ['List your users’ or customers’ top five pain points and rank them for AI fit.', 'Prototype a fix for the top one with no-code or AI tools, and test it with five users.', 'Write a product brief with success measures and risks, and pitch it.'],
      proof: 'A tested prototype and a product brief with clear measures.' },
    lead: { name: 'Leader of an AI-ready team',
      path: {}, // decided by years of experience
      step: 'Lead a small AI pilot or mentor others first. Formal management roles usually follow.',
      skills: [['Hands-on fluency with AI tools', []], ['Redesigning team workflows around AI', ['prod', 'ops']], ['Coaching and skilling your team', ['prod', 'mkt']], ['Measuring productivity and quality', ['data', 'ops']], ['Responsible AI and data protection', ['infra']]],
      plan: ['Use AI every day yourself, and map where your team’s time goes.', 'Pick two workflows, pilot AI with volunteers and measure before and after.', 'Share the results, train the rest of the team and agree simple usage rules.'],
      proof: 'A measured improvement in how your team works.' },
    expert: { name: 'The AI expert in your field',
      path: { swe: 'natural', data: 'natural', infra: 'natural', prod: 'natural', ops: 'natural', mkt: 'natural', other: 'natural' },
      step: '',
      skills: [['Using AI tools well, every day', []], ['Knowing where AI fails in your field', ['data', 'sci']], ['Automating repetitive tasks', ['swe', 'data', 'infra']], ['Data privacy in your industry', ['infra']], ['Teaching others', ['prod', 'mkt']]],
      plan: ['Find three repetitive tasks in your week and use AI for them, checking every output.', 'Turn the best one into a reusable template or small automation, and measure the time saved.', 'Write a one-page playbook and run a session for your team.'],
      proof: 'Measured time saved, and a playbook other people use.' },
    strategy: { name: 'AI Strategy & Consulting',
      path: { prod: 'natural', ops: 'natural' },
      step: 'Start by leading AI use-case work inside your own team, then broaden it.',
      skills: [['Business cases and ROI', ['ops', 'prod', 'biz']], ['The AI technology and vendor landscape', ['swe', 'infra', 'data']], ['Finding and prioritising use cases', ['prod', 'ops']], ['Change management and adoption', ['prod', 'mkt']], ['AI governance and risk', ['infra']]],
      plan: ['Interview five colleagues and list ten AI use cases for your organisation.', 'Score them on value and feasibility, and build a business case for the top one.', 'Present it to leadership with a pilot plan and success measures.'],
      proof: 'A prioritised list of use cases and a business case.' }
  };
  var YEARS = { y02: 0, y35: 1, y610: 2, y1115: 3, y15: 4 };
  var SENIORITY = [
    'Early in your career, depth beats breadth. Get very good at one thing, and let AI speed up the rest.',
    'You have enough experience to own something. Volunteer for the first AI project in your team.',
    'Your domain knowledge is now your biggest asset. Combine it with AI skills and you become hard to replace.',
    'Your leverage is judgment and influence. Lead an AI initiative, sponsor others and stay hands-on enough to spot hype.',
    'Your leverage is judgment and influence. Lead an AI initiative, sponsor others and stay hands-on enough to spot hype.'
  ];
  var MOVE = {
    natural: { label: 'A natural next step', time: 'about 3–6 months of focused effort' },
    stretch: { label: 'A stretch, but realistic', time: 'about 6–12 months of focused effort' },
    leap: { label: 'A big leap', time: 'about 12–24 months, ideally through a stepping-stone role' }
  };

  // ── Executive ──
  var STAGES = [
    { v: 'explore', name: 'Identify use cases', short: 'Identify',
      focus: 'Find a few use cases worth doing, not a long list.',
      actions: ['Run short workshops with each department to collect pain points, not AI ideas.', 'Score each idea on value, feasibility, data readiness and risk.', 'Pick two or three use cases, each with a named business owner and a baseline measure.', 'Give staff an approved AI tool now, so learning starts while you plan.'],
      exit: 'You have 2–3 prioritised use cases, each with an owner, a baseline and a measure of success.',
      avoid: 'A 100-idea list, or a long strategy study with nothing built.' },
    { v: 'proto', name: 'Prototype', short: 'Prototype',
      focus: 'Prove value quickly and cheaply, or stop.',
      actions: ['Time-box each prototype to 2–4 weeks with a small cross-functional team.', 'Agree before you start what result would make you stop.', 'Build a test set of real examples to measure quality, rather than relying on a demo.', 'Use hosted models and existing tools. Don’t build infrastructure yet.'],
      exit: 'The prototype beats the baseline on real data, and the people who’d use it want it.',
      avoid: 'Judging success by an impressive demo instead of measured results.' },
    { v: 'case', name: 'Cost the business case', short: 'Business case',
      focus: 'Know what it will really cost and return before you scale.',
      actions: ['Estimate the full running cost: model usage per request × volume, plus infrastructure, people and support.', 'Model savings or revenue from the prototype’s measured results, not vendor claims.', 'Include the hidden costs: data preparation, evaluation, monitoring and change management.', 'Compare build, buy and hybrid options over three years.'],
      exit: 'A business case with a payback period that Finance signs off.',
      avoid: 'Counting only licence or model costs and forgetting the people and change work.' },
    { v: 'build', name: 'Build for production', short: 'Build',
      focus: 'Make it reliable, secure and observable before real users depend on it.',
      actions: ['Put an AI gateway in front of the models for routing, cost control and logging.', 'Add guardrails, human review for high-risk decisions and an audit trail.', 'Automate evaluation, so every change is tested against your quality bar.', 'Plan the rollout and training alongside the build, not after it.'],
      exit: 'It passes quality, security and risk review, with monitoring in place.',
      avoid: 'Treating governance and logging as something to add after launch.',
      link: ['/blueprints/ai-gateway-semantic-cache-guardrails/', 'Blueprint: AI Gateway with Semantic Cache & Guardrails'] },
    { v: 'rollout', name: 'Roll out and scale', short: 'Roll out',
      focus: 'Get people using it, and prove the value at scale.',
      actions: ['Roll out in stages (5%, 25%, 100%) with clear go/no-go checks.', 'Name champions in each team and train people on their real tasks.', 'Redesign roles and workflows with the people affected.', 'Report value against the original baseline every month.'],
      exit: 'Usage is steady, value is measured, and you can repeat the process for the next use case.',
      avoid: 'Launching the tool without changing the workflow, so usage fades.' },
    { v: 'optimise', name: 'Optimise in production', short: 'Optimise',
      focus: 'Lower the cost, raise the quality, and turn one success into a platform.',
      actions: ['Send simple requests to smaller, cheaper models, and cache common answers.', 'Watch for quality drift and user feedback, and retest after every model update.', 'Reuse the platform (gateway, evaluation, governance) for the next use cases.', 'Build an internal AI community to spread what works.'],
      exit: 'A repeatable way to deliver new AI use cases in weeks, not months.',
      avoid: 'Running each new use case as a one-off project.' }
  ];
  var BLOCKERS = {
    skills: { label: 'Skills and talent', fix: ['Train leaders first, then run hands-on, role-based sessions on real tasks.', 'Pair a small internal team with an experienced partner for the first project, with knowledge transfer built in.'] },
    data: { label: 'Data quality and access', fix: ['Fix only the data your first use case needs. Don’t wait for a full data programme.', 'Name an owner for each key data source and add simple quality checks.'] },
    budget: { label: 'Budget and ROI', fix: ['Start with a use case that has a measurable baseline, so the savings can be proved.', 'Track the cost per request from day one, and send simple work to cheaper models.'] },
    governance: { label: 'Security, privacy and governance', fix: ['Publish a one-page AI usage policy and provide an approved tool.', 'Keep a register of AI use cases with risk levels, and log every AI decision.'] },
    alignment: { label: 'Leadership alignment', fix: ['Agree one or two business goals for AI at leadership level, each with a named owner.', 'Give leaders hands-on time with AI tools. It changes the conversation quickly.'] },
    adoption: { label: 'Staff adoption and change', fix: ['Involve the people doing the work in designing the new workflow.', 'Be clear about what AI means for roles, and name champions in every team.'] },
    vendors: { label: 'Choosing technology and vendors', fix: ['Use a gateway or abstraction layer, so you can change models without rewriting apps.', 'Run a short bake-off on your own data before committing to a vendor.'] }
  };
  var SIZE_NOTE = {
    xs: 'At your size, buy before you build. Use the AI features in tools you already have, and one owner can lead the effort part-time.',
    s: 'Keep it lean: one small team, off-the-shelf tools and hosted models, and one use case at a time.',
    m: 'You’re big enough for a small central AI team. Set shared rules and tools, so departments don’t each go their own way.',
    l: 'Set up an AI centre of excellence with a shared platform, governance and a portfolio of use cases across departments.',
    xl: 'At your scale, the platform and governance are the strategy: a central platform team, AI leads in each business area and a clear risk framework.'
  };
  var GOAL_MEASURE = {
    cost: 'Hours saved per process, cost per transaction and cycle time.',
    growth: 'Conversion, revenue from AI-enabled features and time to launch.',
    cx: 'Resolution time, customer satisfaction and self-service rate.',
    risk: 'Error rate, audit findings and time to detect issues.',
    people: 'Active usage, hours saved per person and skills assessments.'
  };

  // ── Tracks: questions ──
  var TRACKS = {
    student: {
      label: 'Student', tagline: 'Plan your path into AI',
      card: 'Tell us what you study, what you enjoy and where you want to go. Get a role match, a learning roadmap and project ideas.',
      questions: [
        { id: 'edu', q: 'Where are you in your education?', options: [
          { v: 'school', label: 'High school or secondary school' }, { v: 'ug', label: 'Undergraduate degree' },
          { v: 'pg', label: 'Postgraduate: Master’s or PhD' }, { v: 'self', label: 'Self-taught, bootcamp or career break' }] },
        { id: 'field', q: 'What do you study, or plan to study?', options: [
          { v: 'cs', label: 'Computer science or IT' }, { v: 'eng', label: 'Another engineering subject' },
          { v: 'sci', label: 'Maths, statistics or science' }, { v: 'biz', label: 'Business, economics or finance' },
          { v: 'arts', label: 'Arts, humanities or design' }, { v: 'other', label: 'Something else, or not decided' }] },
        { id: 'goal', q: 'Which AI career interests you most?', options: [
          { v: 'de', label: 'Data Engineer' }, { v: 'ds', label: 'Data Scientist' }, { v: 'mle', label: 'ML / AI Engineer' },
          { v: 'arch', label: 'AI / Solutions Architect' }, { v: 'da', label: 'Data / Business Analyst' },
          { v: 'pm', label: 'AI Product Manager' }, { v: 'unsure', label: 'Not sure yet: help me choose' }] },
        { id: 'likes', q: 'What do you enjoy most?', help: 'Choose up to 3.', multi: 3, options: [
          { v: 'code', label: 'Writing code and building things' }, { v: 'math', label: 'Maths and statistics' },
          { v: 'data', label: 'Digging into data to find patterns' }, { v: 'systems', label: 'Designing how systems fit together' },
          { v: 'people', label: 'Explaining, presenting and working with people' }, { v: 'biz', label: 'Solving business problems' },
          { v: 'research', label: 'Reading research and experimenting' }] },
        { id: 'dislikes', q: 'What would you rather avoid?', help: 'Choose up to 2, or “None of these”.', multi: 2, options: [
          { v: 'math', label: 'Heavy maths', short: 'heavy maths' }, { v: 'code', label: 'Coding all day', short: 'a lot of coding' },
          { v: 'people', label: 'Lots of meetings and presenting', short: 'meetings and presenting' },
          { v: 'cleaning', label: 'Repetitive data cleaning', short: 'repetitive data cleaning' },
          { v: 'ambiguity', label: 'Open-ended problems with no clear answer', short: 'open-ended problems' },
          { v: 'ops', label: 'Being on call to keep systems running', short: 'keeping systems running' },
          { v: 'none', label: 'None of these', only: true }] }
      ],
      guide: studentGuide
    },
    professional: {
      label: 'Professional', tagline: 'Grow your career with AI',
      card: 'Tell us your industry, role, experience and ambition. Get your skills gap, a 90-day plan and how big the move is.',
      questions: [
        { id: 'industry', q: 'Which industry do you work in?', options: industryOptions() },
        { id: 'family', q: 'What kind of role do you have now?', options: Object.keys(FAMILY).map(function (k) { return { v: k, label: FAMILY[k].label }; }) },
        { id: 'years', q: 'How many years of work experience do you have?', options: [
          { v: 'y02', label: '0–2 years' }, { v: 'y35', label: '3–5 years' }, { v: 'y610', label: '6–10 years' },
          { v: 'y1115', label: '11–15 years' }, { v: 'y15', label: 'More than 15 years' }] },
        { id: 'edu', q: 'What’s your educational background?', options: [
          { v: 'cs', label: 'Computer science or engineering' }, { v: 'sci', label: 'Maths, statistics or science' },
          { v: 'biz', label: 'Business, economics or an MBA' }, { v: 'other', label: 'Arts, humanities or something else' }] },
        { id: 'target', q: 'Where do you want to go next?', options: [
          { v: 'expert', label: 'Stay in my field and become its AI expert' }, { v: 'mle', label: 'Go deeper technically: ML / AI engineer' },
          { v: 'arch', label: 'Become an AI or data architect' }, { v: 'aipm', label: 'Lead AI products as a product manager' },
          { v: 'lead', label: 'Lead a team through AI change' }, { v: 'strategy', label: 'Move into AI strategy or consulting' }] }
      ],
      guide: professionalGuide
    },
    executive: {
      label: 'Executive', tagline: 'Lead AI adoption',
      card: 'Tell us your organisation, goal, stage and blockers. Get a stage-by-stage playbook and fixes for what’s holding you back.',
      questions: [
        { id: 'size', q: 'How big is your organisation?', options: [
          { v: 'xs', label: 'Fewer than 50 people' }, { v: 's', label: '50–250 people' }, { v: 'm', label: '250–1,000 people' },
          { v: 'l', label: '1,000–5,000 people' }, { v: 'xl', label: 'More than 5,000 people' }] },
        { id: 'industry', q: 'Which industry are you in?', options: industryOptions() },
        { id: 'goal', q: 'What is your AI strategy mainly for?', options: [
          { v: 'cost', label: 'Cutting cost and improving efficiency' }, { v: 'growth', label: 'Growing revenue or launching new products' },
          { v: 'cx', label: 'Improving customer experience' }, { v: 'risk', label: 'Improving quality, risk and compliance' },
          { v: 'people', label: 'Upskilling people and modernising how we work' }] },
        { id: 'stage', q: 'Which stage are you at with your main AI initiative?', options: STAGES.map(function (s, i) {
          return { v: s.v, label: (i + 1) + '. ' + s.name }; }) },
        { id: 'blockers', q: 'What’s holding you back most?', help: 'Choose up to 2.', multi: 2, options: Object.keys(BLOCKERS).map(function (k) {
          return { v: k, label: BLOCKERS[k].label }; }) }
      ],
      guide: executiveGuide
    }
  };

  // ── Helpers ──
  function track(name, params) { if (window.gtag) window.gtag('event', name, params || {}); }
  function esc(s) {
    return String(s).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  }
  function list(items) { return '<ul class="lab-list">' + items.map(function (x) { return '<li>' + esc(x) + '</li>'; }).join('') + '</ul>'; }
  function sec(title, inner, cls) { return '<section class="lab-sec' + (cls ? ' ' + cls : '') + '"><h3>' + esc(title) + '</h3>' + inner + '</section>'; }
  function opt(q, v) { return q.options.filter(function (o) { return o.v === v; })[0]; }

  var state, currentPlan = null;
  var ROLE_FOR = { student: 'Student', professional: 'Professional', executive: 'Executive' };

  function render(html, focusSel) {
    root.innerHTML = html;
    var f = root.querySelector(focusSel || 'h2');
    if (f) { f.setAttribute('tabindex', '-1'); f.focus({ preventScroll: true }); }
    var top = root.getBoundingClientRect().top + window.scrollY - 90;
    if (window.scrollY > top) window.scrollTo({ top: top, behavior: 'smooth' });
  }

  // ── Intro ──
  function intro() {
    if (history.replaceState && location.search) history.replaceState(null, '', location.pathname);
    render(
      '<div class="si-intro">' +
      '<h2>Choose your track</h2>' +
      '<p>Pick the one that fits you best. You can try the others afterwards.</p>' +
      '<div class="si-tracks">' + Object.keys(TRACKS).map(function (k) {
        var t = TRACKS[k];
        return '<button type="button" class="si-track" data-track="' + k + '">' +
          '<span class="si-track-label">' + esc(t.label) + '</span>' +
          '<strong>' + esc(t.tagline) + '</strong>' +
          '<span class="si-track-card">' + esc(t.card) + '</span>' +
          '<span class="si-track-go">Start →</span></button>';
      }).join('') + '</div>' +
      '<a class="lab-ask-link" href="#advice">Have a specific question? Ask us directly →</a></div>', 'h2');
    root.querySelectorAll('.si-track').forEach(function (btn) {
      btn.addEventListener('click', function () { start(btn.dataset.track); });
    });
  }

  function start(tk, answers) {
    state = { track: tk, i: 0, a: answers || {} };
    adviceRole(tk);
    track('lab_start', { track: tk });
    question();
  }

  // ── Questions ──
  function question() {
    var t = TRACKS[state.track], q = t.questions[state.i], n = t.questions.length;
    var cur = state.a[q.id];
    var picked = q.multi ? (cur || []) : [cur];
    render(
      '<div class="si-progress"><span>' + esc(t.label) + ' · Question ' + (state.i + 1) + ' of ' + n + '</span><div class="si-bar"><i style="width:' + (state.i / n * 100) + '%"></i></div></div>' +
      '<div class="si-card lab-q"><h2>' + esc(q.q) + '</h2>' + (q.help ? '<p class="lab-help">' + esc(q.help) + '</p>' : '') +
      '<div class="lab-options' + (q.options.length > 5 ? ' two' : '') + '" role="' + (q.multi ? 'group' : 'radiogroup') + '">' + q.options.map(function (o) {
        var on = picked.indexOf(o.v) >= 0;
        return '<button type="button" class="lab-opt' + (q.multi ? ' multi' : '') + (on ? ' on' : '') + '" data-v="' + o.v + '" ' +
          (q.multi ? 'aria-pressed="' + on + '"' : 'role="radio" aria-checked="' + on + '"') + '><span class="lab-tick" aria-hidden="true"></span><span>' + esc(o.label) + '</span></button>';
      }).join('') + '</div>' +
      '<div class="lab-nav">' +
      '<button type="button" class="lab-back">← ' + (state.i ? 'Back' : 'Change track') + '</button>' +
      (q.multi ? '<button type="button" class="btn-primary lab-continue"' + (picked.length ? '' : ' disabled') + '>' + (state.i === n - 1 ? 'See my guidance →' : 'Continue →') + '</button>' : '') +
      '</div></div>');

    root.querySelectorAll('.lab-opt').forEach(function (btn) {
      btn.addEventListener('click', function () {
        var v = btn.dataset.v;
        if (!q.multi) { state.a[q.id] = v; advance(); return; }
        var sel = (state.a[q.id] || []).slice(), o = opt(q, v);
        var at = sel.indexOf(v);
        if (at >= 0) sel.splice(at, 1);
        else if (o.only) sel = [v];
        else {
          sel = sel.filter(function (x) { return !opt(q, x).only; });
          if (sel.length >= q.multi) sel.shift();
          sel.push(v);
        }
        state.a[q.id] = sel;
        root.querySelectorAll('.lab-opt').forEach(function (b) {
          var on = sel.indexOf(b.dataset.v) >= 0;
          b.classList.toggle('on', on); b.setAttribute('aria-pressed', on);
        });
        root.querySelector('.lab-continue').disabled = !sel.length;
      });
    });
    root.querySelector('.lab-back').addEventListener('click', function () {
      if (state.i) { state.i--; question(); } else intro();
    });
    var cont = root.querySelector('.lab-continue');
    if (cont) cont.addEventListener('click', function () { if ((state.a[q.id] || []).length) advance(); });
  }

  function advance() {
    state.i++;
    if (state.i < TRACKS[state.track].questions.length) question(); else result();
  }

  // ── Guidance builders ──
  function studentGuide(a) {
    var likes = a.likes || [], dislikes = (a.dislikes || []).filter(function (d) { return d !== 'none'; });
    var dq = TRACKS.student.questions[4];
    function fit(k) {
      var r = ROLES[k], s = 50;
      likes.forEach(function (l) { s += (r.likes[l] || 0) * 6; });
      dislikes.forEach(function (d) { s -= (r.dislikes[d] || 0) * 7; });
      s += (r.field[a.field] || 0) * 4;
      return Math.max(5, Math.min(98, Math.round(s)));
    }
    var ranked = Object.keys(ROLES).map(function (k) { return { k: k, fit: fit(k) }; })
      .sort(function (x, y) { return y.fit - x.fit; });
    var unsure = a.goal === 'unsure';
    var main = unsure ? ranked[0].k : a.goal, role = ROLES[main], mainFit = fit(main);
    var best = ranked[0];

    var bars = ranked.slice(0, 3);
    if (!bars.some(function (b) { return b.k === main; })) bars[2] = { k: main, fit: mainFit };
    var fitHtml = '<div class="lab-fit">' + bars.map(function (b) {
      return '<div class="lab-fit-row' + (b.k === main ? ' main' : '') + '"><span>' + esc(ROLES[b.k].name) + '</span><div class="si-bar"><i style="width:' + b.fit + '%"></i></div><strong>' + b.fit + '%</strong></div>';
    }).join('') + '</div><p class="lab-note">Fit is based on what you enjoy, what you’d rather avoid and what you study.</p>';

    var notes = [EDU_NOTE[a.edu]];
    var clash = dislikes.filter(function (d) { return (role.dislikes[d] || 0) >= 2; });
    if (clash.length) {
      var alt = best.k !== main && best.fit >= mainFit + 10 ? best : null;
      notes.push('Heads-up: ' + role.name + ' work involves ' + clash.map(function (d) { return opt(dq, d).short; }).join(' and ') +
        ', which you said you’d rather avoid. ' + (alt ? 'Your answers fit ' + ROLES[alt.k].name + ' better (' + alt.fit + '%), so it’s worth a look.' : 'Plan extra time for it, or look for teams where it’s a smaller part of the job.'));
    } else if (!unsure && best.k !== main && best.fit >= mainFit + 15) {
      notes.push('Your interests also point strongly to ' + ROLES[best.k].name + ' (' + best.fit + '%). Keep it in mind as you learn.');
    }
    if (['de', 'ds', 'mle', 'arch'].indexOf(main) >= 0 && ['biz', 'arts', 'other'].indexOf(a.field) >= 0) {
      notes.push('Coming from ' + FIELD_LABEL[a.field] + '? Start with Python and SQL. Your background is a real advantage in teams that work closely with the business.');
    }
    if (main === 'arch' && a.edu !== 'pg') {
      notes.push('Architects usually start as engineers. A common path is 3–5 years as a software, data or ML engineer, then architect.');
    }
    if (main === 'pm' && a.edu === 'school') {
      notes.push('Product roles rarely hire straight from school. Build experience through projects, internships or a first role in analysis or engineering.');
    }

    return {
      kicker: 'Your AI career plan',
      title: (unsure ? 'Your best match: ' : 'Your target: ') + role.name,
      lead: role.what,
      body:
        sec('How well it fits you', fitHtml) +
        sec('Your learning roadmap', '<div class="lab-road">' +
          '<div><span>Start now</span>' + list(role.now) + '</div>' +
          '<div><span>Next</span>' + list(role.next) + '</div>' +
          '<div><span>Stand out</span>' + list(role.later) + '</div></div>') +
        sec('Portfolio projects to build', list(role.projects)) +
        sec('Good to know', list(notes)),
      links: [['/answers/is-ai-a-good-career/', 'Is AI a good career?'], ['/answers/ai-skills-employers-want/', 'AI skills employers want'],
              ['/answers/students-use-ai-without-cheating/', 'Use AI to study, without cheating'], ['/blueprints/', 'See how real AI systems are built']],
      share: 'I just mapped my path to ' + role.name + ' with the DeployReady AI Strategy Lab.'
    };
  }

  function professionalGuide(a) {
    var tg = TARGETS[a.target], fam = FAMILY[a.family], y = YEARS[a.years], ind = INDUSTRY[a.industry];
    var move;
    if (a.target === 'lead') move = y >= 2 ? 'natural' : y === 1 ? 'stretch' : 'leap';
    else if (a.target === 'strategy' && !tg.path[a.family]) move = (a.industry === 'consult' || y >= 2) ? 'stretch' : 'leap';
    else move = tg.path[a.family] || 'leap';
    if (a.target === 'arch' && move === 'natural' && y < 2) move = 'stretch';
    var mv = MOVE[move];

    var skills = tg.skills.map(function (s) {
      var st = s[1].indexOf(a.family) >= 0 ? ['have', 'Head start'] : s[1].indexOf(a.edu) >= 0 ? ['part', 'Partly there'] : ['build', 'To build'];
      return '<li><span>' + esc(s[0]) + '</span><em class="lab-pill ' + st[0] + '">' + st[1] + '</em></li>';
    }).join('');
    var toBuild = tg.skills.filter(function (s) { return s[1].indexOf(a.family) < 0 && s[1].indexOf(a.edu) < 0; }).length;

    var adv = [fam.strength,
      'Your ' + ind.label.toLowerCase() + ' experience: you know the problems AI should solve there, which most AI specialists don’t.'];
    if (y >= 2) adv.push('Your years of experience give you credibility. People will listen when you say what works.');

    var notes = [SENIORITY[y]];
    if (move === 'leap' && tg.step) notes.push(tg.step);

    var who = a.target === 'expert' ? 'Become the AI expert in ' + fam.label.toLowerCase() : 'From ' + fam.label.toLowerCase() + ' to ' + tg.name;
    return {
      kicker: 'Your AI career guidance',
      title: who,
      lead: '<span class="lab-pill move ' + move + '">' + mv.label + '</span> Expect ' + mv.time + '. You have a head start on ' + (5 - toBuild) + ' of the 5 key skills.',
      leadHtml: true,
      body:
        sec('Your advantage', list(adv)) +
        sec('Your skills gap', '<ul class="lab-skills">' + skills + '</ul>') +
        sec('Your 90-day plan', '<ol class="lab-steps">' + tg.plan.map(function (p, i) {
          return '<li><span>Month ' + (i + 1) + '</span>' + esc(p) + '</li>'; }).join('') + '</ol>' +
          '<p class="lab-note">What to show at the end: ' + esc(tg.proof) + '</p>') +
        sec('AI use cases to get involved in: ' + ind.label, list(ind.uses)) +
        sec('Good to know', list(notes)),
      links: [['/answers/ai-skills-employers-want/', 'AI skills employers want'], ['/answers/use-ai-at-work-safely/', 'Use AI at work safely'],
              ['/thoughts/', 'AI Thoughts: technical deep dives'], ['/blueprints/', 'AI Blueprints']],
      share: 'I just built my AI career plan (' + tg.name + ') with the DeployReady AI Strategy Lab.'
    };
  }

  function executiveGuide(a) {
    var si = 0;
    STAGES.forEach(function (s, i) { if (s.v === a.stage) si = i; });
    var st = STAGES[si], ind = INDUSTRY[a.industry], next = STAGES[si + 1];
    var journey = '<ol class="lab-journey">' + STAGES.map(function (s, i) {
      return '<li class="' + (i < si ? 'done' : i === si ? 'now' : '') + '"><b>' + (i + 1) + '</b><span>' + esc(s.short) + '</span></li>';
    }).join('') + '</ol>';
    var blockers = (a.blockers || []).map(function (b) {
      return '<div class="lab-block"><strong>' + esc(BLOCKERS[b].label) + '</strong>' + list(BLOCKERS[b].fix) + '</div>';
    }).join('');
    var useCases = si <= 1 ? sec('Use cases to consider: ' + ind.label, list(ind.uses)) : '';
    return {
      kicker: 'Your AI adoption guidance',
      title: 'You’re at stage ' + (si + 1) + ': ' + st.name,
      lead: st.focus,
      body:
        sec('Your adoption journey', journey, 'lab-sec-journey') +
        sec('Do these next', '<ol class="lab-steps plain">' + st.actions.map(function (x) { return '<li>' + esc(x) + '</li>'; }).join('') + '</ol>' +
          (st.link ? '<a class="si-bp" href="' + st.link[0] + '">' + esc(st.link[1]) + ' →</a>' : '')) +
        sec('Clear your blockers', blockers) +
        sec('Fit it to your organisation', list([SIZE_NOTE[a.size], 'Measure what matters for your goal: ' + GOAL_MEASURE[a.goal].charAt(0).toLowerCase() + GOAL_MEASURE[a.goal].slice(1)])) +
        useCases +
        sec(next ? 'Ready for “' + next.name + '” when' : 'You’re doing well when', '<p class="lab-p">' + esc(st.exit) + '</p><p class="lab-avoid"><strong>Avoid:</strong> ' + esc(st.avoid) + '</p>'),
      links: [['/blueprints/', 'AI Blueprints'], ['/toolkits/', 'AI Toolkit: governance and ROI templates'], ['/radar/', 'AI Radar'], ['/answers/use-ai-at-work-safely/', 'Use AI at work safely']],
      share: 'I just mapped our AI adoption stage and next steps with the DeployReady AI Strategy Lab.'
    };
  }

  // ── Encode / decode answers (for "copy link to my plan") ──
  function encode(tk, a) {
    return TRACKS[tk].questions.map(function (q) {
      var v = a[q.id]; return q.multi ? (v || []).join('-') : v;
    }).join('.');
  }
  function decode(tk, s) {
    var t = TRACKS[tk]; if (!t || !s) return null;
    var parts = s.split('.'); if (parts.length !== t.questions.length) return null;
    var a = {};
    for (var i = 0; i < parts.length; i++) {
      var q = t.questions[i];
      if (q.multi) {
        var vs = parts[i].split('-').filter(Boolean);
        if (!vs.length || vs.length > q.multi || vs.some(function (v) { return !opt(q, v); })) return null;
        a[q.id] = vs;
      } else {
        if (!opt(q, parts[i])) return null;
        a[q.id] = parts[i];
      }
    }
    return a;
  }

  // ── Result ──
  function result(shared) {
    var tk = state.track, t = TRACKS[tk], g = t.guide(state.a);
    var url = SITE + '?t=' + tk + '&p=' + encode(tk, state.a);
    currentPlan = { track: t.label, title: g.title, url: url };
    adviceKnowsPlan();
    if (!shared && history.replaceState) history.replaceState(null, '', '?t=' + tk + '&p=' + encode(tk, state.a));
    if (!shared) track('lab_complete', { track: tk });

    var summary = t.questions.map(function (q) {
      var v = state.a[q.id], vals = q.multi ? v : [v];
      return '<li><span>' + esc(q.q) + '</span>' + esc(vals.map(function (x) { return opt(q, x).label; }).join(', ')) + '</li>';
    }).join('');
    var others = Object.keys(TRACKS).filter(function (k) { return k !== tk; });

    render(
      '<div class="si-result lab-result">' +
      (shared ? '<div class="si-challenge">Someone shared their AI Strategy Lab plan with you. <button type="button" class="lab-own">Make your own →</button></div>' : '') +
      '<div class="lab-head"><span class="si-kicker">' + esc(t.label) + ' · ' + esc(g.kicker) + '</span>' +
      '<h2>' + esc(g.title) + '</h2><p>' + (g.leadHtml ? g.lead : esc(g.lead)) + '</p></div>' +
      '<div class="lab-plan">' + g.body + '</div>' +
      '<div class="si-next-steps"><h3>Keep learning</h3><div class="si-more">' + g.links.map(function (l) {
        return '<a href="' + l[0] + '">' + esc(l[1]) + ' →</a>'; }).join('') + '</div>' +
      '<p class="lab-ask-cta">Want advice for your exact situation?<a href="#advice">Ask us directly, free →</a></p></div>' +
      '<details class="si-recap"><summary>Your answers</summary><ul class="lab-answers">' + summary + '</ul></details>' +
      '<div class="si-share"><span>Save or share your plan:</span>' +
      '<button type="button" class="si-share-btn" data-net="copy">Copy link</button>' +
      '<button type="button" class="si-share-btn" data-net="print">Print or save as PDF</button>' +
      '<a class="si-share-btn" data-net="linkedin" target="_blank" rel="noopener" href="https://www.linkedin.com/sharing/share-offsite/?url=' + encodeURIComponent(SITE) + '">LinkedIn</a>' +
      '<span class="si-copied" role="status"></span></div>' +
      '<div class="si-again">' +
      '<button type="button" class="btn-outline si-replay" data-act="edit">Change my answers</button>' +
      others.map(function (k) { return '<button type="button" class="btn-outline si-replay" data-track="' + k + '">Try the ' + esc(TRACKS[k].label) + ' track</button>'; }).join('') +
      '</div>' +
      '<p class="lab-privacy">Your answers aren’t stored or sent anywhere, and we never ask who you are. This guidance is general, so adapt it to your situation.</p>' +
      '</div>');

    root.querySelectorAll('.si-share-btn').forEach(function (el) {
      el.addEventListener('click', function () {
        track('lab_share', { network: el.dataset.net, track: tk });
        if (el.dataset.net === 'print') { window.print(); return; }
        if (el.dataset.net !== 'copy') return;
        var msg = root.querySelector('.si-copied');
        (navigator.clipboard ? navigator.clipboard.writeText(url) : Promise.reject())
          .then(function () { msg.textContent = 'Link copied. It reopens this plan.'; })
          .catch(function () { msg.textContent = url; });
      });
    });
    root.querySelectorAll('.si-replay').forEach(function (btn) {
      btn.addEventListener('click', function () {
        if (btn.dataset.act === 'edit') start(tk, state.a); else start(btn.dataset.track);
      });
    });
    var own = root.querySelector('.lab-own');
    if (own) own.addEventListener('click', intro);
  }


  // ── Ask us directly: custom questions, answered by email ──
  var aForm = document.getElementById('adviceForm');
  function adviceRole(tk) {
    if (!aForm) return;
    var sel = aForm.elements.role;
    if (sel && !sel.dataset.touched && ROLE_FOR[tk]) sel.value = ROLE_FOR[tk];
  }
  function adviceKnowsPlan() {
    if (!aForm) return;
    adviceRole(state.track);
    var row = aForm.querySelector('.lab-advice-plan');
    if (row) row.hidden = false;
  }
  if (aForm) {
    var C = window.DR_CONFIG || {};
    var aMsg = document.getElementById('adviceMsg');
    aForm.elements.role.addEventListener('change', function () { this.dataset.touched = '1'; });
    aForm.addEventListener('submit', function (e) {
      e.preventDefault();
      aMsg.textContent = '';
      var f = aForm.elements;
      if (f.botcheck.checked) return;
      var q = f.question.value.trim(), em = f.email.value.trim();
      f.question.classList.remove('invalid'); f.email.classList.remove('invalid');
      if (q.length < 10) { f.question.classList.add('invalid'); aMsg.textContent = 'Please type your question.'; f.question.focus(); return; }
      if (!em || !f.email.checkValidity()) { f.email.classList.add('invalid'); aMsg.textContent = 'Please enter a valid email, so we can reply.'; f.email.focus(); return; }
      var data = {
        source: 'strategy-lab', question: q, email: em, name: f.name.value.trim(), role: f.role.value,
        plan: currentPlan && f.attach.checked ? currentPlan.track + ' track · ' + currentPlan.title : '',
        plan_link: currentPlan && f.attach.checked ? currentPlan.url : '',
        page: location.pathname, submitted_at: new Date().toISOString()
      };
      var btn = aForm.querySelector('.ask-submit'), label = btn.textContent;
      btn.disabled = true; btn.textContent = 'Sending…';
      var send = C.askIntakeEndpoint
        ? fetch(C.askIntakeEndpoint, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(data) })
            .then(function (r) { if (!r.ok) throw new Error('HTTP ' + r.status); })
        : fetch('https://api.web3forms.com/submit', {
            method: 'POST', headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
            body: JSON.stringify(Object.assign({
              access_key: C.web3formsKey,
              subject: 'AI Strategy Lab question: ' + q.slice(0, 60) + (q.length > 60 ? '…' : ''),
              from_name: 'DeployReady AI Strategy Lab', replyto: em
            }, data))
          }).then(function (r) { return r.json(); }).then(function (d) { if (!d.success) throw new Error(d.message); });
      send.then(function () {
        if (f.subscribe.checked && window.DR_subscribe) window.DR_subscribe(em, 'strategy-lab').catch(function () {});
        track('lab_advice_sent', { role: data.role || 'none', with_plan: !!data.plan_link });
        aForm.hidden = true;
        var done = document.getElementById('adviceDone');
        document.getElementById('adviceDoneText').textContent =
          'Thanks' + (data.name ? ', ' + data.name : '') + '. We’ll reply to ' + em + '. If you don’t see our reply, check your spam folder for an email from DeployReady.';
        done.hidden = false; done.focus();
      }).catch(function () {
        aMsg.textContent = 'Sorry, that didn’t send. Please try again, or email info@deployready.ai.';
        btn.disabled = false; btn.textContent = label;
      });
    });
  }

  // Expose the data for tests.
  window.__strategyLab = { TRACKS: TRACKS, ROLES: ROLES, TARGETS: TARGETS, STAGES: STAGES, decode: decode, encode: encode };

  var p = new URLSearchParams(location.search), shared = decode(p.get('t'), p.get('p'));
  if (shared) { state = { track: p.get('t'), i: 0, a: shared }; result(true); }
  else intro();
})();
