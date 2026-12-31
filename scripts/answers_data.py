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
        "q": "Will AI take my job? What the 2026 evidence actually shows",
        "audience": "Job Seekers & Professionals",
        "updated": "December 2026",
        "modified": "2026-12-31",
        "minutes": 11,
        "short": "Probably not in the next few years, but it will change it. The best 2026 research finds no clear rise in unemployment among workers most exposed to AI. The pressure shows up instead in hiring: young people starting out in AI-exposed jobs are finding it harder to get hired. Your risk depends on your tasks, not your job title. If most of your day is routine work done at a screen, start changing what you do now. If your work mixes judgment, people and expertise, AI is more likely to make you more productive than replace you.",
        "body": [
            ("stats", [
                ("71%", "of US adults expect AI to mean fewer jobs over the next 20 years, up from 64% in 2024", "Pew Research Center, 2026"),
                ("No clear rise", "in unemployment among the most AI-exposed workers since late 2022", "Anthropic labor market study, March 2026"),
                ("14%", "drop in the job-finding rate for 22–25 year-olds in AI-exposed jobs, vs 2022 (barely statistically significant)", "Anthropic, March 2026"),
                ("78M", "more jobs worldwide by 2030: 170M created, 92M displaced", "WEF Future of Jobs Report 2025"),
            ]),
            ("note", "Last checked 21 December 2026. This topic moves fast: we update this page as new research comes out."),

            ("h", "The honest answer in one paragraph"),
            ("p", "Fear is running well ahead of the data. Most Americans now expect AI to cost jobs, but studies of real employment data keep finding the same thing: no clear rise in unemployment or fall in wages among the workers most exposed to AI. Anthropic's December 2026 report puts it plainly: \"AI has not visibly affected unemployment or wages.\" What has changed is the entry point. Young people trying to start careers in AI-exposed fields such as software, customer support and some office roles are being hired more slowly. So the risk today is less \"I'll be fired\" and more \"fewer people will be hired to do what I do\"."),

            ("h", "What the research shows, side by side"),
            ("table", {
                "head": ["Source", "What it found", "What it means for you"],
                "rows": [
                    ["Anthropic Economic Index (Dec 2026)", "No visible effect on unemployment or wages. Productivity is growing faster in AI-exposed industries, by an estimated 0.3–1 percentage points a year.", "AI is making existing workers more productive, not mainly replacing them, so far."],
                    ["Anthropic labor market study (Mar 2026)", "No systematic increase in unemployment for highly exposed workers. A 14% drop in the job-finding rate for 22–25 year-olds in exposed jobs, which the authors call barely statistically significant; no drop for workers over 25.", "Experience protects you. Entry-level hiring is where the squeeze is."],
                    ["Stanford Digital Economy Lab (Aug 2026)", "Employment of 22–25 year-olds in the most AI-exposed jobs is about 19% below where it would otherwise be.", "If you're starting out in an exposed field, you need more proof of skill than graduates did five years ago."],
                    ["WEF Future of Jobs (2025)", "170 million jobs created and 92 million displaced by 2030, a net gain of 78 million. About 39% of core skills change by 2030.", "Jobs churn: tasks and skills change faster than whole occupations disappear."],
                    ["Pew Research Center (2026)", "71% of US adults expect fewer jobs over 20 years; only 5% expect more.", "Public worry is high. That's a reason to plan, not to panic."],
                ],
            }),

            ("h", "Why tasks matter more than job titles"),
            ("p", "AI doesn't take jobs; it takes tasks. Every job is a bundle of tasks, and AI is much better at some than others. A paralegal, a marketer and a software developer all have tasks AI now does well, and tasks it still can't. If you are thinking of moving towards AI work itself, see [is AI a good career](/answers/is-ai-a-good-career/)."),
            ("table", {
                "head": ["Task type", "AI exposure", "Examples"],
                "rows": [
                    ["Routine screen work with clear rules", "High: AI can often do it alone", "First drafts, data entry, summarising documents, standard code, answering common questions, translation."],
                    ["Expert work with a checkable output", "Medium: AI speeds it up, people check it", "Analysis, research, reports, complex code, design, legal and financial drafting."],
                    ["Judgment, relationships and accountability", "Low: AI assists at most", "Advising clients, managing people, negotiating, deciding under uncertainty, owning the result."],
                    ["Physical, hands-on work in changing settings", "Low for now", "Nursing, trades, care work, field service, hospitality."],
                ],
            }),

            ("h", "Check your own risk in 5 minutes"),
            ("p", "Write down the 10 tasks that fill most of your week and estimate the hours for each. Then ask each question below:"),
            ("steps", [
                ("Could AI do this task today, with a person only checking?", "Try it: give the task to ChatGPT, Claude, Gemini or Copilot and see how close it gets. Mark the task high if it gets 80% of the way."),
                ("Does the task need trust, relationships or accountability?", "If a client, patient or manager needs a person to own it, mark it lower."),
                ("Is the task done at a screen with clear inputs and outputs?", "Those are the tasks moving fastest."),
                ("Add up the hours.", "If more than half your week is high-exposure tasks, your role is likely to change significantly in the next few years. That's your signal to move up the value chain now."),
            ]),
            ("p", "Prompt to help: “Here is a list of my weekly tasks and hours [paste]. For each, rate how much current AI tools could do it (high, medium, low) and explain why. Then suggest which higher-value tasks I could move towards using the time saved.”"),

            ("h", "Roles under the most and least pressure"),
            ("table", {
                "head": ["More pressure", "Less pressure or growing"],
                "rows": [
                    ["Entry-level software and QA roles focused on routine code", "Data scientists: BLS projects 35% growth from 2025 to 2035"],
                    ["Tier-1 customer support and call centres", "Roles combining AI with field expertise: finance, law, health, marketing"],
                    ["Basic content writing, translation and transcription", "Care, health and hands-on trades"],
                    ["Data entry and routine admin", "AI and machine learning specialists, among the WEF's fastest-growing roles"],
                    ["Junior research and report-drafting roles", "People who manage, sell, negotiate and advise"],
                ],
            }),
            ("note", "\"More pressure\" doesn't mean these jobs disappear. It means fewer people do more with AI, and new hires are expected to bring stronger skills."),

            ("h", "What to do now: a practical plan"),
            ("steps", [
                ("Become the person on your team who uses AI best.", "Workers who use AI well are the ones getting more productive. In Anthropic's survey, 84% of highly exposed workers said AI raises their productivity a lot or enormously."),
                ("Move towards judgment and people.", "Take on the parts of your job AI can't do: client conversations, decisions, reviewing others' work, training colleagues."),
                ("Get proof, not just certificates.", "Measure one thing AI helped you do better or faster, and write it down. That's your evidence in reviews and interviews."),
                ("Build skills in a growing area next to yours.", "See which AI skills employers pay for in [the AI skills employers want in 2027](/answers/ai-skills-employers-want/)."),
                ("Keep your network warm.", "If roles in your field shrink, the next job usually comes through people who know your work."),
                ("Keep a financial buffer.", "Three to six months of expenses gives you time to retrain or move if your role changes faster than expected."),
            ]),

            ("h", "If you're just starting your career"),
            ("p", "You're facing the hardest part of the shift: employers are hiring fewer juniors in AI-exposed fields and expect new hires to be useful sooner. What helps:"),
            ("ul", [
                "Aim for roles where AI helps people rather than replaces them, such as client-facing work, operations, healthcare and sales.",
                "Show you can do the work AI can't: judgment, checking AI output, and working with people.",
                "Build two or three small real-world projects where you used AI and measured the result.",
                "Read our guide to [using AI to find a job](/answers/use-ai-for-resume-and-job-search/) for the full job-search method.",
            ]),

            ("h", "Frequently asked questions"),
            ("faq", [
                ("Is AI causing layoffs right now?", "Some companies cite AI when cutting jobs, but the big studies of 2026 employment data find no systematic rise in unemployment among AI-exposed workers. Anthropic's December 2026 report says AI \"has not visibly affected unemployment or wages\". The clearer effect is slower hiring of young people in exposed fields."),
                ("Which jobs are safest from AI?", "Jobs that combine judgment, relationships and accountability, or hands-on work in changing physical settings: healthcare, skilled trades, management, sales and advisory roles. Jobs that mix field expertise with AI skills are also in demand."),
                ("Which jobs are most at risk from AI?", "Roles made mostly of routine screen tasks: basic writing and translation, data entry, routine admin, tier-1 customer support and routine coding. The risk is highest for entry-level positions in these fields."),
                ("Should I change careers because of AI?", "Not necessarily. Most people are better off changing what they do within their field: using AI for routine tasks and moving towards the judgment and people parts of their job. Consider a bigger move if more than half your week is tasks AI can already do."),
                ("Will AI create new jobs?", "Yes. The WEF expects 170 million new jobs by 2030 against 92 million displaced, including fast growth in AI, data and technology roles. Many new jobs will be existing roles that now require AI skills."),
                ("How fast will this happen?", "Slower than headlines suggest, but faster for new hires than for experienced workers. Plan on your job changing over the next 2 to 5 years rather than disappearing overnight."),
            ]),

            ("h", "Sources"),
            ("sources", [
                ("Anthropic: Economic Index report, Undercurrents (December 2026)", "https://www.anthropic.com/research/economic-index-december-2026-report"),
                ("Anthropic: Labor market impacts of AI, a new measure (March 2026)", "https://www.anthropic.com/research/labor-market-impacts"),
                ("Pew Research Center: Young adults increasingly wary of AI (August 2026)", "https://www.pewresearch.org/short-reads/2026/08/18/young-adults-in-the-us-are-increasingly-wary-of-ai-concerned-it-will-take-jobs/"),
                ("Pew Research Center: What we learned about AI in 2026", "https://www.pewresearch.org/short-reads/2026/12/18/what-we-learned-about-ai-in-2026/"),
                ("Stanford Digital Economy Lab: Canaries in the Coal Mine (August 2026 update)", "https://digitaleconomy.stanford.edu/app/uploads/2026/08/Canaries_August2026.pdf"),
                ("World Economic Forum: Future of Jobs Report 2025", "https://www.weforum.org/press/2025/01/future-of-jobs-report-2025-78-million-new-job-opportunities-by-2030-but-urgent-upskilling-needed-to-prepare-workforces/"),
                ("US Bureau of Labor Statistics: Data scientists, Occupational Outlook Handbook", "https://www.bls.gov/ooh/math/data-scientists.htm"),
            ]),
        ],
        "related": ["ai-skills-employers-want", "use-ai-for-resume-and-job-search", "is-ai-a-good-career", "learn-ai-with-no-coding", "use-ai-at-work-safely"],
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
        "q": "How can I use AI to find a job and tailor my resume in 2027?",
        "audience": "Job Seekers & Professionals",
        "updated": "December 2026",
        "modified": "2026-12-21",
        "minutes": 14,
        "short": "Use AI to aim better, not to apply more. Only about 3 in 100 applications reach a conversation, employers now screen with AI themselves, and 9 in 10 believe they've rejected real people because applications looked AI-generated. What works: use AI to find roles that fit, map your real evidence to each job's requirements, align your resume and LinkedIn, reach a human through referrals and outreach, and rehearse interviews. Never let it invent skills, and never paste in personal data you don't need to share.",
        "body": [
            ("stats", [
                ("3 in 100", "applications reach an interview", "Greenhouse, Fall 2026"),
                ("77%", "of US job seekers used AI in their search in the past year", "Greenhouse candidate survey, 2026"),
                ("58%", "of hiring managers now use AI to screen resumes, up from 35% in 2025", "Resume Genius, 2026"),
                ("90%", "of US employers believe they turned away real candidates because applications looked fake or AI-generated", "Greenhouse employer survey, 2026"),
            ]),
            ("note", "Last checked 21 December 2026. Hiring is changing fast, so we re-check this page regularly."),

            ("h", "What has changed: both sides now use AI"),
            ("p", "Job seekers use AI to write and send more applications. Employers respond with AI to screen them, and with more suspicion. The result is a loop: 81% of US candidates were rejected from a job in the past year without speaking to anyone, and nearly a third say it happens often."),
            ("p", "So the winning move is not more applications. It's fewer, sharper ones that clearly come from a real person with real evidence, plus a route to a human. Employers say the same: 85% want applications to reveal more about the candidate, and 54% would consider offering a live conversation earlier."),

            ("h", "How your application is actually screened"),
            ("table", {
                "head": ["Stage", "What happens", "What it means for you"],
                "rows": [
                    ["1. Eligibility questions", "Yes/no questions set by the employer: work authorisation, licences, location, sometimes years of experience.", "This is the main place you can be rejected automatically. Answer honestly and only apply where you meet the hard requirements."],
                    ["2. The applicant tracking system (ATS)", "Stores your application and lets recruiters search and rank candidates by skills and job titles.", "It mostly doesn't reject you by itself, but it decides whether you show up in searches. Use the job ad's exact terms for skills you really have."],
                    ["3. AI screening", "58% of hiring managers now use AI to screen resumes. It summarises and compares you with the role.", "Clear, specific evidence (tools, results, numbers) is what AI and humans both pick up. Vague claims get averaged away."],
                    ["4. Human review", "A recruiter skims shortlisted applications, often very quickly.", "The top third of your resume does the work. Lead with your most relevant evidence."],
                    ["5. AI interview", "52% of employers already use AI interviews and 73% use or plan to within a year.", "Prepare as for a real interview. 70% of candidates who took one said it let them show their skills."],
                    ["6. Human interviews", "57% of employers who changed their process because of fake applications added another human interview.", "Everything on your resume will be tested in conversation. Never claim what you can't explain."],
                ],
            }),

            ("h", "The ATS myth vs. reality"),
            ("table", {
                "head": ["You may have heard", "What the evidence says"],
                "rows": [
                    ["\"75% of resumes are rejected by robots.\"", "This figure has no verifiable source. In interviews with 25 US recruiters, 23 said their ATS doesn't auto-reject on formatting or content; all of them used eligibility filters."],
                    ["\"Stuff the resume with keywords.\"", "Recruiters search by skills, so the right terms matter, but 49% of employers have seen candidates claim skills they don't have, and they now test for it."],
                    ["\"Hide keywords in white text for the AI.\"", "28% of employers say they've seen hidden text aimed at AI reviewers. It's a known trick, and being caught ends your application."],
                    ["\"Fancy templates get you noticed.\"", "Columns, tables, text boxes and graphics can scramble how your resume is read. A clean, single-column layout is safest."],
                    ["\"Apply to as many jobs as possible.\"", "Volume is why 97% of applications never reach a conversation. Tailored applications plus a referral beat mass applying."],
                ],
            }),

            ("h", "Step 1: Find roles that actually fit"),
            ("p", "Most people search only for their last job title. AI is good at showing you adjacent roles your experience already qualifies you for."),
            ("ul", [
                "Map your options: give AI your resume and ask for 10 job titles you could apply for, grouped into same role, adjacent role and stretch role, with the skills each one needs.",
                "Read job ads properly: paste an ad and ask which requirements are must-haves and which are nice-to-haves. Many people skip jobs they could get because they don't meet every line.",
                "Build a target list: ask for 20 companies in your city or industry that hire for your role, then check each one yourself. AI's company lists are often out of date.",
                "Use your job site's AI search: LinkedIn lets you describe the job you want in your own words, and shows how your skills match each posting. Its cover-letter help is a Premium feature.",
            ]),
            ("p", "Prompt: “Here is my resume. Suggest 10 job titles I could realistically apply for: 4 that match my current role, 4 adjacent roles, and 2 stretch roles. For each, list the 3 skills employers expect and say which of them my resume already proves.”"),

            ("h", "Step 2: Build a master resume with real evidence"),
            ("p", "Before tailoring anything, build one long master document with every achievement you can prove. AI is a good interviewer for this: it asks the questions that pull out numbers you forgot."),
            ("p", "Prompt: “Interview me about my last two jobs to find achievements for my resume. Ask one question at a time. For each task I mention, ask what changed because of my work: time saved, money, volume, quality or customer results. At the end, write each achievement as one line starting with a verb, with a number where I gave one. Don't add anything I didn't say.”"),

            ("h", "Step 3: Tailor each application in 10 minutes"),
            ("steps", [
                ("Pull out the requirements.", "Paste the job ad and ask AI to list the 6 to 8 requirements that matter most, in order, using the ad's exact wording."),
                ("Map your evidence.", "Ask it to match each requirement to a line in your master resume, and mark each one as strong, weak or missing."),
                ("Fix the gaps honestly.", "For weak matches, rewrite the line to show the relevant part of what you did. For missing ones, either show related experience or accept the gap. Never invent it."),
                ("Mirror the language.", "Where the ad says \"stakeholder management\" and you wrote \"worked with teams\", use their term, but only for skills you really have."),
                ("Reorder for the top third.", "Put the most relevant 3 achievements at the top of your latest role, and adjust your summary to name the role you're applying for."),
                ("Check it yourself.", "Read every line aloud. If you couldn't explain it in an interview, delete it."),
            ]),
            ("p", "Worked example for a marketing coordinator role that asks for \"campaign reporting\" and \"HubSpot\":"),
            ("table", {
                "head": ["Requirement in the ad", "Original line", "Tailored line"],
                "rows": [
                    ["Campaign reporting", "Responsible for marketing reports.", "Built a weekly campaign report for 6 channels, cutting reporting time from 4 hours to 1."],
                    ["HubSpot", "Used various marketing tools.", "Ran email campaigns in HubSpot for 12,000 contacts, lifting open rates from 21% to 29%."],
                    ["Cross-team work", "Worked with sales team.", "Agreed lead-scoring rules with sales, so 30% more leads were followed up within a day."],
                ],
            }),
            ("p", "Prompt: “Here is a job ad and my resume. List the 8 requirements that matter most, using the ad's wording. For each, quote the line in my resume that proves it and rate it strong, weak or missing. Then suggest rewrites for weak lines using only facts in my resume. Do not add skills, tools or numbers I haven't given you.”"),

            ("h", "Step 4: Align your LinkedIn profile"),
            ("p", "Recruiters search LinkedIn by skills, titles and tools, and increasingly use AI to summarise and rank profiles. Specific tools and results give both the search and the AI something to find. Your profile should tell the same story as your resume."),
            ("table", {
                "head": ["Part of the profile", "What to do"],
                "rows": [
                    ["Headline", "Target role + specialism + proof, e.g. \"Marketing Coordinator · Email & HubSpot · Grew open rates 38%\". Not just your current title."],
                    ["About", "4 to 6 short lines: who you help, what you're good at, two results, what you're looking for. First person, plain language."],
                    ["Experience", "The same achievements as your resume, with the tools named. Recruiters search for tools."],
                    ["Skills", "List the skills from the job ads you're targeting that you really have, most important first."],
                    ["Consistency", "Same job titles and dates as your resume. Mismatches look suspicious now that employers worry about fake candidates."],
                    ["Open to work", "Set the job titles and locations you want, so recruiter searches can find you."],
                ],
            }),
            ("p", "Prompt: “Here is my resume and the type of role I want. Write 3 LinkedIn headline options under 220 characters, and an About section of 5 short lines in first person. Use only facts from my resume.”"),

            ("h", "Step 5: Get to a human"),
            ("p", "With most applications never reaching a conversation, a person who can put your name forward is worth more than any resume tweak. Nearly half of job seekers now look for a referral, and employers say they want to see more of the real candidate."),
            ("ul", [
                "Find people: former colleagues, alumni from your school, people in the team you'd join, and recruiters at your target companies.",
                "Ask for a conversation, not a job: a short, specific message gets far more replies than \"please refer me\".",
                "Use AI to draft, then rewrite it in your own words. Generic AI messages are easy to spot.",
            ]),
            ("p", "Prompt: “Draft a LinkedIn message of under 80 words to a [role] at [company]. Mention one specific thing about their team or work, one sentence on my relevant experience, and ask for a 15-minute chat about the team, not a referral. Friendly and direct, no flattery.”"),

            ("h", "Step 6: Prepare for interviews, including AI interviews"),
            ("steps", [
                ("Research the company.", "Ask AI for a briefing on the company's products, customers, recent news and likely challenges, then check the facts on the company's own site and recent articles."),
                ("Predict the questions.", "Paste the job ad and ask for the 12 questions you're most likely to get, including the hardest one about your weakest requirement."),
                ("Build STAR stories.", "For each key requirement, prepare one story: situation, task, action, result. Ask AI to tighten them to under 2 minutes each."),
                ("Run a mock interview.", "Ask AI to play the interviewer, one question at a time, and give honest feedback after each answer. Voice mode makes this much closer to the real thing."),
                ("Prepare for AI interviews.", "Test your camera and sound, look at the camera, answer the question asked, and use a concrete example in every answer. Ask the employer how responses are reviewed."),
                ("Prepare your questions.", "Ask about the team's biggest challenge this year and what success looks like after 90 days."),
            ]),
            ("p", "Prompt: “Act as the hiring manager for this role [paste the ad]. Interview me with one question at a time. After each answer, score it from 1 to 5 for relevance, evidence and clarity, and tell me exactly what would make it a 5.”"),

            ("h", "Step 7: Offer and salary"),
            ("ul", [
                "Find the range: many job ads now include a pay range, and several US states require it. Use those, salary surveys and people in the field, not an AI guess.",
                "Practise the conversation: ask AI to play the recruiter and push back on your number, so you rehearse staying calm and specific.",
                "Negotiate more than salary: start date, remote days, learning budget, title and review timing.",
            ]),
            ("p", "Prompt: “I've been offered [salary] for [role] in [city]. The posted range was [range]. Help me write a short, polite reply that asks for [target], based on these three reasons: [your evidence]. Then play the recruiter and push back so I can practise.”"),

            ("h", "What gets candidates rejected now"),
            ("ul", [
                "Claiming skills you don't have. 49% of employers have seen it, and many now add interviews to test it.",
                "Hidden text or keyword tricks aimed at AI screeners. Employers know about them.",
                "Identical AI-polished applications. Recruiters describe sifting through \"AI-polished resumes that all look the same\".",
                "Mass applying to jobs you don't fit, which buries your good applications and burns your reputation with recruiters.",
                "Dates, titles or skills that don't match between your resume, LinkedIn and what you say in interviews.",
                "Letting an AI agent apply for you without checking. 69% of job seekers would use an AI agent in their search, but only 5% would let one apply on its own.",
            ]),

            ("h", "Watch out for job scams"),
            ("p", "AI makes fake recruiters and job ads more convincing. Reported losses to job scams in the US topped $220 million in just the first half of 2024, from about 20,000 reports, compared with about 5,000 reports in all of 2023 (FTC)."),
            ("ul", [
                "You're asked to pay for training, equipment or \"processing\" before you start.",
                "You get paid for simple online tasks, then asked to deposit money to unlock earnings. These \"task scams\" are one of the most common job scams.",
                "The offer arrives without a real interview, often by text or messaging app.",
                "The recruiter uses a personal email address or a domain that doesn't match the company.",
                "You're asked for your Social Security number, bank details or ID before a written offer.",
            ]),
            ("p", "If in doubt, find the job on the company's own careers page and contact them through their official website."),

            ("h", "Keep your personal data out"),
            ("ul", [
                "Remove your full address, phone number, ID numbers and references' details before pasting your resume into an AI tool. They aren't needed for editing.",
                "Use a temporary or incognito chat for job-search work if you don't want it saved or used for training.",
                "Check your assistant's training settings: our [AI assistant guide](/answers/which-ai-assistant-should-i-use/) shows where to turn training off in each one.",
            ]),

            ("h", "A 14-day job-search plan"),
            ("steps", [
                ("Days 1–2: Choose your targets.", "Use the role-mapping prompt, pick 2 job titles to focus on, and read 10 real ads for each to see what they ask for."),
                ("Days 3–4: Build your master resume.", "Run the achievement interview and collect 15 to 25 evidence lines with numbers."),
                ("Day 5: Align LinkedIn.", "Update your headline, About, experience and skills, and set Open to Work for your target titles."),
                ("Days 6–7: Build a target list.", "Choose 20 companies and find 2 people at each one to contact."),
                ("Days 8–12: Apply and reach out.", "Send 2 tailored applications a day using the 10-minute method, with an outreach message for each one."),
                ("Days 13–14: Prepare and review.", "Build your STAR stories, run two mock interviews, and check which applications and messages got replies, then do more of what worked."),
            ]),
            ("p", "Want to know which skills to build while you search? See [the AI skills employers want in 2027](/answers/ai-skills-employers-want/)."),

            ("h", "Frequently asked questions"),
            ("faq", [
                ("Is it okay to use AI to write my resume?", "Yes, as an editor and coach. 77% of US job seekers used AI in their search last year. The problem is not using AI; it's generic or invented content. Use AI to find and sharpen your real evidence, then make sure every line sounds like you and is something you can explain."),
                ("Can employers tell if my resume was written by AI?", "Often they think they can: 90% of US employers believe they've rejected real candidates because applications looked fake or AI-generated. That's why specific, verifiable details matter: real numbers, named tools and results that only you could write."),
                ("Do I still need keywords for the ATS?", "Yes, but only honest ones. Recruiters search candidates by skills and job titles, so use the job ad's exact terms for skills you really have. Most ATS software doesn't reject you on its own; the automatic rejections usually come from yes/no eligibility questions."),
                ("Should I use auto-apply bots that send hundreds of applications?", "We'd avoid them. Volume is already why 97% of applications never reach a conversation, and mass-sent applications are exactly what employers are filtering out. Two tailored applications a day with a personal message will usually do better."),
                ("How do I prepare for an AI interview?", "Treat it like a real interview: research the company, prepare STAR stories, and practise out loud with an AI mock interviewer. 48% of US job seekers took an AI interview last year, and 70% of them said it let them show their skills. It's fine to ask how your answers will be reviewed."),
                ("Which AI tool is best for job searching?", "Any of the major assistants handles resumes, cover letters and interview practice on its free plan. Use your job site's own AI search to find roles. See our comparison of [ChatGPT, Claude, Gemini and Copilot](/answers/which-ai-assistant-should-i-use/)."),
                ("How do I explain a career gap with AI's help?", "Ask AI to help you write one or two honest sentences about what you did during the gap (caring, study, health, freelance work, a project) and what you're ready for now. Keep it short and factual, and practise saying it out loud."),
            ]),

            ("h", "Sources"),
            ("sources", [
                ("Greenhouse: 2026 Future of Hiring Employer Report (Nov 2026)", "https://www.greenhouse.com/newsroom/nine-in-ten-employers-believe-theyve-turned-away-real-candidates-as-ai-floods-job-applications"),
                ("Greenhouse: 2026 Future of Hiring Candidate Report (Oct 2026)", "https://www.greenhouse.com/newsroom/6-in-10-job-seekers-are-rethinking-how-they-write-to-avoid-sounding-like-ai-even-as-most-use-it-in-their-search"),
                ("Greenhouse: Hire Standard recruiting benchmarks (Fall 2026)", "https://www.greenhouse.com/recruiting-benchmarks"),
                ("Resume Genius: 2026 Hiring Trends Report (survey of 1,500 US hiring managers)", "https://resumegenius.com/blog/job-hunting/hiring-trends-report-2026"),
                ("HR.com / Enhancv: recruiter interviews on ATS auto-rejection (April 2026)", "https://www.hr.com/en/app/blog/2026/04/ats-rejection-myth-debunked-92-of-recruiters-confi_mntajhyq.html"),
                ("FTC: Gamified job scams drive record losses (Dec 2024)", "https://www.ftc.gov/news-events/data-visualizations/data-spotlight/2024/12/paying-get-paid-gamified-job-scams-drive-record-losses"),
                ("LinkedIn Help: Search and apply for jobs (AI-powered job search, job match)", "https://www.linkedin.com/help/linkedin/topic/a153003"),
            ]),
        ],
        "related": ["ai-skills-employers-want", "which-ai-assistant-should-i-use", "will-ai-take-my-job", "can-i-trust-ai-answers", "use-ai-at-work-safely"],
    },
    {
        "slug": "use-ai-at-work-safely",
        "q": "Is it safe to use ChatGPT or other AI tools at work?",
        "audience": "Job Seekers & Professionals",
        "updated": "December 2026",
        "modified": "2026-12-21",
        "minutes": 10,
        "short": "Yes, if you use the tools your employer approves and keep sensitive data out of personal AI accounts. Personal plans of ChatGPT, Claude, Gemini and Copilot can use your chats to train their models by default; business plans don't. The real risk is \"shadow AI\": staff using personal tools for work. IBM found that 1 in 5 breached organisations had a breach involving shadow AI, adding about $670,000 to the cost. Check your company's policy, use the work account, and never paste customer, employee, financial or confidential data into a personal AI tool.",
        "body": [
            ("stats", [
                ("1 in 5", "breached organisations reported a breach involving shadow AI (staff using unapproved AI tools)", "IBM Cost of a Data Breach, 2025"),
                ("$670K", "extra breach cost for organisations with high levels of shadow AI", "IBM Cost of a Data Breach, 2025"),
                ("97%", "of organisations with AI-related breaches had no proper AI access controls", "IBM Cost of a Data Breach, 2025"),
                ("63%", "of breached organisations had no AI governance policy, or were still writing one", "IBM Cost of a Data Breach, 2025"),
            ]),
            ("note", "Last checked 21 December 2026 against each AI company's data and privacy pages."),

            ("h", "The one rule that matters most"),
            ("p", "Use your company's approved AI tool, signed in with your work account. Business plans like ChatGPT Business and Enterprise and Microsoft 365 Copilot with a work account don't use your data to train models by default, and your IT team can control and audit them. A personal account on the same product follows different rules."),

            ("h", "Personal vs work accounts: what actually happens to your data"),
            ("table", {
                "head": ["Assistant", "Personal plan", "Business plan"],
                "rows": [
                    ["ChatGPT", "Chats can train models by default (Free, Plus, Pro). Turn off \"Improve the model for everyone\" in Data controls.", "Business, Enterprise and Edu: no training on your data by default."],
                    ["Claude", "Chats can train models unless you turn off \"Model Improvement\" in Privacy settings. Incognito chats are never used.", "Team and Enterprise plans are covered by commercial terms."],
                    ["Gemini", "Training depends on your Gemini activity settings; chats kept 18 months by default; reviewed chats up to 3 years.", "Work and school accounts follow Google Workspace data terms."],
                    ["Copilot", "Signed-in personal accounts are used for training unless you opt out; kept 18 months by default.", "Microsoft 365 Copilot with a work (Entra ID) account is excluded from training."],
                ],
            }),
            ("p", "More detail, including where to find each setting: [our AI assistant comparison](/answers/which-ai-assistant-should-i-use/)."),

            ("h", "What you can and can't paste into AI"),
            ("table", {
                "head": ["", "Examples", "Personal AI account", "Approved work AI"],
                "rows": [
                    ["Green", "Public information, your own rough ideas, general questions, anonymised text", "Yes", "Yes"],
                    ["Amber", "Internal documents, meeting notes, draft strategies, code", "No", "Yes, if policy allows"],
                    ["Red", "Customer or patient data, employee records, passwords and keys, financial results before release, legal matters, anything under NDA", "Never", "Only if policy explicitly allows, and the tool is approved for that data"],
                ],
            }),
            ("p", "When in doubt, anonymise: replace names, account numbers, company names and figures with placeholders before you paste."),

            ("h", "The five real risks, and how to avoid each one"),
            ("table", {
                "head": ["Risk", "What can go wrong", "How to avoid it"],
                "rows": [
                    ["Data leaking", "Confidential information is kept or used for training by a personal account outside your company's control.", "Use the approved work tool; keep red data out; turn off training on personal accounts."],
                    ["Wrong answers", "AI states false facts, numbers or legal points confidently, and you pass them on.", "Check every fact and figure that matters. See [can you trust AI answers](/answers/can-i-trust-ai-answers/)."],
                    ["Copyright and ownership", "AI output may resemble existing work, or your contract may say how AI can be used for client work.", "Don't publish AI images or text as-is for important work; check your client contracts."],
                    ["Hidden instructions", "Documents, emails or web pages can contain hidden text that steers AI tools, especially AI agents that take actions.", "Be careful letting AI act on outside content; keep a human approval step for sending, paying or deleting."],
                    ["Breaking policy", "Using unapproved tools can breach company policy or regulations, even when your intentions are good.", "Read your AI policy; if there isn't one, ask your manager or IT before using AI on work data."],
                ],
            }),

            ("h", "A 10-point checklist before you use AI for work"),
            ("ol", [
                "Does my company have an AI policy, and have I read it?",
                "Am I using the approved tool, signed in with my work account?",
                "Is any of this data red (customer, employee, financial, legal, confidential)?",
                "Have I removed names and identifying details I don't need?",
                "Is training turned off if this is a personal account and the data is green?",
                "Will I check the facts, numbers and quotes before I use the output?",
                "Am I allowed to use AI for this client or project under our contracts?",
                "Would I be comfortable if my manager saw this conversation?",
                "Is a person approving anything the AI sends, pays, deletes or publishes?",
                "Should I tell my team or client that AI helped with this work?",
            ]),

            ("h", "If your company has no AI policy yet"),
            ("p", "You're not alone: 63% of breached organisations in IBM's study had no AI governance policy or were still writing one. Until there is one:"),
            ("ul", [
                "Ask your manager or IT which tools are allowed, and get the answer in writing.",
                "Treat everything except public information as off-limits for personal AI accounts.",
                "Suggest a simple starting policy: approved tools, the green/amber/red data rule, and who to ask.",
                "If you lead a team or business, our [AI data security deep dive](/thoughts/ai-data-security-protect-company-data/) explains how to set this up properly.",
            ]),

            ("h", "Frequently asked questions"),
            ("faq", [
                ("Can my employer see what I type into ChatGPT?", "On a company-managed business or enterprise plan, administrators can usually access and audit usage, depending on settings. On your personal account, your employer can't see your chats, but you may still be breaking company policy if you use it for work data."),
                ("Is ChatGPT Enterprise or Microsoft Copilot safe for confidential data?", "They are designed for it: business plans don't train on your data by default and come with admin controls. Whether a specific kind of data is allowed is set by your company's policy, so check it."),
                ("Is it okay to use AI to write emails at work?", "Yes, for most emails. Keep customer or confidential details out of personal tools, and read the email before sending: you're responsible for what it says."),
                ("Does turning off training make a personal account safe for work data?", "No. It stops your chats being used for training, but they may still be stored, and the account sits outside your company's control. Use an approved work tool for anything internal."),
                ("Do I need to tell people I used AI?", "It depends on your company and clients. Many organisations now expect disclosure for client deliverables and published content. If in doubt, say how AI was used and what you checked."),
            ]),

            ("h", "Sources"),
            ("sources", [
                ("IBM: Cost of a Data Breach Report 2025 press release (July 2025)", "https://newsroom.ibm.com/2025-07-30-ibm-report-13-of-organizations-reported-breaches-of-ai-models-or-applications,-97-of-which-reported-lacking-proper-ai-access-controls"),
                ("OpenAI: Data controls FAQ", "https://help.openai.com/en/articles/7730893-data-controls-faq"),
                ("Anthropic: Is my data used for model training?", "https://privacy.claude.com/en/articles/10023580"),
                ("Google: Gemini Apps Privacy Hub", "https://support.google.com/gemini/answer/13594961"),
                ("Microsoft: Privacy FAQ for Microsoft Copilot", "https://support.microsoft.com/en-us/topic/privacy-faq-for-microsoft-copilot-27b3a435-8dc9-4b55-9a4b-58eeb9647a7f"),
            ]),
        ],
        "related": ["which-ai-assistant-should-i-use", "can-i-trust-ai-answers", "will-ai-take-my-job", "ai-skills-employers-want"],
    },
    {
        "slug": "learn-ai-with-no-coding",
        "q": "How do I start learning AI with no coding background?",
        "audience": "Students & Learners",
        "updated": "December 2026",
        "modified": "2026-12-31",
        "minutes": 10,
        "short": "Start by using AI, not studying it. Pick one assistant, use it every day on real tasks for two weeks, and take one short free course alongside: Elements of AI, Anthropic's AI Fluency course or DeepLearning.AI's Generative AI for Everyone. Then build one small project that saves you real time. You don't need to code for most AI skills employers want. Learn prompting, checking output and protecting data first, and add no-code automation if you want more.",
        "body": [
            ("stats", [
                ("49%", "of US adults now use an AI chatbot, up from 33% in 2024", "Pew Research Center, 2026"),
                ("62%", "average pay premium for jobs that ask for AI skills", "PwC Global AI Jobs Barometer, 2026"),
                ("4 hrs", "is all Anthropic's free AI Fluency course takes", "Anthropic Academy"),
                ("95%", "of UK undergraduates already use AI in some way", "HEPI Student AI Survey, 2026"),
            ]),
            ("note", "Course details checked 21 December 2026 on each provider's own site."),

            ("h", "What \"learning AI\" means without code"),
            ("p", "There are two kinds of AI skill. Using AI well means getting reliable results from tools like ChatGPT, Claude, Gemini and Copilot, checking them and fitting them into your work. Building AI means writing code to create AI systems. Almost every job now values the first; only technical roles need the second. You can go a long way, and get paid more, with no code at all."),
            ("table", {
                "head": ["Level", "What you can do", "Coding needed?"],
                "rows": [
                    ["1. User", "Write clear prompts, check answers, use AI for writing, research and analysis.", "No"],
                    ["2. Power user", "Use files, projects, deep research and data analysis features; build repeatable prompts and custom assistants.", "No"],
                    ["3. Automator", "Connect AI to your apps with no-code tools (Zapier, Make, Power Automate) so routine work runs itself.", "No"],
                    ["4. Builder", "Build AI features and agents with code and APIs.", "Yes, Python helps"],
                ],
            }),

            ("h", "The best free and low-cost courses to start"),
            ("table", {
                "head": ["Course", "Provider", "Time", "Cost", "Best for"],
                "rows": [
                    ["Elements of AI (Part 1)", "University of Helsinki & MinnaLearn", "Self-paced", "Free", "Understanding what AI is and isn't, with no maths or code"],
                    ["AI Fluency: Framework and Foundations", "Anthropic", "About 4 hours, 14 lessons", "Free", "Working with AI well: delegation, describing tasks, checking output"],
                    ["Generative AI for Everyone", "DeepLearning.AI (Andrew Ng)", "About 5 hours", "Free to watch; certificate with PRO", "How generative AI works and where it fits in work"],
                    ["Google AI Essentials", "Google, on Coursera", "Under 5 hours", "$49/month after a 7-day trial", "A recognised certificate and practical workplace use"],
                    ["OpenAI Academy", "OpenAI", "Varies by track", "Free to browse", "Tracks on applying AI at work and teaching with AI"],
                ],
            }),
            ("p", "You don't need all of them. One course plus daily practice beats five courses with none."),

            ("h", "A 30-day plan for complete beginners"),
            ("steps", [
                ("Week 1: Pick one assistant and use it daily.", "Use it for real things: emails, planning, explaining something you're reading. Our [assistant comparison](/answers/which-ai-assistant-should-i-use/) helps you choose; any free plan is fine."),
                ("Week 2: Learn to prompt and check.", "Take one free course. Practise giving context, an example and a format. Check facts the AI gives you and keep notes on what it gets wrong."),
                ("Week 3: Use the power features.", "Upload a long document and ask questions about it, analyse a small spreadsheet, try a deep research report and create a project with saved instructions."),
                ("Week 4: Build one small project.", "Automate or speed up one task you do every week. Measure the time saved, and write up what you did, how you checked it and the result."),
            ]),

            ("h", "Five beginner projects that build real skills"),
            ("ul", [
                "A personal study or research assistant: a project with your notes and readings that quizzes you and explains what you got wrong.",
                "A weekly report in 10 minutes: give AI a spreadsheet and a template and get a draft summary with charts, then check the numbers.",
                "An email triage routine: a saved prompt that sorts, summarises and drafts replies to your messages.",
                "A no-code automation: new form responses go to a spreadsheet, AI summarises them, and you get a daily digest by email.",
                "A job-search kit: a master resume, a tailoring prompt and an interview coach. See our [job search guide](/answers/use-ai-for-resume-and-job-search/).",
            ]),

            ("h", "The skills to focus on, in order"),
            ("ol", [
                "Prompting: context, goal, examples, format, then refine.",
                "Checking: spotting invented facts, wrong numbers and weak reasoning.",
                "Data judgment: knowing what never to paste into an AI tool.",
                "Working with files and data: documents, spreadsheets and images.",
                "Workflow thinking: seeing which steps of a process AI can speed up.",
                "No-code automation: connecting AI to the apps you already use.",
            ]),
            ("p", "These line up closely with what employers hire for; see [the AI skills employers want in 2027](/answers/ai-skills-employers-want/)."),

            ("h", "When it's worth learning to code"),
            ("p", "If you enjoy the automation stage and want to build AI tools for others, learn basic Python and how to call AI models through their APIs. That opens up technical roles. Our free [hands-on labs](/labs/) and [AI Blueprints](/blueprints/) show how real AI systems are built when you're ready. To see how those tools fit together, start with our [AI agent architecture diagrams](/blueprints/ai-agent-architecture/). Weighing it as a job? Read [is AI a good career](/answers/is-ai-a-good-career/)."),

            ("h", "Common mistakes"),
            ("ul", [
                "Collecting certificates instead of practising on real tasks.",
                "Trusting AI output without checking it.",
                "Learning ten tools a little instead of one tool well.",
                "Waiting for the perfect course. Start today with a free assistant.",
                "Pasting personal or work data into tools without checking the privacy settings.",
            ]),

            ("h", "Frequently asked questions"),
            ("faq", [
                ("Can I learn AI without maths or coding?", "Yes. Using AI well, which is what most employers want, needs no maths or code. Courses like Elements of AI and Anthropic's AI Fluency are written for complete beginners."),
                ("How long does it take to learn AI as a beginner?", "You can be useful in a month: two weeks of daily use plus a short course, then one small project. Getting really good takes a few months of regular practice on real work."),
                ("Which AI certificate is worth getting?", "A certificate helps a little; proof helps far more. If you want one, Google AI Essentials is widely recognised. Pair it with one real project where AI saved time or improved quality."),
                ("Which AI tool should a beginner start with?", "Any major assistant's free plan: ChatGPT, Claude, Gemini or Copilot. Choose the one that fits the apps you already use, and stick with it for a month."),
                ("Is it too late to learn AI?", "No. About half of US adults use chatbots, but far fewer use them well. Skills in prompting, checking output and automating work are still in short supply."),
            ]),

            ("h", "Sources"),
            ("sources", [
                ("Elements of AI (University of Helsinki & MinnaLearn)", "https://www.elementsofai.com/"),
                ("Anthropic Academy: AI Fluency, Framework and Foundations", "https://academy.claude.com/courses/ai-fluency-framework-foundations"),
                ("DeepLearning.AI: Generative AI for Everyone", "https://www.deeplearning.ai/courses/generative-ai-for-everyone"),
                ("Google: AI Essentials", "https://grow.google/ai-essentials/"),
                ("OpenAI Academy", "https://academy.openai.com"),
                ("Pew Research Center: What we learned about AI in 2026", "https://www.pewresearch.org/short-reads/2026/12/18/what-we-learned-about-ai-in-2026/"),
                ("PwC: 2026 Global AI Jobs Barometer", "https://www.pwc.com/gx/en/news-room/press-releases/2026/pwc-2026-ai-jobs-barometer.html"),
            ]),
        ],
        "related": ["ai-skills-employers-want", "is-ai-a-good-career", "which-ai-assistant-should-i-use", "students-use-ai-without-cheating"],
    },
    {
        "slug": "students-use-ai-without-cheating",
        "q": "How can students use AI without cheating?",
        "audience": "Students & Learners",
        "updated": "December 2026",
        "modified": "2026-12-21",
        "minutes": 10,
        "short": "Use AI to help you learn, not to do the work you're being graded on. Explaining concepts, quizzing you, giving feedback on your draft and helping you plan are usually fine. Submitting AI-written work as your own is not. Rules differ by school and even by assignment, so check each one, and disclose how you used AI when asked. Keep your notes and drafts: AI detectors make mistakes, and your version history is your best defence.",
        "body": [
            ("stats", [
                ("70%", "of US teens use AI for schoolwork", "Common Sense Media, 2026"),
                ("94%", "of UK undergraduates use AI to help with assessed work", "HEPI Student AI Survey, 2026"),
                ("12%", "of UK students put AI-generated text directly into assessed work, up from 3% in 2024", "HEPI, 2026"),
                ("27%", "of US teens say a teacher has talked with them about using AI safely", "Common Sense Media, 2026"),
            ]),
            ("note", "Last checked 21 December 2026. Always follow your own school's and teacher's rules: they come first."),

            ("h", "The simple test: is AI helping you learn, or doing the learning?"),
            ("p", "An assignment exists to build and show a skill. If AI does the part that is being assessed, you skip the learning and misrepresent your work. If AI helps you understand, practise or improve work that's genuinely yours, it's usually a study aid, like a tutor."),

            ("h", "What's usually okay, and what isn't"),
            ("table", {
                "head": ["", "Examples", "Usually"],
                "rows": [
                    ["Green", "Explaining a concept in simpler words; quizzing you before a test; making flashcards from your notes; suggesting a study plan; explaining why your answer to a practice problem was wrong", "Fine almost everywhere"],
                    ["Amber", "Brainstorming topics; outlining an essay; feedback on your draft; checking grammar; finding sources to read", "Depends on the assignment: check the rules and disclose"],
                    ["Red", "Writing your essay or answers; solving graded problems for you; paraphrasing AI text to hide it; using AI in a closed-book test; inventing sources", "Academic misconduct almost everywhere"],
                ],
            }),

            ("h", "How students actually use AI"),
            ("ul", [
                "Among US teens who use AI, 63% use it to get answers to schoolwork: 25% use those answers as-is, 31% rewrite them and 35% improve them (Common Sense Media, 2026).",
                "66% of teen AI users say it helps them understand schoolwork, not just finish it faster.",
                "In the UK, 95% of undergraduates use AI in some way, and 65% say assessment has changed substantially as a result (HEPI, 2026).",
                "Only 36% of UK students feel encouraged by their university to use AI, and two in five UK universities have no AI policy students can easily find.",
            ]),
            ("p", "The gap is clear: almost everyone uses AI, but few have been taught how to use it well. That's what the rest of this page is for."),

            ("h", "Seven ways to study better with AI"),
            ("steps", [
                ("Turn it into a tutor, not an answer machine.", "Prompt: “I'm studying [topic] for [course]. Don't give me answers. Ask me questions one at a time, check my reasoning, and explain only what I get wrong.”"),
                ("Explain it three ways.", "Ask for an explanation for a 12-year-old, then a normal one, then an expert one. Stop when it clicks."),
                ("Test yourself.", "Paste your notes and ask for 10 exam-style questions with a mark scheme. Answer them first, then check."),
                ("Get feedback, not rewrites.", "Prompt: “Here's my draft and the marking criteria. Tell me the three biggest weaknesses against the criteria. Don't rewrite it.”"),
                ("Plan your time.", "Give it your deadlines and ask for a realistic study schedule with breaks."),
                ("Read harder material.", "Upload a long reading and ask for a summary, key terms and the main argument, then read the original with that map."),
                ("Practise speaking.", "Use voice mode to rehearse a presentation or oral exam, and ask for questions an examiner might ask."),
            ]),

            ("h", "How to disclose AI use"),
            ("p", "If AI use is allowed, saying how you used it protects you. A short statement at the end works well:"),
            ("p", "“I used Claude to explain the concept of opportunity cost and to quiz me while revising, and ChatGPT to check grammar in my final draft. All ideas, analysis and writing are my own.”"),
            ("p", "Keep it factual: name the tool, what you used it for and what you did yourself."),

            ("h", "AI detectors make mistakes: protect yourself"),
            ("p", "AI-detection tools are not reliable proof. A Stanford study found detectors labelled 61% of essays written by non-native English speakers as AI-generated, even though people wrote all of them. Several universities, including Vanderbilt and the University of Waterloo, have switched off Turnitin's AI detector, and Turnitin itself says its score shouldn't be the only basis for action."),
            ("ul", [
                "Write in Google Docs or Word with version history on, so your drafts show how the work developed.",
                "Keep your notes, outlines and sources.",
                "Save any AI chats you used, so you can show what AI did and didn't do.",
                "If you're accused, stay calm, ask what the evidence is, and offer your version history and to talk through your work.",
            ]),

            ("h", "Why skipping the learning hurts you"),
            ("p", "Employers increasingly test what you can do in interviews and on the job, not just your grades. Entry-level roles are getting harder to land, and the people who stand out are those who can think, explain their reasoning and check AI's work. Using AI to skip learning trades a better grade now for a weaker position later. See [the AI skills employers want](/answers/ai-skills-employers-want/)."),

            ("h", "Frequently asked questions"),
            ("faq", [
                ("Is using ChatGPT for homework cheating?", "It depends on how you use it and your school's rules. Using it to explain concepts or quiz you is usually fine. Having it write answers or essays you submit as your own is cheating at almost every school."),
                ("Can teachers tell if I used AI?", "Sometimes, from writing that doesn't sound like you or references that don't exist, and some schools use detectors. But detectors often make mistakes, especially for non-native English writers, so the best protection is doing your own work and keeping your drafts."),
                ("Should I cite AI in my work?", "If your school allows AI use, follow its citation rules, which often follow APA or MLA guidance. At a minimum, add a short note on which tool you used and what for."),
                ("Can AI give me fake sources?", "Yes. AI can invent books, articles and quotes that look real. Always find and check every source yourself before citing it."),
                ("What if my school has no AI policy?", "Ask your teacher before using AI on graded work, and disclose what you did. When in doubt, use AI only for green uses like explanations and practice."),
            ]),

            ("h", "Sources"),
            ("sources", [
                ("Common Sense Media: Teens in the AI Era, Schoolwork and Skills That Matter (August 2026)", "https://about.commonsensemedia.org/research/reports/teens-ai-era-schoolwork-and-skills-matter"),
                ("HEPI: Student Generative AI Survey 2026 (March 2026)", "https://www.hepi.ac.uk/reports/student-generative-ai-survey-2026/"),
                ("HEPI: Artificial intelligence policy area (UK university AI policies)", "https://www.hepi.ac.uk/policy-areas/artificial-intelligence/"),
                ("Stanford HAI: AI detectors biased against non-native English writers", "https://hai.stanford.edu/news/ai-detectors-biased-against-non-native-english-writers"),
                ("Vanderbilt University: Why we're disabling Turnitin's AI detector", "https://www.vanderbilt.edu/brightspace/2023/08/16/guidance-on-ai-detection-and-why-were-disabling-turnitins-ai-detector/"),
                ("University of Waterloo: Discontinuing Turnitin AI detection (September 2025)", "https://uwaterloo.ca/associate-vice-president-academic/discontinuing-use-ai-detection-functionality-turnitin"),
            ]),
        ],
        "related": ["learn-ai-with-no-coding", "can-i-trust-ai-answers", "ai-skills-employers-want", "which-ai-assistant-should-i-use"],
    },
    {
        "slug": "is-ai-a-good-career",
        "q": "Is AI a good career choice, and which roles exist?",
        "audience": "Students & Learners",
        "updated": "December 2026",
        "modified": "2026-12-31",
        "minutes": 11,
        "short": "Yes, for people who enjoy problem-solving and keep learning, but it's more competitive at entry level than the headlines suggest. Demand and pay are strong: the US projects 35% growth for data scientists over the next decade, and jobs that ask for AI skills pay about 62% more on average. Most openings are mid-level or senior, though, and junior hiring in AI-exposed tech roles has slowed. The safest route is to combine AI skills with expertise in a field, or build a portfolio of real projects if you're going technical.",
        "body": [
            ("stats", [
                ("35%", "projected growth in US data scientist jobs, 2025–2035 (median pay $120,230)", "US Bureau of Labor Statistics"),
                ("10%", "projected growth for US software developers, 2025–2035 (median pay $135,980)", "US Bureau of Labor Statistics"),
                ("62%", "average pay premium for jobs that ask for AI skills", "PwC Global AI Jobs Barometer, 2026"),
                ("~20%", "fall in US computing-major enrolment since 2024", "Anthropic Economic Index, Dec 2026"),
            ]),
            ("note", "Last checked 21 December 2026. Pay figures are US medians from official data unless stated."),

            ("h", "The honest picture"),
            ("p", "AI careers are well paid and growing, but the market has changed shape. Companies want people who can ship working AI systems, and many expect experience. Anthropic's research found a 14% drop in the job-finding rate for 22–25 year-olds in AI-exposed occupations since 2022 (a barely significant result), with no drop for older workers. At the same time, enrolment in computing majors has fallen by almost 20% since 2024, so the graduates who do push through face less competition than before. The opportunity is real for people who build proof of skill early."),

            ("h", "Three kinds of AI career"),
            ("table", {
                "head": ["Path", "What you do", "Typical background"],
                "rows": [
                    ["Build AI", "Create AI systems: models, data pipelines, AI features and agents.", "Computer science, software engineering, maths, statistics"],
                    ["Run and govern AI", "Make AI products work for customers and safely: product, evaluation, risk, policy, operations.", "Product, business, law, compliance, operations, domain experts"],
                    ["Apply AI in a field", "Use AI to do a specialist job better: finance, health, marketing, law, education, design.", "Any field, plus strong AI user skills"],
                ],
            }),

            ("h", "AI roles in demand, and what they need"),
            ("table", {
                "head": ["Role", "What the job involves", "Key skills", "Coding?"],
                "rows": [
                    ["AI / LLM engineer", "Builds products on top of AI models: retrieval, agents, evaluation, cost control.", "Python, APIs, RAG, evaluation, cloud", "Yes"],
                    ["Machine learning engineer", "Trains, deploys and monitors models in production.", "Python, ML frameworks, MLOps, data engineering", "Yes"],
                    ["Data scientist", "Analyses data and builds predictive models to answer business questions.", "Statistics, Python or R, SQL, communication", "Yes"],
                    ["Data engineer", "Builds the data pipelines AI systems depend on.", "SQL, Python, cloud data platforms", "Yes"],
                    ["AI product manager", "Decides what AI features to build and measures whether they work.", "Product sense, evaluation, user research, basic AI literacy", "Helpful, not required"],
                    ["AI evaluation / quality specialist", "Tests AI outputs, builds test sets and catches failures before customers do.", "Domain expertise, attention to detail, data skills", "Some"],
                    ["AI governance and risk", "Sets policies, manages AI risk, privacy and regulation.", "Law, compliance, risk, security, policy", "No"],
                    ["Solutions / forward-deployed engineer", "Helps customers put AI into real workflows.", "Technical skills plus client communication", "Yes"],
                    ["AI trainer / prompt and content specialist", "Writes examples and instructions that shape AI behaviour in a domain.", "Writing, domain expertise", "No"],
                ],
            }),

            ("h", "What the pay looks like"),
            ("ul", [
                "Official US medians: data scientists $120,230 and software developers $135,980 (BLS, May 2025).",
                "Specialist AI engineering roles pay more than those medians: analyses of 2026 job postings put typical advertised base pay for AI engineers at around $190,000 to $260,000 in the US, mostly for senior roles at tech companies.",
                "Outside tech, the AI premium is about applying AI in your field: PwC finds jobs asking for AI skills pay about 62% more on average.",
            ]),
            ("note", "Posted pay ranges skew towards senior roles and big tech hubs. Entry-level and non-tech-hub salaries are much lower."),

            ("h", "How to get in: routes by starting point"),
            ("table", {
                "head": ["You are…", "A realistic route"],
                "rows": [
                    ["A student in CS, maths or engineering", "Learn Python, ML basics and how to build with AI APIs. Ship 2–3 projects that solve real problems, with evaluation. Aim for internships."],
                    ["A student in another field", "Become the AI expert in your field: law, health, finance, marketing. Learn AI tools deeply and do a project applying them to your subject."],
                    ["A software developer", "Learn retrieval (RAG), agents, evaluation and cost control. Build one production-quality AI feature. Our [AI Blueprints](/blueprints/) show how."],
                    ["A non-technical professional", "Move into AI product, evaluation, governance or AI-enabled roles in your field. Lead an AI project at your current job and measure the result."],
                    ["A career changer with no tech background", "Start with [learning AI with no coding](/answers/learn-ai-with-no-coding/), then pick a path: no-code automation, AI operations, or learning Python for technical roles."],
                ],
            }),

            ("h", "What makes candidates stand out in 2027"),
            ("ul", [
                "Shipped projects that real people use, not just tutorials or notebooks.",
                "Evaluation: showing how you measured whether your AI system works.",
                "Understanding cost, speed, security and privacy, not just accuracy.",
                "Clear writing about what you built, the trade-offs and what went wrong.",
                "Domain knowledge: AI plus finance, health, law or another field is rarer and more valuable than AI alone.",
            ]),
            ("p", "Our free [hands-on labs](/labs/) let you build real AI systems step by step, and the [Deep Dives](/thoughts/) cover production problems employers care about."),

            ("h", "Risks to weigh"),
            ("ul", [
                "Entry-level competition: many postings want experience, and junior hiring in AI-exposed tech roles has slowed.",
                "Fast change: tools and techniques change every few months, so you must keep learning.",
                "Hype cycles: some AI roles and startups won't last. Skills that transfer (software, data, evaluation, domain expertise) protect you.",
            ]),

            ("h", "Frequently asked questions"),
            ("faq", [
                ("Do I need a degree to work in AI?", "For research roles, usually an advanced degree. For AI engineering, product and operations roles, a strong portfolio and experience can matter more than the degree, though many employers still prefer one."),
                ("Is AI engineering still a good career if AI writes code?", "Yes, but the job is shifting from writing code to designing, evaluating and running AI systems. People who can make AI reliable, safe and affordable in production are in demand."),
                ("What is the best AI job for non-technical people?", "AI product management, AI evaluation, AI governance and risk, and AI-enabled roles in your own field. Each values judgment and domain knowledge over coding."),
                ("How much do AI jobs pay?", "In the US, the official median is $120,230 for data scientists and $135,980 for software developers. Advertised base pay for specialist AI engineers is often $190,000 to $260,000, mostly for senior roles."),
                ("Is it too late to start a career in AI?", "No. Demand is still growing, and falling enrolment in computing majors means less competition from new graduates. Start with fundamentals and real projects now."),
            ]),

            ("h", "Sources"),
            ("sources", [
                ("US Bureau of Labor Statistics: Data scientists (Occupational Outlook Handbook)", "https://www.bls.gov/ooh/math/data-scientists.htm"),
                ("US Bureau of Labor Statistics: Software developers (Occupational Outlook Handbook)", "https://www.bls.gov/ooh/computer-and-information-technology/software-developers.htm"),
                ("PwC: 2026 Global AI Jobs Barometer", "https://www.pwc.com/gx/en/news-room/press-releases/2026/pwc-2026-ai-jobs-barometer.html"),
                ("Anthropic: Economic Index report (December 2026)", "https://www.anthropic.com/research/economic-index-december-2026-report"),
                ("Anthropic: Labor market impacts of AI (March 2026)", "https://www.anthropic.com/research/labor-market-impacts"),
                ("AI Job Prep: AI engineer salary ranges from 1,383 job postings (2026)", "https://aijobprep.app/ai-engineer-salary"),
                ("World Economic Forum: Future of Jobs Report 2025", "https://www.weforum.org/press/2025/01/future-of-jobs-report-2025-78-million-new-job-opportunities-by-2030-but-urgent-upskilling-needed-to-prepare-workforces/"),
            ]),
        ],
        "related": ["ai-skills-employers-want", "learn-ai-with-no-coding", "will-ai-take-my-job", "use-ai-for-resume-and-job-search"],
    },
    {
        "slug": "ai-for-small-business",
        "q": "How can AI help my small business? Uses, costs and where to start",
        "audience": "Small Business",
        "updated": "December 2026",
        "modified": "2026-12-21",
        "minutes": 11,
        "short": "AI helps most with the work that eats an owner's week: marketing content, customer replies, admin, research and making sense of your numbers. Most small businesses already use a chatbot, but few have built AI into how the business actually runs. That's where the gains are. Start with one repeated task that costs hours each week, use a $20-a-month assistant or the AI already in your software, measure the time saved, then expand. Keep a person in charge of anything customers see.",
        "body": [
            ("stats", [
                ("66%", "of US small businesses use AI, up from 23% in 2023", "US Chamber of Commerce, 2026"),
                ("14%", "of small businesses using AI say it's fully built into their core operations", "Goldman Sachs small business survey, 2026"),
                ("~1 in 5", "US employer businesses used AI in a business function in early 2026", "US Census Bureau BTOS"),
                ("84%", "of small businesses using AI cite efficiency and productivity as the main benefit", "Goldman Sachs, 2026"),
            ]),
            ("note", "Last checked 21 December 2026. Survey figures differ because they ask different questions: \"anyone in the business uses a chatbot\" counts far more firms than \"AI is part of how we produce goods or services\"."),

            ("h", "The gap: everyone tries AI, few use it well"),
            ("p", "Surveys of small business owners find two-thirds to three-quarters using AI. But the US Census Bureau, which asks whether AI is used in a business function, found only about 17–20% of employer businesses doing so in the first half of 2026, and Goldman Sachs found just 14% of AI-using small businesses have built it into core operations. In practice, most owners use a chatbot now and then. The businesses getting real value have picked specific, repeated tasks and changed how they're done."),

            ("h", "Where small businesses actually use AI"),
            ("p", "The most common uses, from the US Chamber of Commerce's Q4 2026 Small Business Index:"),
            ("table", {
                "head": ["Use", "Share of small businesses", "Examples"],
                "rows": [
                    ["Social media and content", "34%", "Posts, product descriptions, newsletters, ad variations, blog drafts"],
                    ["Research and innovation", "29%", "Competitor research, new product ideas, market questions"],
                    ["Data analysis and reporting", "25%", "Sales summaries, spotting trends in spreadsheets, cash-flow questions"],
                    ["Administrative tasks", "24%", "Emails, scheduling, document drafting, meeting notes"],
                ],
            }),

            ("h", "AI by business function: what to try, and what it costs"),
            ("table", {
                "head": ["Function", "Good first uses", "Typical tools", "Typical cost"],
                "rows": [
                    ["Marketing", "Social posts, product descriptions, email campaigns, ad copy variations", "ChatGPT, Claude, Gemini; Canva; your email platform's AI", "$0–$20/user/month"],
                    ["Customer service", "Drafting replies, FAQs, a website chatbot for common questions", "Helpdesk AI (Intercom, Zendesk, Tidio)", "From about $1–$2 per resolved conversation, or plans from $33/month"],
                    ["Sales", "Personalised follow-ups, call summaries, proposal drafts", "Your CRM's AI, a general assistant", "$0–$20/user/month"],
                    ["Admin and operations", "Email triage, meeting notes, SOPs, scheduling", "Microsoft 365 Copilot or Gemini in Google Workspace", "Often included in your office plan"],
                    ["Finance", "Categorising expenses, explaining reports, cash-flow questions", "Your accounting software's AI, a general assistant", "Usually included"],
                    ["Hiring and HR", "Job ads, interview questions, onboarding guides, policies", "General assistant", "$0–$20/month"],
                ],
            }),

            ("h", "What it costs to get started"),
            ("ul", [
                "Free: the free plans of ChatGPT, Claude, Gemini and Copilot are enough to test most ideas.",
                "About $20 per person per month: a paid assistant with more usage, file analysis and research. See [which assistant to choose](/answers/which-ai-assistant-should-i-use/).",
                "Your existing software: Microsoft 365, Google Workspace, accounting, CRM and helpdesk tools increasingly include AI. Check what you already pay for first.",
                "Customer-facing AI: chatbots usually charge per resolved conversation, so costs grow with use. See [should you use an AI chatbot](/answers/ai-chatbot-for-small-business/).",
            ]),

            ("h", "A 90-day plan to get real value"),
            ("steps", [
                ("Weeks 1–2: List your time sinks.", "Write down the tasks that take the most hours each week, who does them and how often. Pick the one that is repeated, text-based and low-risk."),
                ("Weeks 3–4: Try it with a general assistant.", "Build a saved prompt or project for that task with examples of good output. Use it every time the task comes up."),
                ("Month 2: Measure and standardise.", "Track time before and after, and quality (errors, customer responses). Write a one-page how-to so anyone on the team can use it."),
                ("Month 3: Connect and expand.", "If it works, connect it to your tools (email, CRM, spreadsheets) and pick the next task. Our guide on [what to automate first](/answers/what-to-automate-first-small-business/) helps you choose."),
            ]),

            ("h", "Lessons from businesses that went too far"),
            ("ul", [
                "Klarna said in 2024 that its AI assistant did the work of 700 customer service agents, then in 2025 began hiring humans again after its CEO said the cost focus had led to \"lower quality\".",
                "Air Canada was ordered to honour a refund policy its website chatbot made up. The tribunal rejected the argument that the chatbot was responsible for its own words.",
                "The lesson: AI is great at drafts and first answers, but your business is responsible for what it says. Keep a person in charge of decisions, promises and anything sensitive.",
            ]),

            ("h", "Rules to keep you safe"),
            ("ul", [
                "Don't paste customer, employee or financial data into personal AI accounts; use business plans with training turned off.",
                "Check facts, prices and promises before anything AI-written reaches a customer.",
                "Tell customers when they're talking to AI, and always offer a way to reach a person.",
                "Write a one-page AI policy for your team: approved tools, what data is off-limits, and who checks what. See [using AI at work safely](/answers/use-ai-at-work-safely/).",
            ]),

            ("h", "Frequently asked questions"),
            ("faq", [
                ("What is the best AI tool for a small business?", "Start with the AI in software you already pay for (Microsoft 365, Google Workspace, your accounting or CRM tool) plus one general assistant at about $20 a month. Add specialist tools only for a specific job, like a helpdesk chatbot."),
                ("How much does AI cost for a small business?", "You can start free. Most small businesses spend about $20 per person per month on a general assistant. Customer-facing chatbots usually charge per resolved conversation, roughly $1 to $2 each."),
                ("Will AI replace my staff?", "For most small businesses, AI takes over parts of jobs (drafting, admin, first replies) rather than whole roles. The bigger win is letting your team spend more time on customers and growth."),
                ("What should I use AI for first?", "A task that is repeated often, mostly text, takes real time and is low-risk if a draft is imperfect, such as social posts, product descriptions, email replies or meeting notes."),
                ("Is my business data safe in AI tools?", "On business plans with training turned off and good access controls, generally yes. On personal free accounts, assume chats may be stored and used for training. Keep sensitive data out of them."),
            ]),

            ("h", "Sources"),
            ("sources", [
                ("US Chamber of Commerce: Empowering Small Business, the impact of technology (2026)", "https://www.uschamber.com/assets/documents/Empowering-Small-Business-The-Impact-of-Technology-on-U.S.-Small-Business-Small-Business-Report-2026.pdf"),
                ("US Chamber of Commerce & Justworks: Small Business Index Q4 2026", "https://www.uschamber.com/small-business/small-business-index-q4-2026/executive-summary"),
                ("Goldman Sachs: Small businesses embrace AI, but need training and support (2026)", "https://www.goldmansachs.com/pressroom/press-releases/2026/small-businesses-embrace-ai-but-need-training-and-support-to-fully-harness-it"),
                ("US Census Bureau: Large firms biggest AI users (May 2026)", "https://www.census.gov/library/stories/2026/05/ai-use-businesses.html"),
                ("Klarna: AI assistant handles two-thirds of customer service chats (February 2024)", "https://www.klarna.com/international/press/klarna-ai-assistant-handles-two-thirds-of-customer-service-chats-in-its-first-month/"),
                ("Fortune: Klarna brings back humans after AI push (May 2025)", "https://fortune.com/2025/05/09/klarna-ai-humans-return-on-investment"),
            ]),
        ],
        "related": ["what-to-automate-first-small-business", "ai-chatbot-for-small-business", "which-ai-assistant-should-i-use", "use-ai-at-work-safely"],
    },
    {
        "slug": "what-to-automate-first-small-business",
        "q": "What should a small business automate with AI first?",
        "audience": "Small Business",
        "updated": "December 2026",
        "modified": "2026-12-21",
        "minutes": 9,
        "short": "Automate the task that is repeated most, follows a pattern, costs the most hours, and does little harm if a draft is imperfect. For most small businesses that's one of: answering common customer questions, writing marketing content, email and admin, meeting notes, or turning spreadsheets into reports. Score your candidates, start with one, keep a person reviewing the output, and measure hours saved before moving on. Leave pricing, refunds, legal, hiring decisions and anything sensitive to people.",
        "body": [
            ("stats", [
                ("34%", "of small businesses use AI for social media and content, the top use", "US Chamber of Commerce Small Business Index, Q4 2026"),
                ("24%", "use it for administrative tasks", "US Chamber of Commerce Small Business Index, Q4 2026"),
                ("14%", "of AI-using small businesses have it fully built into core operations", "Goldman Sachs, 2026"),
                ("$0.99", "per resolved conversation for a leading AI customer-service agent", "Intercom pricing, Dec 2026"),
            ]),

            ("h", "The scoring method: pick your first task in 15 minutes"),
            ("p", "List 10 tasks your business does every week. Score each from 1 to 5 on these four questions, then add the scores. The highest total is your first automation."),
            ("table", {
                "head": ["Question", "Score 5 when…", "Score 1 when…"],
                "rows": [
                    ["How often does it happen?", "Many times a day", "A few times a year"],
                    ["How much time does it take each week?", "Several hours across the team", "Minutes"],
                    ["How predictable is it?", "Same pattern every time, mostly text", "Every case is different and needs judgment"],
                    ["How safe is an imperfect first draft?", "A person checks it before it matters", "Errors cost money, customers or legal trouble"],
                ],
            }),

            ("h", "The usual winners for small businesses"),
            ("table", {
                "head": ["Task", "What to automate", "Keep human"],
                "rows": [
                    ["Customer FAQs", "Instant answers to hours, delivery, booking and common product questions from your own documents", "Complaints, refunds, exceptions, anything emotional"],
                    ["Marketing content", "First drafts of social posts, product descriptions, newsletters and ad variations", "Final edit, brand voice, claims about price or results"],
                    ["Email and admin", "Sorting the inbox, drafting replies, follow-ups and reminders", "Sending anything important without a read"],
                    ["Meeting notes", "Transcripts, summaries and action lists", "Decisions and who owns them"],
                    ["Reporting", "Weekly sales or operations summaries from spreadsheets, with charts", "Checking the numbers against the source"],
                    ["Documents", "Quotes, proposals, SOPs and job ads from templates", "Prices, terms and legal wording"],
                    ["Bookkeeping prep", "Categorising transactions and flagging unusual ones", "Final books and tax decisions"],
                ],
            }),

            ("h", "Work out the return before you start"),
            ("p", "A simple formula: hours saved per week × hourly cost × 52, minus the tool cost per year."),
            ("p", "Example: a shop owner spends 5 hours a week answering the same customer emails. An AI drafting setup cuts that to 2 hours. At $30 an hour, that's 3 × $30 × 52 = $4,680 a year saved, against about $240 a year for a paid assistant: roughly a 19× return, before counting faster replies."),
            ("note", "Measure honestly: include the time spent checking and fixing AI output. If checking takes as long as doing the task, it's not a good candidate yet."),

            ("h", "How to roll it out, step by step"),
            ("steps", [
                ("Write down how the task is done today.", "Steps, examples of good output, common exceptions and rules. This becomes the AI's instructions."),
                ("Start manual, with a saved prompt.", "Use a general assistant and a project or saved instructions. Run every instance of the task through it for two weeks."),
                ("Measure.", "Time per task, edits needed and any errors, before and after."),
                ("Connect it.", "Once it's reliable, use no-code tools (Zapier, Make, Power Automate) or your software's built-in AI so it runs automatically, still with a person reviewing."),
                ("Reduce checking gradually.", "Move from checking everything to spot-checks only after weeks of consistently good results, and never for high-risk output."),
            ]),

            ("h", "Don't automate these first"),
            ("ul", [
                "Pricing, refunds and anything that commits your business. Air Canada had to honour a refund policy its chatbot invented.",
                "Legal, tax and medical advice to customers.",
                "Hiring and firing decisions.",
                "Messages to upset customers.",
                "Anything involving sensitive personal data, until you have a business-grade tool and a clear policy.",
            ]),

            ("h", "Frequently asked questions"),
            ("faq", [
                ("What is the easiest thing to automate with AI?", "Drafting repeated text: social posts, product descriptions, email replies and meeting summaries. These are frequent, follow patterns and are easy for a person to check."),
                ("Do I need a developer to automate with AI?", "No. Start with a general AI assistant and saved prompts, then use no-code tools or the AI built into your existing software. Bring in a developer only for custom integrations."),
                ("How do I know if an automation is working?", "Track time per task, the number of edits needed and errors, before and after. If quality holds and time drops for a month, it's working."),
                ("Should I automate customer service first?", "Only the predictable part: common questions answered from your own information, with an easy handoff to a person. See [should you use an AI chatbot](/answers/ai-chatbot-for-small-business/)."),
            ]),

            ("h", "Sources"),
            ("sources", [
                ("US Chamber of Commerce & Justworks: Small Business Index Q4 2026", "https://www.uschamber.com/small-business/small-business-index-q4-2026/executive-summary"),
                ("Goldman Sachs: Small businesses embrace AI (2026)", "https://www.goldmansachs.com/pressroom/press-releases/2026/small-businesses-embrace-ai-but-need-training-and-support-to-fully-harness-it"),
                ("Intercom: Pricing (Fin AI agent)", "https://www.intercom.com/pricing"),
                ("Fortune: Klarna and Air Canada on AI in customer service (May 2025)", "https://fortune.com/2025/05/09/klarna-ai-humans-return-on-investment"),
            ]),
        ],
        "related": ["ai-for-small-business", "ai-chatbot-for-small-business", "use-ai-at-work-safely"],
    },
    {
        "slug": "ai-chatbot-for-small-business",
        "q": "Should my small business use an AI chatbot for customer service?",
        "audience": "Small Business",
        "updated": "December 2026",
        "modified": "2026-12-21",
        "minutes": 10,
        "short": "Yes, if you get many repeated questions and the chatbot answers only from your own up-to-date information, with an easy way to reach a person. No, if most of your enquiries are complex, emotional or high-value. Modern AI chatbots cost roughly $1 to $2 per conversation they resolve, so they pay off with volume. Your business is legally responsible for what the bot says: Air Canada had to honour a refund policy its chatbot invented.",
        "body": [
            ("stats", [
                ("2.3M", "conversations handled by Klarna's AI assistant in its first month, two-thirds of its chats", "Klarna, 2024"),
                ("2 min", "average resolution time with Klarna's AI vs 11 minutes before", "Klarna, 2024"),
                ("2025", "the year Klarna started hiring humans again, citing \"lower quality\"", "Fortune, 2025"),
                ("$0.99–$2", "typical price per AI-resolved conversation", "Intercom & Zendesk pricing, Dec 2026"),
            ]),
            ("note", "Prices checked 21 December 2026 on each vendor's pricing page."),

            ("h", "Is a chatbot right for you? A quick test"),
            ("table", {
                "head": ["Good fit", "Poor fit"],
                "rows": [
                    ["Lots of repeated questions: hours, delivery, bookings, returns, how-to", "Few enquiries, each one different"],
                    ["Answers already exist in your website, FAQs or policies", "Answers depend on judgment or negotiation"],
                    ["Customers want quick answers outside business hours", "Customers expect a personal relationship"],
                    ["Low cost of a wrong answer, with a person checking edge cases", "Mistakes could cost money, safety or legal trouble"],
                ],
            }),
            ("p", "Rule of thumb: if more than half your enquiries are the same 20 questions, a chatbot can probably handle them."),

            ("h", "What it costs"),
            ("table", {
                "head": ["Tool", "Pricing (Dec 2026)", "Notes"],
                "rows": [
                    ["Intercom Fin", "$0.99 per resolved conversation (outcome), plus helpdesk seats from $29/seat/month, or standalone with a monthly minimum", "You pay nothing if Fin can't answer"],
                    ["Zendesk AI agents", "$1.50 per automated resolution (committed) or $2.00 pay-as-you-go; Suite Team from $55/agent/month includes 5 per agent", "Part of a full helpdesk"],
                    ["Tidio (Lyro AI)", "Starter $33/month for 50 AI and human conversations; Growth from $63/month", "Simple setup for small websites"],
                ],
            }),
            ("p", "Example: 600 chats a month, with the bot resolving 60% (360 chats) at $0.99 each, costs about $356 a month. If each of those chats took a person 6 minutes, that's 36 hours of work, roughly $1,000 at $28 an hour."),
            ("note", "Resolution rates vary widely. Start with your own data: count how many enquiries are truly repetitive before trusting a vendor's average."),

            ("h", "What the big cases teach"),
            ("ul", [
                "Klarna's AI assistant handled 2.3 million conversations in its first month, cut resolution time from 11 to 2 minutes and reported customer satisfaction on par with human agents. A year later its CEO said focusing on cost had led to \"lower quality\", and the company began hiring human agents again, promising customers \"there will be always a human if you want\".",
                "In Moffatt v. Air Canada (2024), a chatbot told a customer he could claim a bereavement refund after travel. The policy didn't exist. The tribunal ruled Air Canada was responsible for its chatbot and had to pay.",
                "The lesson: chatbots work well for volume, but customers must be able to reach a person, and the bot must answer only from information you've approved.",
            ]),

            ("h", "How to set one up safely"),
            ("steps", [
                ("Collect your real questions.", "Export 3 months of emails and chats and group them. The top 20 questions are your starting scope."),
                ("Write the answers down.", "Turn them into clear FAQ pages and policies. The bot should answer only from these, not from general knowledge."),
                ("Set limits.", "Tell the bot what it must never do: promise refunds, change prices, give legal or medical advice, or guess."),
                ("Make handoff easy.", "One click or one word to reach a person, with the conversation passed along so the customer doesn't repeat themselves."),
                ("Say it's AI.", "Tell customers they're talking to an AI assistant, and how to reach a human."),
                ("Test before launch.", "Run 50 real past questions through it, including awkward ones, and fix wrong answers."),
                ("Review weekly.", "Read a sample of conversations, check unanswered questions and update your content."),
            ]),

            ("h", "Metrics to track"),
            ("table", {
                "head": ["Metric", "What it tells you"],
                "rows": [
                    ["Resolution rate", "Share of conversations solved without a person"],
                    ["Handoff rate and reasons", "Where the bot struggles, and which content to add"],
                    ["Customer satisfaction (CSAT)", "Whether customers are happy with bot answers"],
                    ["Wrong-answer rate", "From weekly reviews: the number that protects you from Air Canada-style problems"],
                    ["Cost per resolution", "Whether it's still cheaper than the alternative"],
                ],
            }),

            ("h", "Privacy and the law"),
            ("ul", [
                "Don't let the bot collect more personal data than it needs, and update your privacy notice to cover it.",
                "Check where the vendor stores data and whether it trains on your conversations.",
                "Some places require you to tell people when they're talking to a bot; being upfront is good practice everywhere.",
            ]),

            ("h", "Frequently asked questions"),
            ("faq", [
                ("How much does an AI chatbot cost for a small business?", "Typically $1 to $2 per conversation the AI resolves, or plans from about $33 a month for simple website chatbots. Costs grow with volume, so estimate from your real enquiry numbers."),
                ("Can an AI chatbot replace my customer service staff?", "It can take over repetitive questions, but customers still need a person for complaints, exceptions and complex issues. Klarna went heavily AI-first, then started hiring humans again."),
                ("Am I responsible for what my chatbot says?", "Yes. In Moffatt v. Air Canada, a tribunal ruled the airline was responsible for its chatbot's wrong information and had to pay the refund it promised."),
                ("How do I stop a chatbot making things up?", "Make it answer only from your approved content, tell it to say \"I don't know\" and hand off when unsure, test it on real questions and review conversations every week."),
                ("Should I tell customers they're talking to AI?", "Yes. It builds trust, is required in some places, and makes it natural to offer a human when needed."),
            ]),

            ("h", "Sources"),
            ("sources", [
                ("Klarna: AI assistant handles two-thirds of customer service chats in its first month (February 2024)", "https://www.klarna.com/international/press/klarna-ai-assistant-handles-two-thirds-of-customer-service-chats-in-its-first-month/"),
                ("Fortune: Klarna brings back humans after AI push (May 2025)", "https://fortune.com/2025/05/09/klarna-ai-humans-return-on-investment"),
                ("Pinsent Masons: Air Canada chatbot case highlights AI liability risks", "https://www.pinsentmasons.com/en-gb/out-law/news/air-canada-chatbot-case-highlights-ai-liability-risks"),
                ("Intercom: Pricing", "https://www.intercom.com/pricing"),
                ("Zendesk: Pricing", "https://www.zendesk.com/pricing/"),
                ("Tidio: Pricing", "https://www.tidio.com/pricing/"),
            ]),
        ],
        "related": ["ai-for-small-business", "what-to-automate-first-small-business", "can-i-trust-ai-answers"],
    },
    {
        "slug": "which-ai-assistant-should-i-use",
        "q": "ChatGPT, Claude, Gemini or Copilot: which AI assistant should you use in 2027?",
        "audience": "For Everyone",
        "updated": "December 2026",
        "modified": "2026-12-20",
        "minutes": 14,
        "short": "For everyday questions and writing, the free tiers of all four are good enough, and the quality gap at the top is smaller than the marketing suggests. Pay only for the specific thing you need: Gemini (Google AI Pro) if you live in Gmail and Google Docs, Microsoft 365 if you live in Word and Excel, Claude or Gemini for very long documents, and ChatGPT or Claude for coding. At the $20 level, Claude Pro billed yearly ($200) and Microsoft 365 Premium ($199.99 a year) are the cheapest over 12 months.",
        "body": [
            ("stats", [
                ("49%", "of US adults now use an AI chatbot, up from 23% in 2023", "Pew Research Center, 2026"),
                ("44% · 24% · 17% · 6%", "of US adults use ChatGPT, Gemini, Copilot and Claude", "Pew Research Center, 2026"),
                ("57%", "how often the #1 model on the blind-test leaderboard beats #10, head to head", "Our calculation from Arena scores, Dec 2026"),
                ("~73%", "of ChatGPT messages are not about work", "NBER, How People Use ChatGPT"),
            ]),
            ("note", "Last checked 20 December 2026 against each company's own pricing and help pages. Plans, prices and models change every few weeks; we re-check this page every month."),

            ("h", "The short version: pick by what you actually do"),
            ("table", {
                "head": ["If you mostly…", "Start with", "Why"],
                "rows": [
                    ["Ask questions, write emails, plan things", "Any free tier", "These are about 80% of what people use AI for, and every free tier handles them well."],
                    ["Work in Gmail, Google Docs and Sheets", "Gemini (Google AI Pro, $19.99/mo)", "Gemini inside Docs, Sheets, Drive and Slides, plus 5 TB of storage in the same price."],
                    ["Work in Word, Excel, Outlook", "Microsoft 365 Personal ($9.99/mo) or Premium ($19.99/mo)", "Copilot is built into the desktop Office apps. If you already pay for Microsoft 365, you may already have it."],
                    ["Read long documents: contracts, reports, books", "Claude or Gemini", "Both list a context window of up to 1 million tokens. ChatGPT Plus is 54K tokens in standard mode and about 320 pages in reasoning mode."],
                    ["Write or fix code", "ChatGPT Plus (Codex) or Claude Pro (Claude Code)", "Both include a coding agent at $20. GPT-6.3 Astra leads the web-development leaderboard; Claude Opus 5.5 is second."],
                    ["Make images", "ChatGPT", "OpenAI's image model is #1 on the text-to-image leaderboard."],
                    ["Make video", "Gemini (Google AI Pro or Ultra)", "Video generation (Flow) is part of Google's paid plans; the others don't list it."],
                    ["Spend as little as possible", "Gemini AI Plus ($4.99) or ChatGPT Go ($8)", "The cheapest paid steps up from free. ChatGPT Go may show ads."],
                ],
            }),

            ("h", "Plans and prices, December 2026 (US)"),
            ("p", "Every company now sells the same ladder: free, a cheap tier, a $20 tier, and $100 to $500 tiers for heavy users. The names differ, so here they are side by side."),
            ("table", {
                "head": ["Tier", "ChatGPT", "Claude", "Gemini", "Microsoft Copilot"],
                "rows": [
                    ["Free", "$0, unlimited text chats with GPT-6, limited uploads, images, voice and deep research", "$0, Sonnet and Haiku models, up to 5 projects, no Claude Code or Research", "$0, limited usage, 15 GB storage", "$0 Copilot app, limited usage"],
                    ["Budget", "Go: $8/mo, more messages, uploads and images. May show ads", "None", "AI Plus: $4.99/mo, 2x free usage, 400 GB storage, Gemini in Gmail", "Microsoft 365 Personal: $9.99/mo or $99.99/yr, Copilot in Word, Excel, PowerPoint, Outlook, 1 TB storage"],
                    ["$20 tier", "Plus: $20/mo, GPT-6.3 reasoning models, Codex, agent actions, deep research", "Pro: $20/mo or $17/mo billed yearly ($200), adds Opus, Claude Code, Research", "AI Pro: $19.99/mo, Gemini 4 Neon, 4x free usage, Gemini in Docs and Sheets, 5 TB storage", "Microsoft 365 Premium: $19.99/mo or $199.99/yr, \"extensive\" Copilot use and agent features"],
                    ["Heavy use", "Pro: $100, $200 or $500/mo, up to $500/mo in API credits", "Max: $100/mo (5x Pro). Ultra: $200/mo (10x Pro weekly, no 5-hour limit)", "AI Ultra: $99.99/mo (5x Pro) or $199.99/mo (20x Pro), Gemini 4 Carbon", "None for consumers"],
                ],
            }),

            ("h", "What a year at the $20 level really costs"),
            ("table", {
                "head": ["Plan", "12 months", "What's bundled in"],
                "rows": [
                    ["Claude Pro (yearly)", "$200", "AI only"],
                    ["Microsoft 365 Premium (yearly)", "$199.99 ($139.99 first-year offer)", "Office desktop apps and OneDrive storage"],
                    ["Google AI Pro (monthly)", "$239.88", "5 TB of Google storage across Drive, Gmail and Photos"],
                    ["ChatGPT Plus (monthly only)", "$240", "AI only. OpenAI offers no yearly plan for Go, Plus or Pro"],
                ],
            }),
            ("p", "The bundle matters more than the sticker price. If you already pay Google for storage or Microsoft for Office, the AI part of those plans costs you much less than $20, and you may already have it."),
            ("note", "Watch the first-year offers: Microsoft's lower prices for the first month or year renew at the full price unless you cancel."),

            ("h", "Which model you actually get on each plan"),
            ("p", "The model behind the app decides most of the quality. The best models are usually reserved for paid plans:"),
            ("table", {
                "head": ["Assistant", "Free", "$20 tier", "Top tier"],
                "rows": [
                    ["ChatGPT", "GPT-6", "GPT-6.3 reasoning models", "OpenAI's most capable Pro model"],
                    ["Claude", "Sonnet and Haiku", "Adds Opus; Fable only through paid usage credits", "Fable included (up to half the weekly limit)"],
                    ["Gemini", "Not named", "Gemini 4 Neon (AI Plus gets Gemini 4 Hydrogen)", "Gemini 4 Carbon"],
                    ["Copilot", "Not named", "Not named", "Not named"],
                ],
            }),

            ("h", "How much it can read at once"),
            ("p", "The context window is how much text the assistant can hold in mind at once: your files, the conversation and its answer. A rough guide is 1,000 tokens to 750 words, or about 1.5 pages. When you go past it, the assistant quietly forgets the start or refuses the file."),
            ("table", {
                "head": ["Plan", "Context window", "Roughly"],
                "rows": [
                    ["ChatGPT Free (standard mode)", "27K tokens", "About 40 pages"],
                    ["ChatGPT Go and Plus (standard mode)", "54K tokens", "About 80 pages"],
                    ["ChatGPT Go and Plus (reasoning mode)", "256K tokens", "About 320 pages of input, per OpenAI"],
                    ["ChatGPT Pro", "128K standard, 400K reasoning", "About 680 pages of input in reasoning mode, per OpenAI"],
                    ["Claude, all plans", "Up to 1M tokens, varies by model", "A long book or a large contract pack"],
                    ["Gemini, paid plans", "1M tokens", "A long book or a large contract pack"],
                ],
            }),
            ("p", "This is the single biggest practical difference for students, lawyers, analysts and anyone working with long reports. A 150-page thesis fits easily in Claude or Gemini, but not in ChatGPT's standard mode."),

            ("h", "Which is smartest? What the blind tests say"),
            ("p", "The Arena leaderboard (formerly LMArena) shows people two anonymous answers to the same question and asks which is better. After about 9.5 million votes, the text ranking on 17 December 2026 was:"),
            ("table", {
                "head": ["Rank", "Model", "Company", "Score"],
                "rows": [
                    ["1", "GPT-6.3 Astra (Max)", "OpenAI", "1,550"],
                    ["2", "Gemini 4 Carbon (High)", "Google", "1,527"],
                    ["3", "Gemini 4 Argon (High)", "Google", "1,523"],
                    ["4", "Gemini 4 Neon (xHigh)", "Google", "1,514"],
                    ["5", "Muse Wonder (Max)", "Meta", "1,513"],
                    ["6", "Claude Fable 5.2 (Max)", "Anthropic", "1,507"],
                    ["8", "Claude Opus 5.5 (High)", "Anthropic", "1,504"],
                ],
            }),
            ("p", "What these numbers mean in practice: a 49-point gap, like the one between #1 and #10, means the higher model wins about 57% of head-to-head comparisons. Between #1 and #2 it's about 53%. All the top models are very close, and on your own tasks the ranking can easily flip."),
            ("p", "The task-specific boards show bigger gaps. On web development, GPT-6.3 Astra (1,942) leads Claude Opus 5.5 (1,819): a 123-point gap means winning about two head-to-heads in three. The full task-by-task picture is below."),
            ("note", "Two catches. Leaderboard scores are for the top setting (\"Max\" or \"High\"), which often needs the most expensive plan; free tiers run smaller models. And popularity is not quality: Claude is used by only 6% of US adults, but Anthropic has 6 of the top 12 text models."),

            ("h", "Task by task: which one fits, and the evidence"),
            ("p", "Here is the detail behind the picks, task by task. Rankings come from Arena's category leaderboards (December 2026); features and limits come from each company's help pages."),
            ("table", {
                "head": ["Task", "Best fit", "The evidence", "Watch out for"],
                "rows": [
                    ["Understanding images: photos, screenshots, charts, handwriting", "Claude", "Anthropic models hold all top 5 places on the vision leaderboard; Claude Fable 5 is #1.", "The very top models (Fable) need Max or paid usage credits. ChatGPT warns it may not reliably read exact values from image-based tables or scans."],
                    ["Hard reasoning and maths", "ChatGPT", "GPT-6.3 Astra is #1 for maths (58 points clear, so it wins about 58% of head-to-heads) and #1 for hard prompts.", "Those scores are for its top setting; the $20 plan gets GPT-6.3 reasoning with limits, the full power is on Pro."],
                    ["Research reports with citations", "ChatGPT for control, Gemini for Google data", "ChatGPT shows a research plan you can edit, can stick to sites you choose, and exports to Word or PDF. Gemini can browse up to hundreds of websites plus your Gmail, Drive and Chat.", "Claude's Research is paid plans only. Copilot's Researcher needs Microsoft 365 Premium. All of them eat usage limits fast."],
                    ["Analysing spreadsheets and CSV files", "ChatGPT or Claude for files, Copilot for Excel", "ChatGPT runs Python on uploads up to about 50 MB with interactive charts. Claude runs code on every plan, including Free (30 MB per file) and returns real .xlsx files. Copilot works inside Excel with charts and PivotTables.", "ChatGPT Free allows 3 uploads a day. Copilot in Excel needs the file saved to OneDrive. Always check the numbers against the source."],
                    ["Making presentations", "Copilot if you use PowerPoint; Claude for a ready .pptx", "Copilot builds decks inside PowerPoint from a prompt. Claude creates PowerPoint, Word, Excel and PDF files, and Google Slides through its Google connector. Gemini works inside Google Slides on AI Pro.", "Claude can't add charts to Google Slides. OpenAI's help pages we checked don't document a slide builder."],
                    ["Writing and creative work", "Any of the top three", "Gemini 4 Carbon is #1 for creative writing, GPT-6.3 Astra #2, Claude Fable 5.2 and Opus 5.5 #4 and #5, all within 30 points.", "Too close to call on rankings: judge by voice on your own drafts."],
                    ["Long, detailed questions and documents", "Gemini or Claude", "Gemini 4 Carbon is #1 for longer queries, and both list up to 1M tokens of context.", "ChatGPT's standard mode holds far less (27K–54K tokens)."],
                    ["Long back-and-forth conversations", "ChatGPT", "GPT-6.3 Astra is #1 for multi-turn chats, 30 points ahead.", "Long chats still drift: start a fresh chat with a summary when one gets long."],
                    ["Coding", "ChatGPT or Claude", "GPT-6.3 Astra is #1 for coding and for web development. Claude takes #2, #3 and #5 for web development.", "Daily coding burns through $20 limits; that's who the $100+ plans are for."],
                    ["Making and editing images", "ChatGPT", "OpenAI's image models are #1 to #3 for both creating and editing images. Google's Nano Banana 3 is #5 for editing.", "Free tiers limit image creation."],
                    ["Making video", "Gemini", "Google's Gemini Omni 1.2 Flash is #2 for text-to-video and image-to-video. #1 is Meta's Muse Video 2.", "Google lists video generation on its paid plans (AI Plus gets limited access); Pro and Ultra add the Flow video tool."],
                    ["Email, calendar and files", "The one that matches your account", "Gemini works in Gmail (from AI Plus), Copilot in Outlook and OneDrive, and Claude connects to Gmail, Calendar and Drive on every plan.", "Claude asks before sending email or changing files unless you turn that off. Copilot's AI is for the subscription owner only, not family members."],
                ],
            }),

            ("h", "Five real scenarios"),
            ("steps", [
                ("A manager turning a sales CSV into a quarterly review deck.", "Analyse the file in ChatGPT or Claude and ask for the charts, then build the deck with Copilot in PowerPoint if your company runs on Microsoft 365, or ask Claude for a .pptx. Check every number against the CSV before it goes on a slide."),
                ("A student with 300 pages of readings before an exam.", "Use Gemini or Claude, which can hold all of it at once, and ask for a summary by topic, practice questions and the points where the authors disagree. ChatGPT's standard mode can't hold that much in one go."),
                ("A small business owner with a shoebox of receipts and invoices.", "Photograph them and use Claude, which leads on reading images, to pull the amounts into a spreadsheet. Spot-check totals; every assistant can misread a blurry number."),
                ("A job seeker preparing for an interview at a specific company.", "Run a deep research report (ChatGPT lets you edit the plan first) on the company's products, news and challenges, then practise answers in a normal chat. The free tiers are enough for the practice."),
                ("A consultant or analyst working from client documents in Google Drive.", "Use Gemini, whose deep research can read your Drive and Gmail alongside the web, or Claude with its Google connector. Use a business plan for client data, since personal plans can train on your chats."),
            ]),

            ("h", "Privacy: who trains on your chats by default"),
            ("p", "All four can use personal-plan conversations to improve their models unless you change a setting. Business plans are different."),
            ("table", {
                "head": ["Assistant", "Trains on personal chats?", "How to turn it off", "How long chats are kept", "Private mode"],
                "rows": [
                    ["ChatGPT", "Yes, by default on Free, Plus and Pro", "Settings → Data controls → turn off \"Improve the model for everyone\"", "Until you delete them", "Temporary chat: not used for training, kept up to 30 days"],
                    ["Claude", "Yes, unless you opt out (all personal plans)", "Settings → Privacy → turn off \"Model Improvement\"", "See Anthropic's retention page", "Incognito chat: never used for training"],
                    ["Gemini", "Depends on your Gemini history settings", "Gemini Apps activity (myactivity.google.com/product/gemini)", "18 months by default (change to 3, 36 months or forever)", "Temporary chat: not used for training, kept about 2 months"],
                    ["Copilot", "Yes, when signed in with a personal Microsoft account", "Copilot privacy settings → opt out of model training", "18 months by default", "Not signed in: not used for training"],
                ],
            }),
            ("ul", [
                "Business plans don't train on your data by default: ChatGPT Business, Enterprise and Edu, and Microsoft 365 Copilot with a work account.",
                "Turning off training doesn't delete anything. Delete chats separately.",
                "With Gemini, chats picked for human review are kept for up to three years, even if you delete your history.",
            ]),
            ("p", "If you use AI for work, read our guide to [using AI at work safely](/answers/use-ai-at-work-safely/) before pasting in anything confidential."),

            ("h", "What people actually use AI for"),
            ("p", "The best research on real usage comes from studies of millions of conversations:"),
            ("ul", [
                "About 73% of ChatGPT messages are personal, not work (June 2025, up from 53% a year earlier).",
                "Practical guidance, looking up information and writing make up nearly 80% of conversations.",
                "Writing is about 40% of work messages, and two-thirds of that is improving text the person already wrote, not writing from scratch.",
                "Coding is a small share of ChatGPT use. On Claude it is much larger, though even in Claude Code, sessions about software fell from 56% to 45% between May and October 2026 as people used it for documents, reports and analysis.",
            ]),
            ("p", "So for most people the choice matters less than they think. The differences show up at the edges: long documents, heavy coding, images and video, and how well it fits the apps you use every day."),

            ("h", "Usage limits: what \"limited\" means"),
            ("ul", [
                "Claude and Gemini both use a 5-hour window plus a weekly cap. Hit the 5-hour limit and you wait; hit the weekly one and you wait until it resets.",
                "Claude Max gives 5x Pro usage; Ultra gives 10x Pro per week with no 5-hour limit.",
                "Google AI Ultra gives 5x or 20x AI Pro usage.",
                "ChatGPT Pro is \"unlimited subject to abuse guardrails\", in three tiers from $100 to $500.",
                "Claude and Google both let you buy extra usage instead of upgrading.",
                "None of them publish exact message counts, so the only real test is your own week of use.",
            ]),

            ("h", "Our picks by person"),
            ("table", {
                "head": ["You are…", "Our pick", "Why"],
                "rows": [
                    ["A student", "Free Gemini or Claude, then Gemini AI Plus ($4.99) if you need more", "Long context for readings and notes, and the cheapest paid step. Use AI to learn, not to cheat."],
                    ["A job seeker", "Any free tier", "Resumes, cover letters and interview practice are well within free limits."],
                    ["A writer or marketer", "Claude Pro or ChatGPT Plus", "Strong writing and long drafts; ChatGPT adds image generation."],
                    ["A developer", "ChatGPT Plus or Claude Pro; Max or Pro tiers ($100+) if you code daily", "Both include a coding agent; heavy daily use hits the $20 limits quickly."],
                    ["A researcher or analyst", "Claude or Gemini", "Up to 1M tokens of context for long reports, plus deep research tools."],
                    ["A small business on Google Workspace", "Google AI Pro, or Gemini through Workspace", "AI inside Gmail and Docs, where the work already happens."],
                    ["A small business on Microsoft 365", "Microsoft 365 Copilot", "AI in Outlook, Word and Excel, with work-account data protection."],
                ],
            }),

            ("h", "Test before you pay: a one-week scorecard"),
            ("steps", [
                ("Pick five real tasks.", "Use things you actually do: an email you have to write, a document to summarise, a spreadsheet question, a decision to think through."),
                ("Run each task in two assistants.", "Use the same prompt, with the same context and files."),
                ("Score each answer from 1 to 5.", "Rate accuracy (check the facts), usefulness, and how much editing it needed."),
                ("Note where each one hits a limit.", "Look for files it rejected, messages it ran out of, and features that were locked."),
                ("Pay for one, and only for what you used.", "Most people find one paid assistant plus a free second opinion is the best value."),
            ]),
            ("p", "One tip matters more than the choice: the gap between a beginner and a skilled user of the same assistant is bigger than the gap between assistants. Give context, an example and the format you want. See our guide on [whether you can trust AI answers](/answers/can-i-trust-ai-answers/)."),

            ("h", "Frequently asked questions"),
            ("faq", [
                ("Is the free version good enough?", "For most people, yes. Practical questions, information and writing make up nearly 80% of AI use, and every free tier handles them. Pay when you hit a specific limit: long files, coding, images, video or usage caps."),
                ("Which AI assistant is the smartest right now?", "On the Arena blind-test leaderboard in December 2026, OpenAI's GPT-6.3 Astra is #1, followed by three Gemini 4 models. Claude models hold six of the top twelve places. The top models are very close: #1 beats #10 only about 57% of the time."),
                ("Which AI assistant is best for long documents?", "Claude and Gemini, which both list context windows of up to 1 million tokens. ChatGPT Plus is 54K tokens in standard mode (about 80 pages) and about 320 pages of input in reasoning mode."),
                ("Which AI assistant is the most private?", "None of the personal plans are private by default: all four can use your chats for training unless you change a setting. Turn training off, use temporary or incognito chats for anything sensitive, and use a business plan for company data, since those don't train on your data by default."),
                ("Is it worth paying for two AI assistants?", "Rarely. One paid plan plus the free version of another gives you a second opinion for most tasks. Paying for two only makes sense if you rely on features only one of them has, such as Gemini in Google Docs and Claude Code."),
                ("Are the $100 to $500 plans worth it?", "Only if you hit the $20 limits every week, usually because of heavy coding or agent work. They include much more usage, and ChatGPT Pro, Claude Max and Claude Ultra also include monthly API credits."),
                ("Which AI is best for image analysis?", "Claude. Anthropic's models hold all of the top 5 places on Arena's vision leaderboard (November 2026), which tests reading photos, screenshots, charts and documents. ChatGPT also reads images, but OpenAI notes it may not reliably extract exact values from image-based tables or scans."),
                ("Which AI is best for data analysis?", "For uploaded files, ChatGPT and Claude both run code on your data and make charts; ChatGPT accepts spreadsheets up to about 50 MB, Claude 30 MB per file and on every plan, including Free. If your data already lives in Excel, Copilot works inside it. Whichever you use, check the numbers against the source."),
                ("Which AI is best for making presentations?", "Copilot in PowerPoint if you already use Microsoft 365, since it builds the deck where you'll edit it. Claude creates ready-to-download PowerPoint files and Google Slides decks. Gemini works inside Google Slides on the AI Pro plan."),
                ("Which is cheapest for a year?", "At the $20 level, Claude Pro billed yearly ($200) and Microsoft 365 Premium ($199.99 a year, $139.99 the first year on offer). ChatGPT Plus has no yearly option, so it costs $240. Google AI Pro costs $239.88 a year billed monthly, but includes 5 TB of storage."),
            ]),

            ("h", "Sources"),
            ("sources", [
                ("OpenAI: ChatGPT pricing (checked 20 Dec 2026)", "https://chatgpt.com/pricing"),
                ("Anthropic: Claude pricing (checked 20 Dec 2026)", "https://claude.com/pricing"),
                ("Google: Google AI plans (checked 20 Dec 2026)", "https://gemini.google/subscriptions/"),
                ("Microsoft: compare Microsoft 365 plans (checked 20 Dec 2026)", "https://www.microsoft.com/en-us/microsoft-365/buy/compare-all-microsoft-365-products"),
                ("Arena: text leaderboard (17 Dec 2026)", "https://arena.ai/leaderboard/text"),
                ("Pew Research Center: Americans and AI 2026 (June 2026)", "https://www.pewresearch.org/internet/2026/06/17/americans-and-ai-2026-chatbots-smart-devices-and-views-on-impact/"),
                ("Arena: category leaderboards for coding, maths, creative writing, hard prompts, longer queries and multi-turn (17 Dec 2026)", "https://arena.ai/leaderboard/chat/text/coding"),
                ("Arena: vision leaderboard (25 Nov 2026)", "https://arena.ai/leaderboard/chat/vision"),
                ("Arena: image and video leaderboards (16 Dec 2026)", "https://arena.ai/leaderboard/image/text-to-image"),
                ("OpenAI: Data analysis with ChatGPT", "https://help.openai.com/en/articles/8437071-data-analysis-with-chatgpt"),
                ("OpenAI: Deep research FAQ", "https://help.openai.com/en/articles/10500283-deep-research-faq"),
                ("Anthropic: Create and edit files with Claude", "https://support.claude.com/en/articles/12111783-create-and-edit-files-with-claude"),
                ("Anthropic: Use Research on Claude", "https://support.claude.com/en/articles/11088861-use-research-on-claude"),
                ("Anthropic: Google Workspace connectors", "https://support.claude.com/en/articles/10166901"),
                ("Google: Gemini Deep Research", "https://gemini.google/overview/deep-research/"),
                ("Microsoft: Copilot for individuals", "https://www.microsoft.com/en-us/microsoft-copilot/for-individuals"),
                ("Microsoft: Copilot in Excel", "https://support.microsoft.com/en-us/copilot-excel"),
                ("NBER: How People Use ChatGPT (2025)", "https://www.nber.org/papers/w34255"),
                ("Anthropic: Economic Index data release, December 2026", "https://www.anthropic.com/research/economic-index-data-release-december-2026"),
                ("OpenAI: Data controls FAQ", "https://help.openai.com/en/articles/7730893-data-controls-faq"),
                ("Anthropic: Is my data used for model training?", "https://privacy.claude.com/en/articles/10023580"),
                ("Google: Gemini Apps Privacy Hub", "https://support.google.com/gemini/answer/13594961"),
                ("Microsoft: Privacy FAQ for Microsoft Copilot", "https://support.microsoft.com/en-us/topic/privacy-faq-for-microsoft-copilot-27b3a435-8dc9-4b55-9a4b-58eeb9647a7f"),
            ]),
        ],
        "related": ["can-i-trust-ai-answers", "use-ai-at-work-safely", "ai-skills-employers-want", "learn-ai-with-no-coding", "students-use-ai-without-cheating"],
    },
    {
        "slug": "can-i-trust-ai-answers",
        "q": "Can I trust AI answers? How to spot when AI is wrong",
        "audience": "For Everyone",
        "updated": "December 2026",
        "modified": "2026-12-21",
        "minutes": 10,
        "short": "Trust AI for drafting, explaining and brainstorming; verify it for facts, figures, sources and anything that matters. Even the best current models add unsupported details to roughly 1 in 15 document summaries, a major study found significant problems in 45% of AI answers about the news, and courts have now recorded about 2,500 cases of AI-invented material in legal filings. The fix is a habit: ask for sources, check the important claims yourself, and match how carefully you check to what a mistake would cost.",
        "body": [
            ("stats", [
                ("45%", "of AI assistants' answers about the news had at least one significant issue", "EBU & BBC study, 2025"),
                ("31%", "had serious sourcing problems: missing, misleading or wrong attributions", "EBU & BBC study, 2025"),
                ("6.5–12%", "of document summaries by current flagship models contain unsupported content", "Vectara hallucination leaderboard, Nov 2026"),
                ("2,470", "court decisions worldwide involving AI-invented material in filings, 1,639 in the US", "AI Hallucination Cases database, Dec 2026"),
            ]),
            ("note", "Last checked 21 December 2026."),

            ("h", "Why AI gets things wrong"),
            ("p", "AI assistants generate the most likely-sounding answer, not a checked fact. When they don't know, they often fill the gap with something plausible: a made-up statistic, a source that doesn't exist, an outdated detail. These are called hallucinations. Search and deep research features reduce them by grounding answers in real pages, but they also misread, misquote and cite the wrong source."),

            ("h", "What the evidence says"),
            ("table", {
                "head": ["Study", "What it found"],
                "rows": [
                    ["EBU & BBC, News Integrity in AI Assistants (Oct 2025)", "Journalists from 22 broadcasters in 18 countries reviewed over 3,000 answers from ChatGPT, Copilot, Gemini and Perplexity: 45% had a significant issue, 31% had serious sourcing problems and 20% had major accuracy problems such as invented or outdated details."],
                    ["Vectara hallucination leaderboard (Nov 2026)", "When summarising a short document they were given, current flagship models added unsupported content in about 6.5% to 12% of summaries, depending on the model."],
                    ["AI Hallucination Cases database (Dec 2026)", "2,470 court and tribunal decisions worldwide, 1,639 in the US, where filings relied on AI-invented material such as fake case citations."],
                ],
            }),
            ("note", "Error rates depend heavily on the task. Summarising a document you provide is much safer than asking about recent news or niche facts from memory."),

            ("h", "How much to trust AI, by task"),
            ("table", {
                "head": ["Task", "Risk", "How much to check"],
                "rows": [
                    ["Rewriting, editing, tone", "Low", "Read it through"],
                    ["Brainstorming and outlines", "Low", "Use your judgment"],
                    ["Explaining well-known concepts", "Low–medium", "Check anything surprising"],
                    ["Summarising a document you gave it", "Medium", "Spot-check key points against the original"],
                    ["Facts, statistics, dates and quotes", "High", "Verify every one you'll use"],
                    ["Recent news and events", "High", "Check a reliable news source"],
                    ["Sources, citations and references", "High", "Open and read every source"],
                    ["Medical, legal, financial or safety advice", "Very high", "Use as background only; confirm with a qualified professional"],
                ],
            }),

            ("h", "Warning signs of a wrong answer"),
            ("ul", [
                "Very specific numbers, dates or quotes with no source.",
                "Sources, studies, books, laws or cases you can't find.",
                "A link that leads to a page that doesn't say what the AI claimed.",
                "A confident answer to a question that should be uncertain or debated.",
                "Answers about very recent events, or anything after the model's knowledge cutoff.",
                "A different answer when you ask the same question again.",
            ]),

            ("h", "A 2-minute verification routine"),
            ("steps", [
                ("Ask for sources.", "“Which sources support this? Give links, and tell me how confident you are in each claim.”"),
                ("Open the sources.", "Check the page exists and actually says what the AI claimed. This catches most errors."),
                ("Check the key claims.", "Search the 2–3 facts your decision depends on in trusted sources: official sites, reputable news, original research."),
                ("Cross-check.", "Ask the question a different way, or ask a second assistant, and compare."),
                ("Escalate when it matters.", "For health, money, legal or safety decisions, confirm with a qualified person."),
            ]),

            ("h", "Prompts that reduce mistakes"),
            ("ul", [
                "“If you're not sure, say so. Don't guess.”",
                "“Answer only from the document I've provided, and quote the passage you're relying on.”",
                "“List the facts in your answer that I should verify, and how.”",
                "“Use web search and cite a source for every statistic.”",
            ]),

            ("h", "Where AI is most reliable"),
            ("ul", [
                "Rewriting, summarising and explaining text you give it.",
                "Brainstorming ideas, options and questions to ask.",
                "Structuring plans, documents and checklists.",
                "First drafts that a knowledgeable person will review.",
            ]),
            ("p", "The rule of thumb: the more a mistake would cost you, the more carefully you should check."),

            ("h", "Frequently asked questions"),
            ("faq", [
                ("How often does AI make things up?", "It depends on the task. In a large 2025 study, 45% of AI answers about the news had a significant issue. When summarising a document they were given, current top models added unsupported details in about 6.5% to 12% of summaries. Facts from memory and recent events are riskier than summarising text you provide."),
                ("Which AI assistant is most accurate?", "No assistant is reliable enough to skip checking. Results vary by task and change with each model update. Using search or deep research features, and asking for sources, matters more than which assistant you pick. See [our assistant comparison](/answers/which-ai-assistant-should-i-use/)."),
                ("Can AI give fake sources and citations?", "Yes. AI can invent books, articles, court cases and links that look real. Courts have recorded about 2,500 decisions involving AI-invented material in legal filings. Always open and read every source."),
                ("Is AI with web search more accurate?", "Usually, because it can ground answers in real pages, but it can still misread or misattribute them. The EBU and BBC study found serious sourcing problems in 31% of answers."),
                ("Can I use AI for medical or legal questions?", "Use it to understand terms and prepare questions, not to make decisions. Confirm anything important with a doctor, lawyer or other qualified professional."),
            ]),

            ("h", "Sources"),
            ("sources", [
                ("EBU: AI's systemic distortion of news (News Integrity in AI Assistants, October 2025)", "https://www.ebu.ch/news/2025/10/ai-s-systemic-distortion-of-news-is-consistent-across-languages-and-territories-international-study-by-public-service-broadcaste"),
                ("Vectara: Hallucination leaderboard (updated November 2026)", "https://github.com/vectara/hallucination-leaderboard"),
                ("Damien Charlotin: AI Hallucination Cases database", "https://www.damiencharlotin.com/hallucinations/"),
            ]),
        ],
        "related": ["which-ai-assistant-should-i-use", "use-ai-at-work-safely", "students-use-ai-without-cheating"],
    },
]
