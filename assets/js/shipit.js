// DeployReady: AI Strategy Lab. Three tracks (student, professional, executive),
// 7 decisions each. Every choice moves the track's four meters; the final meters
// decide the outcome, the score, the style and the personal next steps.
(function () {
  var root = document.getElementById('shipit');
  if (!root) return;

  var SITE = 'https://deployready.ai/ship-it/';
  var START = 50;
  var BP = {
    gateway: { href: '/blueprints/ai-gateway-semantic-cache-guardrails/', label: 'Blueprint: AI Gateway with Semantic Cache & Guardrails' },
    rag: { href: '/blueprints/agentic-rag-self-correcting/', label: 'Blueprint: Agentic RAG with Self-Correcting Retrieval' },
    mcp: { href: '/blueprints/mcp-enterprise-tool-gateway/', label: 'Blueprint: MCP Enterprise Tool Gateway' },
    radar: { href: '/radar/', label: 'Follow the AI Radar' },
    thoughts: { href: '/thoughts/', label: 'Read AI Thoughts' }
  };
  var VERDICT = { best: 'Strong call', mixed: 'Trade-off', risky: 'Risky call' };

  // verdict: best | mixed | risky. d: meter changes.
  var TRACKS = {
    student: {
      label: 'Student', tagline: 'Your first year with AI',
      card: 'Learn AI the right way: study, projects, privacy and a portfolio that gets noticed.',
      setup: 'You’re starting a new year of study. AI tools are everywhere, and your teachers all have different rules. Make 7 decisions that shape how you learn.',
      meters: [{ k: 'u', label: 'Understanding' }, { k: 'i', label: 'Integrity' }, { k: 'k', label: 'Skills' }, { k: 'p', label: 'Portfolio' }],
      lessonLabel: 'What to remember',
      scenarios: [
        { title: 'The first assignment', text: 'An essay is due Friday. A chatbot could write the whole thing in 30 seconds. What do you do?', options: [
          { label: 'Paste in the question and hand in what it writes.', verdict: 'risky', d: { u: -12, i: -15, k: 0, p: 0 },
            outcome: 'You get a decent grade. A week later your teacher asks you to explain your argument in class, and you can’t.',
            lesson: 'If AI does the thinking, you get the grade without the learning, and exams and interviews test the learning.' },
          { label: 'Ask AI to explain the topic and quiz you, then write the essay yourself and note how you used AI.', verdict: 'best', d: { u: 12, i: 10, k: 6, p: 0 },
            outcome: 'The essay takes longer, but you understand it. Your note on how you used AI earns a comment for honesty.',
            lesson: 'Use AI as a tutor, not a ghostwriter. Being open about how you used it builds trust with your teachers.' },
          { label: 'Avoid AI completely. It feels like cheating.', verdict: 'mixed', d: { u: 5, i: 6, k: -10, p: 0 },
            outcome: 'You get a good grade, while classmates who used AI as a study partner pick up a skill you haven’t.',
            lesson: 'Check your course’s AI policy. Most allow AI for learning when you say how you used it. Avoiding it entirely is a missed chance to practise.' }
        ] },
        { title: 'The confident mistake', text: 'The chatbot tells you a historical date with total confidence. It’s wrong. Why did it happen?', options: [
          { label: 'That chatbot is broken. Switch to another one.', verdict: 'mixed', d: { u: -6, i: 0, k: 4, p: 0 },
            outcome: 'The new chatbot gets that date right and a different fact wrong the next day.',
            lesson: 'Every language model can make things up. Switching tools doesn’t fix this; checking sources does.' },
          { label: 'Learn how language models predict likely words, and check key facts against a real source.', verdict: 'best', d: { u: 14, i: 6, k: 6, p: 0 },
            outcome: 'You now know why AI “hallucinates”, and you catch two more errors before they reach your work.',
            lesson: 'AI generates plausible text, not verified facts. Knowing that is the most useful AI skill you can have.' },
          { label: 'It’s right most of the time. Don’t worry about it.', verdict: 'risky', d: { u: -12, i: -8, k: 0, p: -6 },
            outcome: 'A made-up statistic ends up in your presentation, and someone in the audience spots it.',
            lesson: '“Usually right” isn’t good enough for facts you put your name to. Check anything that matters.' }
        ] },
        { title: 'What to learn first', text: 'You have a few hours a week this term to learn AI. Where do you put them?', options: [
          { label: 'Start with the maths of neural networks: linear algebra, calculus, training from scratch.', verdict: 'mixed', d: { u: 10, i: 0, k: -6, p: -8 },
            outcome: 'You learn a lot of theory, but after eight weeks you still haven’t built anything, and your motivation fades.',
            lesson: 'The theory matters later. Most people learn faster by building something first and filling in the theory as they need it.' },
          { label: 'Learn Python basics and good prompting, then build one small project that calls an AI model.', verdict: 'best', d: { u: 6, i: 0, k: 14, p: 8 },
            outcome: 'By the end of the term you have a working tool and a list of questions about how it works, which is the best way to start learning.',
            lesson: 'Build, break, understand. A small working project teaches more than ten tutorials.' },
          { label: 'Collect certificates from as many short online AI courses as you can.', verdict: 'risky', d: { u: -4, i: 0, k: -8, p: -10 },
            outcome: 'Your LinkedIn shows eight certificates. In an interview you’re asked what you built, and you have no answer.',
            lesson: 'Certificates show you started. Projects show you can do the work.' }
        ] },
        { title: 'Data and privacy', text: 'At your part-time job, you want AI to tidy a spreadsheet of customer names, emails and phone numbers. What do you do?', options: [
          { label: 'Paste it into a free chatbot. It’s faster.', verdict: 'risky', d: { u: -4, i: -16, k: 4, p: 0 },
            outcome: 'The job takes two minutes. Your manager later explains that customer data can’t leave the company’s systems.',
            lesson: 'What you type into a free AI tool may be stored or used for training. Personal data needs permission and the right tool.' },
          { label: 'Remove the personal details first, or ask which AI tool the company has approved.', verdict: 'best', d: { u: 6, i: 12, k: 6, p: 4 },
            outcome: 'You use the approved tool, finish the job, and your manager asks you to show others how.',
            lesson: 'Protecting data is part of using AI well. Remove what isn’t needed, and use tools your organisation trusts.' },
          { label: 'Never use AI for anything involving data.', verdict: 'mixed', d: { u: 0, i: 6, k: -8, p: 0 },
            outcome: 'You stay safe, but you spend an afternoon on a job that could take ten minutes with the approved tool.',
            lesson: 'The answer isn’t “never”. It’s knowing which data, which tool and who to ask.' }
        ] },
        { title: 'The group project', text: 'A teammate submits AI-generated code for your project. It works, but they can’t explain how.', options: [
          { label: 'It works. Submit it.', verdict: 'risky', d: { u: -10, i: -8, k: -6, p: -4 },
            outcome: 'In the demo, the examiner changes one input and the code breaks. Nobody on the team can fix it.',
            lesson: 'Code you can’t explain is code you can’t fix. Understanding it is part of the job.' },
          { label: 'Review it together line by line, add a few tests, and note which parts AI helped write.', verdict: 'best', d: { u: 10, i: 8, k: 10, p: 4 },
            outcome: 'You find and fix one bug. The whole team can now explain the code, and the demo goes smoothly.',
            lesson: 'Professionals review AI-written code the same way they review a colleague’s: read it, test it, own it.' },
          { label: 'Rewrite it all yourself overnight.', verdict: 'mixed', d: { u: 6, i: 4, k: 6, p: -8 },
            outcome: 'The code is solid, but you’re exhausted and your teammate learns nothing.',
            lesson: 'Fix the process, not just the code. Teach the team to review AI output together.' }
        ] },
        { title: 'Your portfolio', text: 'You’re applying for an internship. What do you show the recruiter?', options: [
          { label: 'A chatbot clone built by following a video tutorial.', verdict: 'mixed', d: { u: 0, i: 0, k: 4, p: -4 },
            outcome: 'The recruiter has seen fifty of these this month.',
            lesson: 'Tutorials are a good start. Change something, solve a real problem, and the project becomes yours.' },
          { label: 'A small tool that solves a real problem (for example, turning course outlines into a study plan), with a short write-up of what failed and how you tested it.', verdict: 'best', d: { u: 6, i: 4, k: 8, p: 16 },
            outcome: 'The interview turns into a conversation about your project. You get the offer.',
            lesson: 'A real problem, honest testing and a clear write-up beat any list of buzzwords.' },
          { label: 'Add “AI, Machine Learning, LLMs, Prompt Engineering” to the skills section of your CV.', verdict: 'risky', d: { u: 0, i: -8, k: 0, p: -14 },
            outcome: 'An applicant tracking system lets you through, and the first technical question stops you.',
            lesson: 'Claimed skills without evidence hurt more than they help. Show, don’t list.' }
        ] },
        { title: 'Keeping up', text: 'A new AI model seems to launch every week, and you feel behind. What’s your plan?', options: [
          { label: 'Follow every launch and thread on social media.', verdict: 'risky', d: { u: -10, i: 0, k: -8, p: 0 },
            outcome: 'You know the name of every new model and haven’t used any of them properly.',
            lesson: 'Following the news isn’t the same as learning. Hype moves faster than understanding.' },
          { label: 'A weekly habit: read one good explainer, try one hands-on experiment, and write down what you learned.', verdict: 'best', d: { u: 10, i: 0, k: 10, p: 6 }, link: 'thoughts',
            outcome: 'In three months you have a notebook of experiments and a much clearer view of what actually matters.',
            lesson: 'Small, steady practice beats trying to keep up with everything.' },
          { label: 'Ignore AI news until you graduate.', verdict: 'mixed', d: { u: -6, i: 0, k: -4, p: 0 },
            outcome: 'You stay focused, but you graduate into a job market that moved without you.',
            lesson: 'You don’t need every update, but you do need a steady connection to what’s changing.' }
        ] }
      ],
      endings: {
        fail: {
          i: ['An integrity problem', 'Shortcuts with AI caught up with you. Your teachers now question work that really is yours.'],
          u: ['Grades without understanding', 'AI got the work done, but you can’t explain it, and the exams are coming.'],
          k: ['All theory, no practice', 'You know a lot about AI, but you haven’t built the hands-on skills to use it.'],
          p: ['Nothing to show yet', 'You’ve learned things, but there’s no project a recruiter can see.']
        },
        tiers: [[85, 'AI-ready learner', 'You use AI to learn faster, honestly and with real projects to show for it.'],
                [65, 'On the right track', 'Good instincts. A few choices cost you learning or credibility, and they’re easy to fix.'],
                [0, 'Getting there', 'You’ve started, but your approach needs work. The steps below will help most.']]
      },
      styleLabel: 'Your learner style',
      styles: {
        balanced: ['The All-Rounder', 'Balanced and ready. Next: specialise in one area that excites you.'],
        u: ['The Deep Thinker', 'You want to know how things work. Next: turn that understanding into a project people can see.'],
        i: ['The Trusted Learner', 'You use AI honestly and carefully. Next: push your hands-on skills further.'],
        k: ['The Builder', 'You learn by making things. Next: make sure you understand, and can explain, what you build.'],
        p: ['The Showcaser', 'You know how to present your work. Next: back it up with depth.']
      },
      stepsTitle: 'Your learning path',
      tips: {
        u: [['Learn how AI works, in plain English and without code.', '/answers/learn-ai-with-no-coding/'],
            ['Check AI answers before you trust them.', '/answers/can-i-trust-ai-answers/']],
        i: [['Use AI for study without crossing the line.', '/answers/students-use-ai-without-cheating/'],
            ['Add a one-line note on how you used AI to every assignment.', '']],
        k: [['Build one small project that calls an AI model this month.', '/blueprints/'],
            ['Find the AI assistant that suits how you work.', '/answers/which-ai-assistant-should-i-use/']],
        p: [['Write up one project: the problem, what failed and how you tested it.', ''],
            ['See which AI skills employers actually look for.', '/answers/ai-skills-employers-want/']]
      },
      more: [['/answers/', 'AI Answers'], ['/thoughts/', 'AI Thoughts'], ['/blueprints/', 'AI Blueprints']]
    },

    professional: {
      label: 'Professional', tagline: 'Stay relevant in the next 12 months',
      card: 'Use AI at work, build skills that last, handle complex topics and grow your career.',
      setup: 'You’re five years into your career at a mid-size company. Your employer has just rolled out AI tools, and your manager wants to know how you’ll use them. Make 7 decisions that shape your next 12 months.',
      meters: [{ k: 'p', label: 'Productivity' }, { k: 'd', label: 'Skill depth' }, { k: 'c', label: 'Credibility' }, { k: 'g', label: 'Career growth' }],
      lessonLabel: 'Career lesson',
      scenarios: [
        { title: 'The new assistant', text: 'Your company gives everyone an AI assistant. How do you start?', options: [
          { label: 'Use it for everything and send its output straight to stakeholders.', verdict: 'risky', d: { p: 8, d: -6, c: -16, g: 0 },
            outcome: 'You’re twice as fast for three weeks, until a client email goes out with a made-up figure in it.',
            lesson: 'AI speeds up drafting, but you own the result. Every output that leaves your hands needs your review.' },
          { label: 'List your week, find three repetitive tasks, use AI for the first drafts, check every output, and track the time saved.', verdict: 'best', d: { p: 14, d: 6, c: 8, g: 4 },
            outcome: 'You save five hours a week and can prove it. Your manager asks how you did it.',
            lesson: 'Start with your own workflow. Measure what changes, and keep yourself as the quality check.' },
          { label: 'Wait for the official training in the third quarter.', verdict: 'mixed', d: { p: -10, d: 4, c: 0, g: -4 },
            outcome: 'The training is useful, but by then your colleagues have three months of practice.',
            lesson: 'Formal training helps, but hands-on practice is how you build fluency. Start small now.' }
        ] },
        { title: 'Which skills to build', text: 'You have about four hours a week for learning. What do you invest in?', options: [
          { label: 'Prompt engineering tricks and templates.', verdict: 'mixed', d: { p: 6, d: -6, c: 0, g: 0 },
            outcome: 'Your prompts improve, and then a new model makes half your tricks unnecessary.',
            lesson: 'Prompting matters, but tricks age fast. The lasting skills are clear thinking, clear writing and knowing how the systems work.' },
          { label: 'Deepen your domain expertise and learn how AI systems really work: retrieval, evaluation, cost and limits.', verdict: 'best', d: { p: 4, d: 14, c: 8, g: 6 },
            outcome: 'You become the person who can say when AI will help your team and when it won’t.',
            lesson: 'Domain knowledge plus AI literacy is the combination that’s hard to replace. AI makes experts faster; it doesn’t replace judgment.' },
          { label: 'Quit and retrain as a machine-learning researcher.', verdict: 'risky', d: { p: -10, d: 6, c: -4, g: -12 },
            outcome: 'Eighteen months of study later, you’re competing with PhDs and have left your domain advantage behind.',
            lesson: 'Most AI careers aren’t research roles. Bringing AI into the field you already know is usually the faster route.' }
        ] },
        { title: 'The wrong answers', text: 'Your team built an AI assistant over internal documents. Sometimes it answers wrongly, and your manager asks you why.', options: [
          { label: '“The model hallucinates. We need a bigger model.”', verdict: 'mixed', d: { p: 0, d: -6, c: -6, g: 0 },
            outcome: 'The bigger model costs three times as much and still gives some of the same wrong answers.',
            lesson: 'Most wrong answers in document assistants come from retrieval: the right document was never found. A bigger model won’t fix missing context.' },
          { label: 'Check retrieval first: build a test set of 30 real questions, see whether the right documents are found, and measure before changing anything.', verdict: 'best', d: { p: 4, d: 14, c: 10, g: 4 }, link: 'rag',
            outcome: 'You find that outdated documents are causing most of the errors. Fixing them improves accuracy more than any model change.',
            lesson: 'Evaluate before you optimise. A small test set of real questions is the most valuable tool an AI team has.' },
          { label: 'Add “Do not make things up” to the prompt.', verdict: 'risky', d: { p: 0, d: -10, c: -10, g: 0 },
            outcome: 'The answers sound more cautious and are just as wrong.',
            lesson: 'Instructions can’t create knowledge the model doesn’t have. Fix the inputs, then measure.' }
        ] },
        { title: 'The AI agent', text: 'Your manager wants an AI agent that updates customer records automatically. You’re asked to design it.', options: [
          { label: 'Give it full write access to the CRM so it can be really useful.', verdict: 'risky', d: { p: 8, d: -6, c: -16, g: -4 },
            outcome: 'On day three it merges 200 duplicate records that weren’t duplicates.',
            lesson: 'Agents act, so their mistakes have consequences. Limit what they can touch.' },
          { label: 'Start read-only, require human approval for changes, limit its tools, and log every action.', verdict: 'best', d: { p: 4, d: 10, c: 10, g: 6 }, link: 'mcp',
            outcome: 'It’s slower at first, but nothing breaks, and the approval logs show exactly where it can safely be trusted with more.',
            lesson: 'Give agents the least access they need, and widen it step by step as you build evidence.' },
          { label: 'Refuse. Agents aren’t ready.', verdict: 'mixed', d: { p: 0, d: 0, c: 4, g: -8 },
            outcome: 'You avoid the risk, and another team builds it without the safeguards you would have added.',
            lesson: 'Saying “not like that” is more useful than saying “no”. Shape risky ideas instead of blocking them.' }
        ] },
        { title: 'The big promise', text: 'A senior leader asks you in a meeting: “Can AI cut our team’s workload in half?”', options: [
          { label: '“Yes, easily.” It sounds ambitious.', verdict: 'risky', d: { p: 0, d: 0, c: -16, g: 4 },
            outcome: 'The 50% goes into the budget plan. Six months later you’ve reached 15%, and you’re the one who promised 50.',
            lesson: 'Over-promising on AI damages credibility fast. Commit to measuring, not to a number.' },
          { label: '“Let me run a two-week test on one task and come back with real numbers.”', verdict: 'best', d: { p: 6, d: 6, c: 14, g: 8 },
            outcome: 'You report a measured 30% saving on that task, with clear caveats. Leadership trusts your numbers from then on.',
            lesson: 'Measured results with honest limits are how professionals earn a voice in AI decisions.' },
          { label: '“It’s mostly hype.”', verdict: 'mixed', d: { p: 0, d: 0, c: 2, g: -10 },
            outcome: 'You sound cautious, and the leader asks someone else to look into it.',
            lesson: 'Scepticism is healthy, but it needs evidence too. Test before you dismiss.' }
        ] },
        { title: 'Making it visible', text: 'You’re saving five hours a week with AI. What do you do with that?', options: [
          { label: 'Keep it quiet and enjoy the extra time.', verdict: 'mixed', d: { p: 6, d: 0, c: 0, g: -10 },
            outcome: 'Life is easier, and your work looks exactly the same to everyone else.',
            lesson: 'Unseen improvements don’t help your career. Share what works.' },
          { label: 'Write a short playbook, run a lunch-and-learn, and offer to help another team set it up.', verdict: 'best', d: { p: 4, d: 4, c: 8, g: 16 },
            outcome: 'Three teams adopt your approach, and your name comes up when a new AI lead role opens.',
            lesson: 'Teaching others turns a personal shortcut into organisational value, and that is what gets noticed.' },
          { label: 'Post on LinkedIn that you “automated your job”, with screenshots of your workflow.', verdict: 'risky', d: { p: 0, d: 0, c: -16, g: 4 },
            outcome: 'The post does well, until someone spots internal data in a screenshot.',
            lesson: 'Share lessons, never internal data. Your credibility inside the company matters more than likes outside it.' }
        ] },
        { title: 'Your 12-month plan', text: 'It’s time for your annual review. What goes into your development plan?', options: [
          { label: 'A list of AI certificates to complete.', verdict: 'mixed', d: { p: 0, d: 4, c: 0, g: -6 },
            outcome: 'You complete them all. The review asks what changed in your work, and the answer is “not much”.',
            lesson: 'Learning counts when it changes what you deliver. Tie every course to something you’ll apply.' },
          { label: 'Own one AI-enabled process end to end with a measurable result, and go deep on one skill (evaluation, data quality or automation).', verdict: 'best', d: { p: 8, d: 10, c: 6, g: 12 },
            outcome: 'A year later you have a result to point to and a specialism people come to you for.',
            lesson: 'Relevance comes from owning outcomes, not tools. One clear win plus one deep skill is a strong 12-month plan.' },
          { label: 'Nothing AI-specific. It will settle down.', verdict: 'risky', d: { p: -10, d: -8, c: 0, g: -12 },
            outcome: 'It doesn’t settle down. Two of your core tasks are automated by the end of the year.',
            lesson: 'The work around you is changing either way. Choose to shape your part of it.' }
        ] }
      ],
      endings: {
        fail: {
          c: ['Trust damaged', 'An AI mistake with your name on it means people now double-check your work.'],
          p: ['Falling behind', 'Colleagues who adopted AI earlier are getting more done, and it shows.'],
          d: ['Surface-level skills', 'You use the tools, but you can’t explain when they’ll fail, and that limits how far you can go.'],
          g: ['Invisible impact', 'Your AI work helps you, but nobody else knows about it.']
        },
        tiers: [[85, 'Relevant and rising', 'You’re the person your organisation turns to on AI, with the results to back it up.'],
                [65, 'Staying relevant', 'You’re keeping pace. A few choices cost you depth or credibility, and they’re easy to fix.'],
                [0, 'Keeping up, just', 'You’re using AI, but not yet in a way that sets you apart. Start with the gaps below.']]
      },
      styleLabel: 'Your professional profile',
      styles: {
        balanced: ['The AI-Ready Professional', 'Balanced and strong. Next: lead an AI initiative in your team.'],
        p: ['The Accelerator', 'You get more done with AI. Gap to close: depth and credibility.'],
        d: ['The Specialist', 'You understand how AI systems really work. Gap to close: making your impact visible.'],
        c: ['The Trusted Advisor', 'People trust your judgment on AI. Gap to close: hands-on productivity.'],
        g: ['The Connector', 'You spread what works. Gap to close: technical depth.']
      },
      stepsTitle: 'Your skills-gap map: close these first',
      tips: {
        p: [['List your weekly tasks and try AI on three of them, safely.', '/answers/use-ai-at-work-safely/'],
            ['Track the time you save, so you can prove it.', '']],
        d: [['Learn how retrieval and evaluation actually work.', '/blueprints/agentic-rag-self-correcting/'],
            ['Read one technical deep dive a week.', '/thoughts/']],
        c: [['Check every AI output before it leaves your hands.', '/answers/can-i-trust-ai-answers/'],
            ['Promise to measure, never promise a number.', '']],
        g: [['Share a one-page playbook of what works with your team.', ''],
            ['See which AI skills employers are hiring for.', '/answers/ai-skills-employers-want/']]
      },
      more: [['/thoughts/', 'AI Thoughts'], ['/blueprints/', 'AI Blueprints'], ['/ask/?source=strategy-lab', 'Ask AI a question']]
    },

    executive: {
      label: 'Executive', tagline: 'Lead AI adoption',
      card: 'Skilling, prototyping, build or buy, governance, production and change: the real adoption challenges.',
      setup: '88% of AI pilots never reach production. You’ve just been made responsible for AI adoption at a mid-size insurer with 4,000 staff. Make 7 decisions, from strategy to scaling, and see whether AI actually takes hold.',
      meters: [{ k: 'v', label: 'Value' }, { k: 's', label: 'Speed' }, { k: 't', label: 'Trust & risk' }, { k: 'a', label: 'People adoption' }],
      lessonLabel: 'Adoption lesson',
      scenarios: [
        { title: 'The mandate', text: 'After a board meeting, the CEO asks you to “do something with AI” this quarter. Where do you start?', options: [
          { label: 'Roll out a general AI chatbot to all 4,000 staff in six weeks.', verdict: 'risky', d: { v: -12, s: 12, t: -8, a: -6 },
            outcome: 'Week one is a hit. By week six, usage has fallen by two-thirds and nobody can say what it improved.',
            lesson: 'Broad tools without a target workflow are easy to launch and hard to justify.' },
          { label: 'Pick one painful, measurable workflow (claims triage), name an owner and record today’s baseline: 3 days per claim.', verdict: 'best', d: { v: 14, s: 6, t: 6, a: 4 },
            outcome: 'The team has a clear target and a number to beat. Finance knows what success looks like.',
            lesson: 'Adoption starts with a workflow, an owner and a baseline. Without a baseline you can’t prove value.' },
          { label: 'Commission a 12-week AI strategy study before building anything.', verdict: 'mixed', d: { v: -4, s: -14, t: 6, a: 0 },
            outcome: 'You get a polished 80-page deck. Meanwhile a competitor launches, and the board asks what you’ve built.',
            lesson: 'Strategy matters, but test it against one real use case. You learn fastest from something small and governed.' }
        ] },
        { title: 'Skilling the workforce', text: 'Staff range from enthusiastic to anxious about AI. How do you build skills across 4,000 people?', options: [
          { label: 'A mandatory one-hour e-learning module for everyone.', verdict: 'mixed', d: { v: 0, s: 4, t: 4, a: -6 },
            outcome: '96% completion. Three months later, how people actually work has barely changed.',
            lesson: 'Completion rates aren’t capability. People learn AI by using it on their own work.' },
          { label: 'Train leaders first, appoint an AI champion in every team, and run hands-on sessions on real tasks for each role.', verdict: 'best', d: { v: 6, s: 0, t: 6, a: 16 },
            outcome: 'Usage grows team by team. Champions share what works, and anxious staff learn from colleagues they trust.',
            lesson: 'Role-based, hands-on skilling with local champions is what changes behaviour. Leaders who use AI themselves give everyone else permission.' },
          { label: 'Let people learn on their own. The tools are intuitive.', verdict: 'risky', d: { v: -4, s: 6, t: -12, a: -10 },
            outcome: 'A few enthusiasts race ahead, most people don’t start, and some quietly use unapproved tools.',
            lesson: 'Without structure, AI skills spread unevenly and the risks spread with them.' }
        ] },
        { title: 'From ideas to prototypes', text: 'Business teams have sent in 40 AI ideas. What do you do with them?', options: [
          { label: 'Fund all 40 as small pilots. Let a thousand flowers bloom.', verdict: 'risky', d: { v: -14, s: -10, t: -4, a: 6 },
            outcome: 'A year later you have 40 pilots, none in production, and a budget nobody can explain.',
            lesson: 'This is how “pilot purgatory” starts. Too many pilots spread the effort until none of them finishes.' },
          { label: 'Score them on value and feasibility, run two-week prototype sprints on the top three, and agree in advance what result will stop each one.', verdict: 'best', d: { v: 12, s: 10, t: 4, a: 4 },
            outcome: 'One prototype fails fast and cheaply, and two show clear value. You know where to invest.',
            lesson: 'Fast prototypes with stop criteria agreed up front turn ideas into evidence. Stopping a weak idea early is a success.' },
          { label: 'Back the idea the CEO likes best.', verdict: 'mixed', d: { v: -4, s: -6, t: 0, a: 4 },
            outcome: 'It has strong sponsorship, but it turns out to be the hardest of the 40 to deliver.',
            lesson: 'Sponsorship matters, but choose on value and feasibility. Bring the sponsor along with data.' }
        ] },
        { title: 'Build or buy', text: 'Claims triage is going ahead. How do you get the technology?', options: [
          { label: 'Build and train your own model from scratch.', verdict: 'risky', d: { v: -10, s: -16, t: 0, a: 0 },
            outcome: 'Nine months and a big hiring budget later, the model still isn’t as good as the hosted ones.',
            lesson: 'Very few companies should train their own models. Differentiate through your data and workflow, not the model.' },
          { label: 'Buy an all-in-one vendor product that does everything.', verdict: 'mixed', d: { v: -4, s: 10, t: -6, a: 0 },
            outcome: 'You’re live quickly, but you can’t change the model, see the costs per request or move your data easily.',
            lesson: 'Buying is often right, but check for lock-in, cost visibility and access to your own data before you sign.' },
          { label: 'Use hosted models behind your own AI gateway, buy the standard pieces and build only what sets you apart.', verdict: 'best', d: { v: 8, s: 10, t: 8, a: 0 }, link: 'gateway',
            outcome: 'You’re in a sandbox within a week, with cost tracking per request and the freedom to change models later.',
            lesson: 'Buy the commodity, build the differentiation, and keep control of routing, cost and logging.' }
        ] },
        { title: 'Shadow AI', text: 'You discover staff pasting customer data into free AI tools. How do you respond?', options: [
          { label: 'Block every AI website on the network.', verdict: 'mixed', d: { v: 0, s: -4, t: 2, a: -12 },
            outcome: 'The office traffic stops. People move to their phones, where you can’t see anything.',
            lesson: 'Bans drive AI use out of sight. People use these tools because they need them.' },
          { label: 'Provide an approved tool with data protection, a one-page usage policy and a register of AI use cases.', verdict: 'best', d: { v: 4, s: 4, t: 14, a: 10 },
            outcome: 'Most staff move to the approved tool within a month, and you finally know where AI is being used.',
            lesson: 'Give people a safe, approved option. Clear guardrails reduce risk and support adoption.' },
          { label: 'Ignore it. It’s people being productive.', verdict: 'risky', d: { v: 0, s: 4, t: -18, a: 4 },
            outcome: 'A customer complains that their details turned up somewhere they shouldn’t have.',
            lesson: 'Unmanaged AI use is a data-protection risk. Ignoring it doesn’t make it go away.' }
        ] },
        { title: 'Pilot to production', text: 'The prototype hit 94% accuracy. Risk asks for an audit trail before launch, and launch is in two weeks.', options: [
          { label: 'Launch on schedule and add logging afterwards.', verdict: 'risky', d: { v: 4, s: 10, t: -18, a: 0 },
            outcome: 'You hit the date. Two weeks later an auditor asks why a claim was flagged, and nobody can answer.',
            lesson: 'If you can’t explain a decision after the fact, you can’t defend it. Traceability is a launch requirement.' },
          { label: 'Delay three weeks and build the full audit trail first.', verdict: 'mixed', d: { v: 0, s: -10, t: 10, a: -4 },
            outcome: 'Risk signs off, but the business sponsor starts asking whether AI is worth the wait.',
            lesson: 'Governance isn’t optional, but it doesn’t have to be all-or-nothing. Look for a safer way to start learning sooner.' },
          { label: 'Launch to 5% of claims with a person reviewing every decision and logging from day one.', verdict: 'best', d: { v: 8, s: 8, t: 10, a: 4 },
            outcome: 'You’re live on schedule with real data, and Risk has full visibility. The team learns more in two weeks than in two months of demos.',
            lesson: 'A staged rollout with human review is how pilots become production: real learning with limited risk.' }
        ] },
        { title: 'Transforming the work', text: 'Results are strong. Claims handlers worry about their jobs, and the product team wants AI in the customer app. What’s your next move?', options: [
          { label: 'Announce the headcount savings to the board straight away.', verdict: 'risky', d: { v: 6, s: 0, t: -6, a: -18 },
            outcome: 'The news leaks. Handlers stop flagging the AI’s errors, and adoption stalls.',
            lesson: 'AI adoption depends on the people doing the work. Lose their trust and you lose the feedback that makes it work.' },
          { label: 'Redesign the role with the handlers (AI takes routine triage, people own complex cases), then bring the same guardrails to the customer app step by step.', verdict: 'best', d: { v: 12, s: 4, t: 6, a: 14 },
            outcome: 'Handlers become the system’s best testers. The customer feature launches safely, built on what you learned internally.',
            lesson: 'Transformation means redesigning the work and the product, not just adding a tool. Bring people with you and reuse what you’ve proved.' },
          { label: 'Keep AI as an optional extra tool and don’t change any roles.', verdict: 'mixed', d: { v: -10, s: 0, t: 2, a: 0 },
            outcome: 'Nobody is upset, and nothing much changes. The value stays at pilot level.',
            lesson: 'Adoption without workflow change plateaus. The value comes when the work itself is redesigned.' }
        ] }
      ],
      endings: {
        fail: {
          t: ['Paused after an incident', 'A preventable failure reached customers, and leadership paused the programme.'],
          s: ['Stuck in pilot', 'Your pilot never left the lab. You’ve joined the 88%.'],
          a: ['Live but unused', 'The system works, but people work around it, so the value never arrives.'],
          v: ['Shelved: no clear value', 'AI is running, but nobody can show what it improved, and the budget goes elsewhere.']
        },
        tiers: [[85, 'Scaling across the business', 'AI is in production, people use it, and you have a repeatable way to take on the next use case.'],
                [65, 'In production', 'You made it to production. A few calls cost you time, trust or adoption along the way.'],
                [0, 'In production, but fragile', 'It’s live, but one bad quarter could put it back on the shelf.']]
      },
      styleLabel: 'Your leadership style',
      styles: {
        balanced: ['The Pragmatic Leader', 'You balance value, speed, trust and people like a seasoned leader. Organisations led like this beat the 88%.'],
        v: ['The Value Hunter', 'You keep everyone focused on outcomes. Make sure people and governance keep pace so the value scales.'],
        s: ['The Fast Mover', 'You create momentum. Make sure trust and adoption keep up with the pace.'],
        t: ['The Guardian', 'You make AI safe to use. Make sure caution doesn’t slow every decision.'],
        a: ['The People Champion', 'You bring people with you, which is where most adoption fails. Keep it tied to measurable value.']
      },
      stepsTitle: 'Your next 3 priorities',
      tips: {
        v: [['Pick one workflow, name an owner and record a baseline before you build.', ''],
            ['Agree stop criteria before every prototype starts.', '']],
        s: [['Launch to a small slice with human review instead of waiting for perfect.', ''],
            ['Use hosted models behind a gateway rather than building from scratch.', '/blueprints/ai-gateway-semantic-cache-guardrails/']],
        t: [['Give staff an approved AI tool and a one-page usage policy.', '/answers/use-ai-at-work-safely/'],
            ['Log every AI action and decision from day one.', '/blueprints/mcp-enterprise-tool-gateway/']],
        a: [['Name an AI champion in every team.', ''],
            ['Run hands-on sessions on real tasks for each role, starting with leaders.', '']]
      },
      more: [['/blueprints/', 'AI Blueprints'], ['/toolkits/', 'Join the AI Toolkit launch list'], ['/radar/', 'AI Radar']]
    }
  };

  var state;
  function track(name, params) { if (window.gtag) window.gtag('event', name, params || {}); }
  function esc(s) {
    return String(s).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  }
  function clamp(n) { return Math.max(0, Math.min(100, n)); }
  function T() { return TRACKS[state.track]; }
  function keys(t) { return t.meters.map(function (m) { return m.k; }); }
  function scoreOf(t, m) { var ks = keys(t); return Math.round(ks.reduce(function (a, k) { return a + m[k]; }, 0) / ks.length); }
  function bestKey(tk) { return 'dr_lab_best_' + tk; }
  function best(tk) { try { return parseInt(localStorage.getItem(bestKey(tk)), 10) || 0; } catch (e) { return 0; } }
  function saveBest(tk, n) { try { if (n > best(tk)) localStorage.setItem(bestKey(tk), String(n)); } catch (e) {} }

  function hud(deltas, gapKey) {
    return '<div class="si-hud" aria-label="Your meters">' + T().meters.map(function (m) {
      var val = state.m[m.k], d = deltas ? deltas[m.k] || 0 : 0;
      var cls = (val < 30 ? ' low' : '') + (gapKey === m.k ? ' gap' : '');
      return '<div class="si-meter' + cls + '"><div class="si-meter-top"><span>' + esc(m.label) + '</span><strong>' + val +
        (d ? '<em class="' + (d > 0 ? 'up' : 'down') + '">' + (d > 0 ? '+' : '') + d + '</em>' : '') +
        '</strong></div><div class="si-bar"><i style="width:' + val + '%"></i></div>' +
        (gapKey === m.k ? '<small>Biggest gap</small>' : '') + '</div>';
    }).join('') + '</div>';
  }

  function render(html, focusSel) {
    root.innerHTML = html;
    var f = root.querySelector(focusSel || 'h2');
    if (f) { f.setAttribute('tabindex', '-1'); f.focus({ preventScroll: true }); }
    var top = root.getBoundingClientRect().top + window.scrollY - 90;
    if (window.scrollY > top) window.scrollTo({ top: top, behavior: 'smooth' });
  }

  // ── Intro: pick a track ──
  function intro() {
    var p = new URLSearchParams(location.search);
    var ct = p.get('t'), cs = parseInt(p.get('s'), 10), ca = p.get('a');
    var ctr = TRACKS[ct];
    var challenge = (ctr && !isNaN(cs) && cs >= 0 && cs <= 100 && ctr.styles[ca])
      ? '<div class="si-challenge">A friend scored <strong>' + cs + '/100</strong> on the ' + esc(ctr.label) + ' track as <strong>' + esc(ctr.styles[ca][0]) + '</strong>. Can you beat them?</div>' : '';
    render(
      '<div class="si-intro">' + challenge +
      '<span class="si-kicker">AI Strategy Lab</span>' +
      '<h1>Build your AI strategy, <em>as a student, professional or leader.</em></h1>' +
      '<p>Pick your track and make 7 real decisions. Each choice moves four meters, and at the end you get your result, a personal plan and a link to challenge a friend.</p>' +
      '<div class="si-facts"><span>7 decisions</span><span>About 5 minutes</span><span>No sign-up</span></div>' +
      '<p class="si-role-q">Choose your track:</p>' +
      '<div class="si-tracks">' + Object.keys(TRACKS).map(function (k) {
        var t = TRACKS[k], b = best(k);
        return '<button type="button" class="si-track' + (k === ct && ctr ? ' picked' : '') + '" data-track="' + k + '">' +
          '<span class="si-track-label">' + esc(t.label) + '</span>' +
          '<strong>' + esc(t.tagline) + '</strong>' +
          '<span class="si-track-card">' + esc(t.card) + '</span>' +
          '<span class="si-track-meters">' + t.meters.map(function (m) { return esc(m.label); }).join(' · ') + '</span>' +
          (b ? '<span class="si-track-best">Your best: ' + b + '/100</span>' : '') +
          '<span class="si-track-go">Start →</span></button>';
      }).join('') + '</div>' +
      '</div>', 'h1');
    root.querySelectorAll('.si-track').forEach(function (btn) {
      btn.addEventListener('click', function () { start(btn.dataset.track); });
    });
  }

  function start(tk) {
    state = { track: tk, i: 0, m: {}, picks: [] };
    keys(TRACKS[tk]).forEach(function (k) { state.m[k] = START; });
    track('lab_start', { track: tk });
    scenario();
  }

  function progress(done) {
    var n = T().scenarios.length;
    return '<div class="si-progress"><span>' + esc(T().label) + ' · Decision ' + Math.min(state.i + 1, n) + ' of ' + n + '</span><div class="si-bar"><i style="width:' + (done / n * 100) + '%"></i></div></div>';
  }

  // ── Scenario ──
  function scenario() {
    var sc = T().scenarios[state.i];
    render(
      (state.i === 0 ? '<p class="si-setup">' + esc(T().setup) + '</p>' : '') +
      progress(state.i) + hud() +
      '<div class="si-card"><span class="si-kicker">' + esc(sc.title) + '</span><h2>' + esc(sc.text) + '</h2>' +
      '<div class="si-options">' + sc.options.map(function (o, j) {
        return '<button type="button" class="si-option" data-j="' + j + '"><span class="si-letter">' + 'ABC'[j] + '</span><span>' + esc(o.label) + '</span></button>';
      }).join('') + '</div></div>');
    root.querySelectorAll('.si-option').forEach(function (btn) {
      btn.addEventListener('click', function () { choose(parseInt(btn.dataset.j, 10)); });
    });
  }

  function choose(j) {
    var t = T(), sc = t.scenarios[state.i], o = sc.options[j], applied = {};
    keys(t).forEach(function (k) {
      var before = state.m[k];
      state.m[k] = clamp(before + (o.d[k] || 0));
      applied[k] = state.m[k] - before;
    });
    state.picks.push(j);
    var last = state.i === t.scenarios.length - 1;
    var link = o.link ? '<a class="si-bp" href="' + BP[o.link].href + '" target="_blank" rel="noopener">' + esc(BP[o.link].label) + ' →</a>' : '';
    render(
      progress(state.i + 1) + hud(applied) +
      '<div class="si-card si-feedback" aria-live="polite"><span class="si-verdict ' + o.verdict + '">' + VERDICT[o.verdict] + '</span>' +
      '<h2>' + esc(o.outcome) + '</h2>' +
      '<p class="si-you">You chose: ' + esc(o.label) + '</p>' +
      '<div class="si-lesson"><span>' + esc(t.lessonLabel) + '</span><p>' + esc(o.lesson) + '</p>' + link + '</div>' +
      '<button type="button" class="btn-primary si-next">' + (last ? 'See your result →' : 'Next decision →') + '</button></div>');
    root.querySelector('.si-next').addEventListener('click', function () {
      state.i++;
      if (state.i < t.scenarios.length) scenario(); else result();
    });
  }

  // ── Result ──
  function ending(t, m, score) {
    var fk = Object.keys(t.endings.fail);
    for (var x = 0; x < fk.length; x++) {
      if (m[fk[x]] < 30) return { ok: false, title: t.endings.fail[fk[x]][0], body: t.endings.fail[fk[x]][1] };
    }
    for (var y = 0; y < t.endings.tiers.length; y++) {
      var tier = t.endings.tiers[y];
      if (score >= tier[0]) return { ok: true, title: tier[1], body: tier[2] };
    }
  }
  function ranked(t, m) {
    return keys(t).slice().sort(function (a, b) { return m[b] - m[a]; });
  }
  function styleOf(t, m) {
    var vals = keys(t).map(function (k) { return m[k]; });
    var avg = vals.reduce(function (a, c) { return a + c; }, 0) / vals.length;
    if (Math.max.apply(null, vals) - Math.min.apply(null, vals) <= 20 && avg >= 70) return 'balanced';
    return ranked(t, m)[0];
  }
  function priorities(t, m) {
    var low = ranked(t, m).reverse();
    var a = t.tips[low[0]], b = t.tips[low[1]];
    return [a[0], a[1], b[0]];
  }

  function result() {
    var t = T(), m = state.m, score = scoreOf(t, m), end = ending(t, m, score), sk = styleOf(t, m), st = t.styles[sk];
    var n = t.scenarios.length;
    var strong = state.picks.filter(function (j, i) { return t.scenarios[i].options[j].verdict === 'best'; }).length;
    var prevBest = best(state.track);
    saveBest(state.track, score);
    track('lab_complete', { track: state.track, score: score, style: sk, ending: end.title, strong_calls: strong });

    var shareUrl = SITE + '?t=' + state.track + '&s=' + score + '&a=' + sk;
    var shareText = 'I scored ' + score + '/100 as “' + st[0] + '” on the ' + t.label + ' track of the DeployReady AI Strategy Lab. Can you beat me?';
    var gap = ranked(t, m).slice(-1)[0];

    var recap = t.scenarios.map(function (sc, i) {
      var o = sc.options[state.picks[i]];
      var bestOpt = sc.options.filter(function (x) { return x.verdict === 'best'; })[0];
      return '<li><span class="si-verdict ' + o.verdict + '">' + VERDICT[o.verdict] + '</span><div><strong>' + (i + 1) + '. ' + esc(sc.title) + '</strong>' +
        '<p>You: ' + esc(o.label) + '</p>' +
        (o.verdict !== 'best' ? '<p class="si-strong">Strongest call: ' + esc(bestOpt.label) + '</p>' : '') + '</div></li>';
    }).join('');

    var steps = priorities(t, m).map(function (p) {
      return '<li>' + (p[1] ? '<a href="' + p[1] + '">' + esc(p[0]) + ' →</a>' : '<span>' + esc(p[0]) + '</span>') + '</li>';
    }).join('');

    var others = Object.keys(TRACKS).filter(function (k) { return k !== state.track; });

    render(
      '<div class="si-result">' +
      '<div class="si-result-head ' + (end.ok ? 'ok' : 'fail') + '">' +
      '<div class="si-score"><strong>' + score + '</strong><span>/100</span></div>' +
      '<div><span class="si-kicker">' + esc(t.label) + ' · ' + esc(t.tagline) + '</span><h2>' + esc(end.title) + '</h2><p>' + esc(end.body) + '</p>' +
      (score > prevBest && prevBest ? '<p class="si-best">New personal best (previous: ' + prevBest + ').</p>' : '') + '</div></div>' +
      hud(null, gap) +
      '<div class="si-arch"><span class="si-kicker">' + esc(t.styleLabel) + '</span><h3>' + esc(st[0]) + '</h3><p>' + esc(st[1]) + '</p>' +
      '<p class="si-strong-count">You made <strong>' + strong + ' of ' + n + '</strong> strong calls.</p></div>' +
      '<div class="si-next-steps"><h3>' + esc(t.stepsTitle) + '</h3><ol class="si-steps">' + steps + '</ol>' +
      '<div class="si-more"><span>Keep going:</span>' + t.more.map(function (l) {
        return '<a href="' + l[0] + '">' + esc(l[1]) + ' →</a>';
      }).join('') + '</div></div>' +
      '<div class="si-share"><span>Challenge a friend:</span>' +
      '<a class="si-share-btn" data-net="linkedin" target="_blank" rel="noopener" href="https://www.linkedin.com/sharing/share-offsite/?url=' + encodeURIComponent(shareUrl) + '">LinkedIn</a>' +
      '<a class="si-share-btn" data-net="x" target="_blank" rel="noopener" href="https://twitter.com/intent/tweet?text=' + encodeURIComponent(shareText) + '&url=' + encodeURIComponent(shareUrl) + '">X</a>' +
      '<button type="button" class="si-share-btn" data-net="copy">Copy link</button><span class="si-copied" role="status"></span></div>' +
      '<details class="si-recap"><summary>Review your ' + n + ' decisions</summary><ol>' + recap + '</ol></details>' +
      '<div class="si-again">' +
      '<button type="button" class="btn-outline si-replay" data-track="' + state.track + '">Run this track again</button>' +
      others.map(function (k) { return '<button type="button" class="btn-outline si-replay" data-track="' + k + '">Try the ' + esc(TRACKS[k].label) + ' track</button>'; }).join('') +
      '</div></div>');

    root.querySelectorAll('.si-share-btn').forEach(function (el) {
      el.addEventListener('click', function () {
        track('lab_share', { network: el.dataset.net, track: state.track, score: score });
        if (el.dataset.net !== 'copy') return;
        var msg = root.querySelector('.si-copied');
        var text = shareText + ' ' + shareUrl;
        (navigator.clipboard ? navigator.clipboard.writeText(text) : Promise.reject())
          .then(function () { msg.textContent = 'Copied.'; })
          .catch(function () { msg.textContent = shareUrl; });
      });
    });
    root.querySelectorAll('.si-replay').forEach(function (btn) {
      btn.addEventListener('click', function () { start(btn.dataset.track); });
    });
  }

  // Expose the data for tests.
  window.__strategyLab = { TRACKS: TRACKS };
  intro();
})();
