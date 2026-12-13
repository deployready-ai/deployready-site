"""The free AI Starter Kit: the reward for joining the Weekly AI Brief.

Each reader gets only the kit for their situation: /starter-kit/students/, /starter-kit/professionals/
or /starter-kit/business/ (10 prompts each). /starter-kit/ is where Kit sends new subscribers after they
confirm: it opens the kit they picked when they signed up, or asks which one is theirs.
Each prompt has a title, when to use it, and the prompt itself.
The homepage teaser (assets/js/kit-pick.js) shows one sample prompt per kit: keep it in step with these.
Words in [square brackets] are for the reader to fill in. Rebuild with: python3 scripts/build_pages.py
"""

SECTIONS = [
    {
        "id": "students",
        "who": "Student",
        "kit": "student kit",
        "icon": "🎓",
        "title": "For students and learners",
        "intro": "Study smarter and plan your career, without letting AI do the thinking for you.",
        "prompts": [
            ("Explain it simply", "When a topic just won't click.",
             "Explain [topic] to me as if I'm 15. Use one everyday example, then check my understanding with two short questions. Don't give me the answers until I reply."),
            ("Turn notes into a quiz", "Before a test.",
             "Here are my notes on [subject]: [paste notes]. Write 10 practice questions that get harder as they go: 4 multiple choice, 4 short answer, 2 that ask me to apply the idea. Put the answers at the very end."),
            ("Find the gaps in my essay", "Before you hand in work.",
             "Here is my essay draft: [paste]. Don't rewrite it. List the 3 weakest points in my argument, any claims that need a source, and one question my teacher is likely to ask."),
            ("Make a revision plan", "When exams feel overwhelming.",
             "I have [number] days until my exams in [subjects]. I can study [hours] a day and I'm weakest at [topic]. Build a day-by-day revision plan with short breaks and a mock test every few days."),
            ("Check a source", "When you're not sure something is true.",
             "I read this claim: \"[claim]\". What would I need to check to know if it's true? List the kinds of sources that would confirm or contradict it, and warning signs that it may be misleading."),
            ("Practise a language", "For daily speaking practice.",
             "Be my [language] conversation partner at [beginner / intermediate] level. Talk with me about [topic]. Correct my mistakes gently after each reply and give me one new useful phrase each time."),
            ("Pick an AI career path", "When you're choosing what to learn.",
             "I'm studying [course] and I enjoy [interests]. Suggest 3 AI-related roles that fit me, what each role does day to day, and the first 3 skills I should learn for each."),
            ("Plan a portfolio project", "To stand out to employers.",
             "Suggest 3 small projects I can finish in 2 weeks that show [skill] to employers in [industry]. For each, give the goal, the free tools I'd need and how to present it on LinkedIn."),
            ("Write a better CV line", "When your CV sounds flat.",
             "Rewrite this CV line so it shows impact, using numbers where honest: \"[your line]\". Give me 3 versions and keep each under 25 words. Don't invent achievements."),
            ("Rehearse an interview", "The week before an interview.",
             "Act as an interviewer for a [role] position at [type of company]. Ask me one question at a time, wait for my answer, then score it out of 10 with one tip to improve. Start with 'Tell me about yourself'."),
        ],
    },
    {
        "id": "professionals",
        "who": "Professional",
        "kit": "professional kit",
        "icon": "💼",
        "title": "For working professionals",
        "intro": "Save time on everyday work and stay ahead in your career.",
        "prompts": [
            ("Meeting notes to actions", "After every meeting.",
             "Here are my meeting notes: [paste]. List the decisions made, the actions with an owner and a deadline for each, and any open questions. Keep it short enough to paste into an email."),
            ("Write a clear email", "For tricky or important emails.",
             "Write an email to [person and role] about [topic]. Goal: [what you want them to do]. Tone: [friendly / firm / formal]. Keep it under 150 words with a clear ask in the first two lines."),
            ("Summarise a long document", "When you're short on time.",
             "Summarise this document for a busy [manager / client]: [paste]. Give me 5 bullet points, the 1 thing they must decide, and any numbers that matter. Flag anything you're unsure about."),
            ("Prepare for a hard conversation", "Before feedback, negotiations or disagreements.",
             "I need to talk to [person] about [issue]. Help me plan it: the outcome I want, how to open, 3 likely reactions and how to respond calmly to each."),
            ("Analyse data in plain English", "When you have a spreadsheet and no time.",
             "Here is my data: [paste table or describe it]. What are the 3 most important patterns? Suggest one chart that would show them best, and tell me what you would check before trusting the numbers."),
            ("Find what to automate", "To win back hours each week.",
             "Here is what I do in a typical week: [list tasks]. Which 3 tasks could AI or simple automation help with most? For each, estimate the time saved and the first small step to try."),
            ("Plan your AI skills", "For your next career move.",
             "I work as a [role] in [industry]. Which AI skills will matter most for my role over the next 2 years? Give me a 90-day learning plan with free resources and one small project to prove each skill."),
            ("Turn an idea into a pitch", "When you want buy-in.",
             "Turn this idea into a one-page pitch for my manager: [idea]. Include the problem, the proposed solution, the cost or effort, the benefit and the first small step. Keep it to 200 words."),
            ("Stress-test a plan", "Before you commit.",
             "Here is my plan: [paste]. Act as a sceptical senior colleague. List the 5 biggest risks or weak assumptions, and for each suggest how I could test or reduce it cheaply."),
            ("Write a LinkedIn post", "To build your profile.",
             "Write a LinkedIn post about [what I learned or did]. Start with a strong first line, share one practical lesson and end with a question. Under 180 words, no hashtag spam, sound like a real person."),
        ],
    },
    {
        "id": "business",
        "who": "Small business owner",
        "kit": "business kit",
        "icon": "🏪",
        "title": "For small business owners",
        "intro": "Get more done with less time and money, without the hype.",
        "prompts": [
            ("Answer customer questions", "To reply faster and more consistently.",
             "Here are my business details, prices and policies: [paste]. Draft friendly, accurate replies to these customer questions: [paste questions]. If the answer isn't in my details, say so instead of guessing."),
            ("Plan a month of posts", "For social media in your own voice.",
             "My business is [type] in [location] and my customers are [who]. My tone is [describe]. Plan 12 social posts for the next month: topic, caption and a simple image idea for each."),
            ("Write a product description", "For your website or marketplace.",
             "Write a product description for [product] for [customer]. Focus on the problem it solves, 3 key benefits and one honest detail that builds trust. Under 120 words."),
            ("Reply to a bad review", "When a review stings.",
             "Here is a negative review: [paste]. Write a calm, professional public reply that thanks them, acknowledges the issue without arguing, and offers a next step. Under 80 words."),
            ("Price a new service", "Before you set a price.",
             "I want to offer [service] to [customers] in [location]. My costs are about [amount] and it takes [time]. Suggest 3 pricing options with the pros and cons of each, and what to test first."),
            ("Find your best customers", "To focus your marketing.",
             "Here is what I know about my customers: [describe or paste]. Which 2 customer groups look most valuable, why, and what is one simple way to reach more people like them?"),
            ("Write a simple policy", "For refunds, bookings or privacy basics.",
             "Write a short, plain-English [refund / booking / cancellation] policy for my [business type]. Key rules: [list]. Keep it fair and under 150 words. Note anything I should check with a professional."),
            ("Automate a weekly chore", "To stop doing the same task by hand.",
             "Every week I [describe the task]. Suggest how to automate it with common tools like email, spreadsheets, forms or a booking app. Give the steps in order, and what could go wrong."),
            ("Plan a promotion", "For a sale or launch.",
             "Plan a 2-week promotion for [product or service] aimed at [customers], with a budget of [amount]. Give a simple day-by-day plan, the message, the channels and how I'll know if it worked."),
            ("Check a supplier quote", "Before you sign.",
             "Here is a supplier quote: [paste]. Explain it in plain English, list anything unclear or unusual, and give me 5 questions to ask the supplier before I sign."),
        ],
    },
]

TIPS = [
    "Give context: who you are, who it's for and what a good result looks like.",
    "Ask for a format: bullet points, a table, a word limit.",
    "Check facts, numbers and sources before you use the answer. AI can sound sure and still be wrong.",
    "Never paste passwords, personal data about others or confidential company information.",
]
