"""Answers library content. Edit here, then run: python3 scripts/build_pages.py

Each answer:
  slug      URL: /answers/<slug>/
  q         the question, as people search it (page title and H1)
  audience  one of AUDIENCES
  short     40–70 word direct answer (shown in the highlighted box and in search snippets)
  body      list of blocks: ("h", heading) ("p", text) ("ul", [items]) ("ol", [items])
  related   slugs of related answers
"""

UPDATED = "December 2026"

AUDIENCES = ["Job Seekers & Professionals", "Students & Learners", "Small Business", "For Everyone"]

# Shown first on the homepage
HOME_FEATURED = ["will-ai-take-my-job", "learn-ai-with-no-coding", "ai-for-small-business",
                 "which-ai-assistant-should-i-use", "students-use-ai-without-cheating", "can-i-trust-ai-answers"]

ANSWERS = [
    # ───────────────────────────── Job seekers & professionals ──
    {
        "slug": "will-ai-take-my-job",
        "q": "Will AI take my job?",
        "audience": "Job Seekers & Professionals",
        "short": "For most people, AI will change their job before it replaces it. AI is good at specific tasks, not whole jobs. The people most at risk are those who do mainly repetitive, screen-based tasks and don't adapt. The best protection is to learn to use AI in your own work, so you become the person who gets more done with it.",
        "body": [
            ("h", "Think in tasks, not jobs"),
            ("p", "Every job is a bundle of tasks. AI can already draft emails, summarise documents, write first-draft code and answer routine questions. It is much weaker at judgement, relationships, accountability, physical work and handling situations it hasn't seen before. A useful exercise is to list the tasks in your week and mark which ones AI could help with."),
            ("h", "Who is most and least exposed"),
            ("ul", [
                "More exposed: roles made up mostly of routine writing, data entry, basic support or simple analysis done at a screen.",
                "Less exposed: roles built on trust, hands-on work, complex judgement, leadership or responsibility for outcomes.",
                "Most roles sit in between: some tasks get automated, and the job shifts towards the parts AI can't do.",
            ]),
            ("h", "What to do now"),
            ("ol", [
                "Use an AI assistant for one real task at work every day for two weeks, within your employer's rules.",
                "Write down where it saves time and where it gets things wrong. That judgement is a skill in itself.",
                "Learn the basics of prompting and checking AI output (see the related answers below).",
                "Talk to your manager about how your team could use AI. People who lead the change are rarely the ones replaced by it.",
            ]),
            ("p", "Nobody can predict exactly how each job will change. Staying curious and practical is the most reliable strategy available."),
        ],
        "related": ["ai-skills-employers-want", "use-ai-at-work-safely", "is-ai-a-good-career"],
    },
    {
        "slug": "ai-skills-employers-want",
        "q": "What AI skills are employers looking for in 2027 and beyond?",
        "audience": "Job Seekers & Professionals",
        "updated": "December 2026",
        "modified": "2026-12-20",
        "minutes": 9,
        "short": "Most employers aren't hiring AI engineers. They want people who can use AI well in the job they already do: give it clear instructions, check what it produces, keep sensitive data out of it, and redesign their own work around it. Jobs that ask for AI skills pay more on average, but proof beats certificates: one real example of AI saving time or improving quality, explained clearly, is what gets you hired.",
        "body": [
            ("stats", [
                ("62%", "average pay premium for jobs that ask for AI skills", "PwC Global AI Jobs Barometer, 2026"),
                ("66%", "of leaders said they wouldn't hire someone without AI skills", "Microsoft & LinkedIn Work Trend Index, 2024"),
                ("39%", "of workers' core skills expected to change by 2030", "WEF Future of Jobs Report, 2025"),
                ("19%", "fewer 22–25 year-olds in the most AI-exposed jobs than expected", "Stanford Digital Economy Lab, 2026"),
            ]),
            ("h", "What has changed in the job market"),
            ("p", "AI has split the job market in two. Where AI can do most of the work on its own, such as routine coding, basic customer support or first-draft writing, employers are hiring fewer people, and the first people affected are young workers looking for their first job. Where AI helps a person do better work, demand and pay are rising."),
            ("p", "So the question employers ask is no longer \"Can you use ChatGPT?\". Almost everyone can. It's \"Can you get reliable results from AI, and do you have the judgment to know when it's wrong?\". The skills below are what that looks like in practice."),
            ("note", "The honest picture: entry-level hiring is genuinely harder in some fields right now. But the same research finds no sign of mass job loss across the economy, and people who pair AI skills with real expertise in a field are the ones being paid more. The rest of this page is about becoming that person."),

            ("h", "The 8 AI skills employers want, and how to prove each one"),
            ("p", "These are the skills that show up across job descriptions in almost every field, not just tech. You don't need to code for any of them."),
            ("table", {
                "head": ["Skill", "What it means at work", "How to prove it"],
                "rows": [
                    ["1. Clear prompting", "Giving AI the context, goal, examples and format it needs, then refining the result instead of accepting the first answer.", "Show a before-and-after: a vague prompt, a better one, and how much the output improved."],
                    ["2. Checking AI output", "Catching made-up facts, wrong numbers and weak reasoning before anyone else sees them. Knowing what AI is bad at.", "Describe a time you caught an AI mistake, and the check you now always run."],
                    ["3. Data judgment", "Knowing what must never go into an AI tool: customer details, health or financial data, passwords, confidential plans.", "Explain the rule you follow, e.g. you remove names and account numbers before pasting anything in."],
                    ["4. Workflow redesign", "Spotting which steps of a process AI can speed up, which need a person, and connecting tools so routine work runs itself.", "A small automation you built (Copilot, Gemini, Zapier, Power Automate) and the hours it saves each month."],
                    ["5. Data literacy", "Using AI to analyse a spreadsheet or report, and sanity-checking the numbers and charts it gives you.", "A short analysis you did with AI, with one place where you corrected its numbers."],
                    ["6. Field expertise plus AI", "Applying AI to the problems of your own field: law, nursing, marketing, finance, teaching. AI is a multiplier on what you already know.", "One task in your field where AI made you faster or better, with the result measured."],
                    ["7. Explaining AI work", "Telling colleagues and customers what AI did, how much to trust it and what a person checked.", "Write a 5-line note that explains an AI-assisted piece of work to your manager."],
                    ["8. Learning fast", "Picking up new AI tools as they change every few months, without needing a course for each one.", "Talk about a tool you taught yourself recently, and what you dropped because it didn't help."],
                ],
            }),

            ("h", "AI skills by role"),
            ("p", "Employers want the same core skills everywhere, but what they look like changes by job. Some examples:"),
            ("table", {
                "head": ["Role", "What employers want you to do with AI"],
                "rows": [
                    ["Marketing & content", "Research audiences, draft and test campaign ideas, repurpose content across channels, and check everything for accuracy and brand voice."],
                    ["Sales", "Research accounts before calls, personalise outreach at scale, summarise calls and keep the CRM up to date."],
                    ["Finance & accounting", "Analyse spreadsheets, explain variances, draft reports, and check every AI number against the source data."],
                    ["HR & recruiting", "Write fair job descriptions, summarise feedback and build onboarding material, while avoiding bias and protecting employee data."],
                    ["Customer support", "Use AI to draft replies and find answers fast, handle the cases AI can't, and spot where the AI gets it wrong."],
                    ["Operations & admin", "Automate routine reporting, scheduling and document handling, and redesign processes around AI."],
                    ["Healthcare & education", "Cut paperwork, prepare materials and summaries, and apply strict judgment about privacy and accuracy."],
                    ["Software & data", "Code with AI assistants, review AI-written code carefully, and build features that use AI (see the technical skills below)."],
                ],
            }),

            ("h", "Technical AI skills, if you want an AI job"),
            ("p", "If you want to build AI systems rather than use them, these are the skills in AI engineering job postings right now:"),
            ("ul", [
                "Python and calling AI models through their APIs.",
                "Retrieval (RAG): connecting AI to company documents so it answers from real sources.",
                "AI agents: giving models tools, limits and approval steps so they can take actions safely.",
                "Evaluation: measuring whether an AI feature actually works, before and after every change.",
                "Security and privacy: prompt injection, data leakage and access control.",
                "Cost and speed: choosing models, caching and keeping AI features affordable at scale.",
            ]),
            ("p", "Our free AI Blueprints show how each of these works in production, with diagrams:"),
            ("links", [
                ("Production RAG architecture, explained", "/blueprints/production-rag-architecture/"),
                ("AI agent architecture, explained", "/blueprints/ai-agent-architecture/"),
                ("AI data security: stopping company data leaking into LLMs", "/thoughts/ai-data-security-protect-company-data/"),
                ("Hands-on labs: learn by building", "/labs/"),
            ]),

            ("h", "For students and new graduates: standing out when entry-level jobs are scarce"),
            ("p", "Many of the tasks that used to train new graduates, like first drafts, basic research and simple code, are now done by AI. Employers still need new people, but they expect them to be useful sooner. Here is how to show you are:"),
            ("steps", [
                ("Aim where AI helps people, not replaces them.", "Roles that combine judgment, people and AI (client work, operations, healthcare, sales, analysis) are holding up better than roles made of routine tasks."),
                ("Build proof, not just a certificate list.", "Two or three small projects where you used AI on a real problem will say more than five online certificates."),
                ("Show your judgment.", "In every project, write down what AI got wrong and how you checked it. That's exactly what employers worry about."),
                ("Learn the tools your target field uses.", "Look at 10 job ads for the role you want and note which AI tools they mention. Learn those first."),
                ("Get real experience any way you can.", "Internships, volunteering, freelance work or helping a small local business with AI all count, and give you stories for interviews."),
                ("Stay honest about AI in your applications.", "Use AI to improve your resume, not to invent experience. Recruiters increasingly spot generic AI-written applications."),
            ]),

            ("h", "A 30-day plan to build AI skills you can prove"),
            ("steps", [
                ("Week 1: Pick one tool and one task.", "Choose an AI assistant (ChatGPT, Claude, Gemini or Copilot) and one task you do often: emails, research, a report, studying."),
                ("Week 2: Get good at prompting and checking.", "Give the AI context, a goal, an example and a format. Check every fact it gives you, and keep notes on what it gets wrong."),
                ("Week 3: Build one small project.", "Automate a routine task, analyse a dataset, or build a study or research workflow. Measure the result: time saved or quality improved."),
                ("Week 4: Turn it into proof.", "Write it up in a few lines: the problem, what you did, how you checked the output, the result. Add it to your resume, LinkedIn and portfolio."),
            ]),

            ("h", "How to put AI skills on your resume"),
            ("p", "Don't just list tools. Show a problem, what you did and the result, and mention how you checked the AI's work."),
            ("table", {
                "head": ["Weak", "Strong"],
                "rows": [
                    ["Proficient in ChatGPT and AI tools.", "Used ChatGPT to draft weekly client reports, cutting preparation from 3 hours to 1, with every figure checked against the source data."],
                    ["Familiar with AI automation.", "Built a Power Automate flow that sorts 200+ support emails a week, freeing about 5 hours of team time."],
                    ["Completed an AI certificate.", "Completed an AI fundamentals course and applied it to analyse 2 years of sales data, finding 3 underperforming product lines."],
                ],
            }),
            ("p", "In interviews, tell the same story out loud. Employers will often ask how you made sure the AI's output was correct, so have that answer ready."),

            ("h", "Skills AI makes more valuable, not less"),
            ("p", "As AI takes over routine work, employers increasingly pay for what it can't do well. Research from PwC and the World Economic Forum points to the same human skills:"),
            ("ul", [
                "Judgment: deciding what's right when the answer isn't clear-cut.",
                "Analytical thinking: breaking down a problem and questioning the AI's reasoning.",
                "Communication and persuasion: explaining ideas and working with people.",
                "Leadership and responsibility: owning the result, including the parts AI helped with.",
                "Resilience and adaptability: staying effective as tools and jobs keep changing.",
            ]),

            ("h", "Mistakes that cost candidates jobs"),
            ("ul", [
                "Listing ten AI tools with no example of what you achieved with any of them.",
                "Sending applications that are obviously AI-written and generic.",
                "Pasting confidential or personal data into a public AI tool, even in a practice project.",
                "Trusting AI output without checking it, then repeating its mistakes in an interview or task.",
                "Waiting for the \"right\" course instead of starting with a real task today.",
            ]),

            ("h", "Frequently asked questions"),
            ("faq", [
                ("Do I need to learn to code to get AI skills?", "No. For most jobs, the AI skills employers want are about using AI tools well, checking their output and protecting data. Coding only matters if you want to build AI systems, for example as an AI or software engineer."),
                ("Are AI certifications worth it?", "A short course can help you learn, but employers care far more about proof. A certificate plus one real project where you used AI to get a measurable result is much stronger than several certificates alone."),
                ("Which AI tools should I learn first?", "Start with one general AI assistant, such as ChatGPT, Claude, Gemini or Microsoft Copilot, and get good at it. Then learn the tools mentioned in job ads for the role you want, since they vary by field and company."),
                ("Is AI taking entry-level jobs?", "In some fields, yes, hiring for young workers has slowed: Stanford research finds 22–25 year-olds in the most AI-exposed jobs are about 19% below where they would otherwise be. The effect is concentrated in roles where AI automates the work, not where it helps people do it, and there is no sign of economy-wide job loss."),
                ("How can I show AI skills with no work experience?", "Build two or three small projects on real problems, such as automating a task for a club, a family business or your own studies. Write down what you did, how you checked the AI's work and what improved, and use those stories on your resume and in interviews."),
                ("Do jobs that require AI skills pay more?", "On average, yes. PwC's 2026 analysis of job adverts found jobs asking for AI skills offer a 62% average pay premium, and Lightcast found US postings that mention AI skills offer about 28% more. The premium is largest when AI skills are combined with expertise in a field."),
            ]),

            ("h", "Sources"),
            ("sources", [
                ("PwC: 2026 Global AI Jobs Barometer (June 2026)", "https://www.pwc.com/gx/en/news-room/press-releases/2026/pwc-2026-ai-jobs-barometer.html"),
                ("World Economic Forum: The Future of Jobs Report 2025, skills outlook", "https://www.weforum.org/publications/the-future-of-jobs-report-2025/in-full/3-skills-outlook/"),
                ("Microsoft & LinkedIn: 2024 Work Trend Index", "https://news.microsoft.com/2024/05/08/microsoft-and-linkedin-release-the-2024-work-trend-index-on-the-state-of-ai-at-work/"),
                ("Stanford Digital Economy Lab: Canaries in the Coal Mine (August 2026 update)", "https://digitaleconomy.stanford.edu/app/uploads/2026/08/Canaries_August2026.pdf"),
                ("Lightcast: Beyond the Buzz, developing the AI skills employers actually need (2025)", "https://lightcast.io/resources/research/beyond-the-buzz-developing-the-ai-skills-employers-actually-need"),
            ]),
        ],
        "related": ["will-ai-take-my-job", "use-ai-for-resume-and-job-search", "learn-ai-with-no-coding", "is-ai-a-good-career", "use-ai-at-work-safely"],
    },
    {
        "slug": "use-ai-for-resume-and-job-search",
        "q": "How can I use AI to write my resume and find a job?",
        "audience": "Job Seekers & Professionals",
        "short": "Use AI as an editor and coach, not a ghostwriter. It's good at tailoring your resume to a job description, tightening wording, suggesting interview questions and practising answers with you. Never let it invent experience or skills, always check every line yourself, and remove personal details you don't need to share.",
        "body": [
            ("h", "Where AI helps most"),
            ("ul", [
                "Tailoring: paste a job description and your resume, and ask which of your experiences match and what's missing.",
                "Wording: turn duties into achievements (“Reduced report time from 2 days to 3 hours”).",
                "Cover letters: get a first draft, then rewrite it in your own voice.",
                "Interview practice: ask it to play the interviewer for a specific role and give feedback on your answers.",
                "Research: summarise a company's products, news and likely challenges before an interview.",
            ]),
            ("h", "A prompt you can copy"),
            ("p", "“Here is a job description and my resume. Act as a hiring manager for this role. List the 5 requirements that matter most, show where my resume proves each one, and suggest specific improvements. Do not invent any experience I don't have.”"),
            ("h", "What to avoid"),
            ("ul", [
                "Invented achievements or skills. They fall apart in interviews and can cost you an offer.",
                "Generic AI phrasing. Recruiters read a lot of it and recognise it quickly.",
                "Sharing unnecessary personal data, such as your full address, ID numbers or references' contact details.",
            ]),
            ("p", "The goal is a resume that is clearly yours, just sharper and better targeted."),
        ],
        "related": ["ai-skills-employers-want", "can-i-trust-ai-answers", "will-ai-take-my-job"],
    },
    {
        "slug": "use-ai-at-work-safely",
        "q": "Is it safe to use ChatGPT or other AI tools at work?",
        "audience": "Job Seekers & Professionals",
        "short": "It can be, if you follow your employer's rules and protect sensitive information. The main risks are pasting confidential data into tools your company hasn't approved, and trusting output without checking it. Use approved tools, keep customer and company secrets out of personal accounts, and treat AI output as a draft you're responsible for.",
        "body": [
            ("h", "Check your company's policy first"),
            ("p", "Many employers now have an AI policy, and some provide approved business versions of AI tools with stronger data protection. If there is no policy, ask your manager or IT team before using AI with work information."),
            ("h", "Never paste these into an unapproved tool"),
            ("ul", [
                "Customer or employee personal data.",
                "Passwords, keys or other credentials.",
                "Confidential financials, contracts, plans or unreleased product details.",
                "Anything covered by a confidentiality agreement or regulation.",
            ]),
            ("h", "Safe habits"),
            ("ol", [
                "Remove names and identifying details before asking for help with a document.",
                "Check facts, numbers and quotes yourself. You are responsible for anything you send.",
                "Say when AI helped produce something important, if your workplace expects it.",
                "Check the data and privacy settings of any AI tool you use, including whether your chats can be used for training.",
            ]),
            ("p", "Used well, AI is a safe and powerful assistant. The problems almost always come from what people put in, or from trusting what comes out without checking."),
        ],
        "related": ["can-i-trust-ai-answers", "which-ai-assistant-should-i-use", "ai-skills-employers-want"],
    },

    # ───────────────────────────── Students & learners ──
    {
        "slug": "learn-ai-with-no-coding",
        "q": "How do I start learning AI with no coding background?",
        "audience": "Students & Learners",
        "short": "Start by using AI, not studying it. Spend a few weeks using an AI assistant for real tasks, learn how to write good prompts and how AI gets things wrong, then pick a direction: using AI in your field, building simple no-code automations, or learning Python if you want to go technical. You don't need advanced maths to begin.",
        "body": [
            ("h", "A simple four-step path"),
            ("ol", [
                "Use it daily (weeks 1–2): use an AI assistant for studying, writing and planning. Notice what it does well and badly.",
                "Learn the core ideas (weeks 3–4): what a large language model is, why it makes mistakes, and what “training data”, “prompts” and “context” mean.",
                "Build something small (month 2): automate one task with a no-code tool, or create a custom assistant for a subject you know well.",
                "Choose your direction (month 3 onwards): go deeper as a power user in your field, or start learning Python and data skills for technical roles.",
            ]),
            ("h", "Do you need to code?"),
            ("p", "Not to use AI well, and not for many AI-related jobs in marketing, operations, education, design or business. Coding becomes important if you want to build AI products, work with data or become an engineer. Python is the usual first language."),
            ("h", "Good habits while learning"),
            ("ul", [
                "Keep a notes file of prompts that worked and mistakes you caught.",
                "Learn by doing projects you care about, not just by watching courses.",
                "Follow a few reliable sources rather than every AI headline.",
            ]),
        ],
        "related": ["is-ai-a-good-career", "students-use-ai-without-cheating", "which-ai-assistant-should-i-use"],
    },
    {
        "slug": "students-use-ai-without-cheating",
        "q": "How can students use AI without cheating?",
        "audience": "Students & Learners",
        "short": "Use AI to help you learn, not to do the work you'll be assessed on. Explaining concepts, quizzing you, giving feedback on your draft and helping you plan are usually fine. Submitting AI-written work as your own usually isn't. Rules differ between schools and even between assignments, so always check, and say when you've used AI if you're asked to.",
        "body": [
            ("h", "Usually fine (check your rules)"),
            ("ul", [
                "Asking for a concept to be explained in simpler words, or with an example.",
                "Getting quiz questions to test yourself before an exam.",
                "Asking for feedback on the structure or clarity of a draft you wrote.",
                "Planning a study timetable or breaking a big project into steps.",
                "Checking your understanding: “Here's how I'd explain this. What have I got wrong?”",
            ]),
            ("h", "Usually not allowed"),
            ("ul", [
                "Submitting AI-generated essays, answers or code as your own work.",
                "Using AI during a test or exam unless it's explicitly permitted.",
                "Paraphrasing AI text to hide where it came from.",
            ]),
            ("h", "Why it matters beyond the rules"),
            ("p", "If AI does the thinking, you don't build the skill, and it shows later in exams, interviews and jobs. Used well, AI is like a patient tutor available at any hour. Used badly, it's a shortcut that leaves you less prepared."),
            ("p", "When unsure, ask your teacher: “Can I use AI for this assignment, and how should I mention it?”"),
        ],
        "related": ["learn-ai-with-no-coding", "can-i-trust-ai-answers", "is-ai-a-good-career"],
    },
    {
        "slug": "is-ai-a-good-career",
        "q": "Is AI a good career choice, and which roles exist?",
        "audience": "Students & Learners",
        "short": "AI skills are in demand, but “AI career” covers many different jobs. Some are deeply technical, such as machine learning engineer or data scientist. Many are not, such as AI product manager, AI trainer, governance specialist or a role in your chosen field where you're the person who uses AI best. Pick the path that matches your strengths, not the hype.",
        "body": [
            ("h", "Technical roles"),
            ("ul", [
                "Machine learning or AI engineer: builds and deploys AI systems. Needs strong programming.",
                "Data scientist or analyst: works with data to find patterns and build models.",
                "Data engineer: builds the pipelines that feed data to AI systems.",
            ]),
            ("h", "Less technical roles"),
            ("ul", [
                "AI product manager: decides what AI products should do and for whom.",
                "AI governance, risk or policy specialist: makes sure AI is used safely and legally.",
                "Content, training and evaluation specialist: tests AI systems and improves their answers.",
                "Domain expert who uses AI: a marketer, teacher, accountant or designer who uses AI better than their peers. This is the largest group of all.",
            ]),
            ("h", "How to choose"),
            ("ol", [
                "If you enjoy maths and programming, explore the technical path and start with Python.",
                "If you enjoy people, writing or strategy, combine your field with strong AI skills.",
                "Try a small project in each direction before committing to a degree or course.",
            ]),
            ("p", "AI tools change fast, so the ability to keep learning is worth more than any single tool or course."),
        ],
        "related": ["learn-ai-with-no-coding", "ai-skills-employers-want", "will-ai-take-my-job"],
    },

    # ───────────────────────────── Small business ──
    {
        "slug": "ai-for-small-business",
        "q": "How can AI help my small business?",
        "audience": "Small Business",
        "short": "AI is most useful to small businesses for everyday admin and communication: drafting emails and social posts, answering common customer questions, summarising documents, writing product descriptions and helping with bookkeeping. Start with one time-consuming task, try an affordable tool for a month, and measure the hours saved before you spend more.",
        "body": [
            ("h", "Common, low-risk uses"),
            ("ul", [
                "Marketing: first drafts of social posts, newsletters, ads and product descriptions.",
                "Customer communication: templates and replies for frequent questions.",
                "Admin: summarising long documents, emails and meeting notes.",
                "Planning: business plans, pricing ideas and checklists, as a starting point.",
                "Finance support: categorising expenses and explaining reports. Always check figures with your accountant.",
            ]),
            ("h", "How to start"),
            ("ol", [
                "List the five tasks that take the most time each week.",
                "Pick one that is repetitive and low-risk if it goes slightly wrong.",
                "Try a general AI assistant for that task for a month.",
                "Measure the time saved. If it's worth it, move on to the next task, or look at a specialist tool.",
            ]),
            ("h", "Watch out for"),
            ("ul", [
                "Putting customer personal data into tools without checking their privacy terms.",
                "Publishing AI content without checking facts, prices and promises.",
                "Paying for many overlapping subscriptions. One good general assistant covers a lot.",
            ]),
        ],
        "related": ["what-to-automate-first-small-business", "ai-chatbot-for-small-business", "which-ai-assistant-should-i-use"],
    },
    {
        "slug": "what-to-automate-first-small-business",
        "q": "What should a small business automate with AI first?",
        "audience": "Small Business",
        "short": "Automate tasks that are frequent, repetitive, easy to check and low-risk if they go slightly wrong. Good first candidates are replying to common enquiries, drafting marketing content, summarising emails and turning notes into documents. Leave anything involving money, legal commitments or sensitive customer decisions for later, and keep a person reviewing the output.",
        "body": [
            ("h", "A quick test for any task"),
            ("ul", [
                "Does it happen every week?",
                "Does it follow a similar pattern each time?",
                "Can a person check the result in under a minute?",
                "Would a small mistake be easy to fix?",
            ]),
            ("p", "If you answer yes to all four, it's a good candidate."),
            ("h", "Good first candidates"),
            ("ul", [
                "Drafting replies to frequent customer questions (hours, prices, availability).",
                "Turning rough notes into quotes, proposals or job descriptions.",
                "Writing and scheduling social media posts.",
                "Summarising long emails, reviews or supplier documents.",
            ]),
            ("h", "Leave for later"),
            ("ul", [
                "Anything that sends money or signs agreements automatically.",
                "Final decisions about customers, such as refunds, credit or complaints.",
                "Legal, tax or regulatory documents without professional review.",
            ]),
            ("p", "Start with AI drafting and a person approving. Once you trust the results, you can automate more steps."),
        ],
        "related": ["ai-for-small-business", "ai-chatbot-for-small-business", "can-i-trust-ai-answers"],
    },
    {
        "slug": "ai-chatbot-for-small-business",
        "q": "Should my small business use an AI chatbot for customer service?",
        "audience": "Small Business",
        "short": "An AI chatbot can help if you get lots of repetitive questions, such as opening hours, delivery, pricing or bookings. It works best when it answers only from your own approved information and hands over to a person for anything else. If most of your enquiries are complex or emotional, a chatbot may frustrate customers more than it helps.",
        "body": [
            ("h", "When a chatbot makes sense"),
            ("ul", [
                "You answer the same questions many times a day.",
                "Customers contact you outside opening hours.",
                "Your answers are written down somewhere: FAQs, policies, price lists.",
            ]),
            ("h", "How to set one up well"),
            ("ol", [
                "Write a clear FAQ and policy page first. The chatbot is only as good as the information it uses.",
                "Choose a tool that answers only from your content, rather than from general knowledge.",
                "Always offer an easy way to reach a person.",
                "Tell customers they're talking to an AI assistant.",
                "Review conversations weekly in the first month, and fix wrong or missing answers.",
            ]),
            ("h", "Risks to manage"),
            ("ul", [
                "Wrong promises about prices, refunds or delivery, which customers may hold you to.",
                "Collecting personal data without proper privacy notices.",
                "Frustrated customers stuck in a loop with no human option.",
            ]),
        ],
        "related": ["what-to-automate-first-small-business", "ai-for-small-business", "can-i-trust-ai-answers"],
    },

    # ───────────────────────────── Everyone ──
    {
        "slug": "which-ai-assistant-should-i-use",
        "q": "ChatGPT, Claude, Gemini or Copilot: which AI assistant should I use?",
        "audience": "For Everyone",
        "short": "All the major AI assistants are capable for everyday tasks, and the best one depends on what you do most and the tools you already use. Try two of them on the same real tasks for a week. Compare the quality of answers, how they handle your files, privacy settings and price, then pick one and learn it well.",
        "body": [
            ("h", "What to compare"),
            ("ul", [
                "Answer quality on your own tasks: writing, research, coding or analysis.",
                "Integration with what you already use, such as your email, documents or office software.",
                "File handling: documents, spreadsheets and images.",
                "Privacy and data settings, especially for work or personal information.",
                "Cost: the free tiers are often enough to start, and paid plans add higher limits and newer models.",
            ]),
            ("h", "A fair one-week test"),
            ("ol", [
                "Choose five real tasks you do often.",
                "Give the same prompt to two assistants.",
                "Score each answer for accuracy, usefulness and how much editing it needed.",
                "Pick the winner for your most common task.",
            ]),
            ("h", "One tip that matters more than the choice"),
            ("p", "The gap between a beginner and a skilled user of the same assistant is far bigger than the gap between assistants. Clear context, examples and a defined output format improve results with any tool. Features and models change often, so it's worth re-checking every few months."),
        ],
        "related": ["can-i-trust-ai-answers", "learn-ai-with-no-coding", "use-ai-at-work-safely"],
    },
    {
        "slug": "can-i-trust-ai-answers",
        "q": "Can I trust AI answers? How to spot when AI is wrong",
        "audience": "For Everyone",
        "short": "Treat AI answers like advice from a confident, well-read friend who is sometimes wrong. AI can invent facts, quotes, sources and numbers that sound completely convincing; these are called hallucinations. Trust it more for drafting and explaining, and less for facts, figures, legal, medical or financial matters. Always check anything important against a reliable source.",
        "body": [
            ("h", "Warning signs"),
            ("ul", [
                "Very specific numbers, dates or quotes with no source.",
                "References to studies, books, laws or links you can't find.",
                "Answers about very recent events.",
                "A confident answer to a question that should be uncertain.",
            ]),
            ("h", "How to check quickly"),
            ("ol", [
                "Ask: “What are your sources, and how confident are you?”",
                "Search for key facts in a trusted source.",
                "Ask the same question in a different way, or in a different assistant, and compare the answers.",
                "For anything that matters, such as health, money, legal or safety, confirm with a qualified professional.",
            ]),
            ("h", "Where AI is most reliable"),
            ("ul", [
                "Rewriting, summarising and explaining text you give it.",
                "Brainstorming ideas and options.",
                "Structuring plans, documents and checklists.",
            ]),
            ("p", "The rule of thumb: the more a mistake would cost you, the more carefully you should check."),
        ],
        "related": ["which-ai-assistant-should-i-use", "use-ai-at-work-safely", "students-use-ai-without-cheating"],
    },
]
