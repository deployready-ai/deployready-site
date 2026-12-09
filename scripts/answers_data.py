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
        "q": "What AI skills are employers looking for?",
        "audience": "Job Seekers & Professionals",
        "short": "Most employers aren't looking for AI engineers. They want people who can use AI tools well in their existing role: writing clear prompts, checking the output, protecting sensitive data and knowing when not to use AI. Being able to show a real example of how you saved time or improved quality with AI matters more than any certificate.",
        "body": [
            ("h", "The skills that matter for most roles"),
            ("ul", [
                "Prompting: giving AI clear context, a goal, examples and a format, then refining the result.",
                "Verification: spotting mistakes, checking facts and sources, and knowing what AI is bad at.",
                "Data judgement: knowing what information must never go into an AI tool.",
                "Workflow thinking: seeing which steps of a process AI can speed up, and which need a person.",
                "Communication: explaining to colleagues what AI did and how much to trust it.",
            ]),
            ("h", "Skills for more technical roles"),
            ("ul", [
                "Working with AI APIs and building simple automations.",
                "Retrieval (connecting AI to company documents) and evaluation (measuring whether it works).",
                "Understanding cost, privacy and security trade-offs.",
            ]),
            ("h", "How to show these skills"),
            ("ol", [
                "Pick one task you do regularly and improve it with AI.",
                "Measure the result: time saved, errors reduced or quality improved.",
                "Describe it on your CV and in interviews: the problem, what you did, the result and how you checked the output.",
            ]),
            ("p", "A short, specific story about using AI responsibly is more convincing to employers than a long list of tools."),
        ],
        "related": ["will-ai-take-my-job", "use-ai-for-resume-and-job-search", "learn-ai-with-no-coding"],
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
