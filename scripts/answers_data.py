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
