"""Learn by Doing (/labs/): short, hands-on AI lessons that end with something that works.

Edit this list to change the catalogue, then run: python3 scripts/build_pages.py
  slug      used in links (/labs/#lab-<slug>) and in the reserve form
  status    "ready"  = runs today in the private lab sandbox (access is set up per learner after they sign up)
            "coming" = planned; people can reserve to get first place
  Ready labs also have (shown on the lab's poster card):
  flow      4-5 short stages of what the learner builds, shown as a visual pipeline
  steps     what they do in the session
  skills    skills to put on a CV
  used_in   where this kind of system is used in industry
  Never put sandbox repository names or lab URLs in this file: this repository is public.
  audience  one of AUDIENCES
  title     the outcome, written as what the learner builds
  leave     what they leave with
  minutes   rough length of the guided lab, for our own planning (not shown on the site)
  level     plain-English entry level
  icon      tile icon: chat, research, data, shop, finance, code, book, list, calendar, bolt
  tagline   one short line for the tile
  tile      1-6 = shown as a featured tile on /labs/ in that order None = only in "Browse all"
  theme     tile colour: teal, ink, forest, wine, slate, plum
  home      (unused, kept for reference)
"""

AUDIENCES = ["Students", "Professionals", "Small business"]

LABS = [
    # ── Build labs: ready in the sandbox ──
    {
        "slug": "research-assistant",
        "icon": "research",
        "tagline": "Agents that plan, search and write the report",
        "tile": 2,
        "theme": "ink",
        "status": "ready",
        "audience": "Students",
        "title": "Build a team of AI agents that researches any topic for you",
        "summary": "Run a planner, a researcher and a summariser agent that work together, then change how they plan and see the report improve.",
        "leave": "A working multi-agent research assistant you can keep, with sources in every report",
        "minutes": 90,
        "level": "Beginner Python is enough",
        "flow": ["Your topic", "Planner agent", "Researcher agent", "Summariser agent", "Report with sources"],
        "steps": ["Run the agent team on a topic of your choice", "Watch each agent's reasoning step by step", "Add a new specialist agent, such as pros and cons or risks", "Test it and export your report"],
        "skills": ["Multi-agent design", "LangChain", "FastAPI", "Streamlit", "Testing"],
        "used_in": "Consulting research, academic assistants, competitive intelligence",
        "home": True,
    },
    {
        "slug": "finance-advisor",
        "icon": "finance",
        "tagline": "Turn spending data into a savings plan",
        "tile": 5,
        "theme": "slate",
        "status": "ready",
        "audience": "Students",
        "title": "Build an AI money coach that turns spending data into advice",
        "summary": "Load sample transactions, run an AI agent that remembers the conversation, and tune its advice in a simple dashboard.",
        "leave": "A personal finance agent with an API and dashboard you can show in interviews",
        "minutes": 90,
        "level": "Beginner Python is enough",
        "flow": ["Transactions", "Spending insights", "AI advisor with memory", "Savings plan"],
        "steps": ["Load sample bank transactions", "Ask the advisor real money questions", "Change its advice rules and prompts", "See the results live in a dashboard"],
        "skills": ["AI agents with memory", "LangChain", "FastAPI", "Streamlit", "SQLite"],
        "used_in": "Banking apps, fintech coaching, wealth management tools",
        "home": False,
    },
    {
        "slug": "support-chatbot",
        "icon": "chat",
        "tagline": "Your PDFs in, answers with sources out",
        "tile": 1,
        "theme": "teal",
        "status": "ready",
        "audience": "Professionals",
        "title": "Build a support chatbot that answers from your own documents",
        "summary": "Feed policy PDFs to a retrieval (RAG) chatbot that answers with citations, then add a new document and watch its answers change.",
        "leave": "A working document-answering chatbot with citations, and the know-how to point it at your own files",
        "minutes": 90,
        "level": "Some Python helpful",
        "flow": ["Policy PDFs", "Smart search", "AI answer", "Citations"],
        "steps": ["Load real support documents into the chatbot", "Ask customer questions and check the cited sources", "Add a new policy document and watch answers update", "Tune how it searches and test response speed"],
        "skills": ["RAG", "Vector search", "LangChain", "FastAPI", "Testing"],
        "used_in": "Customer support, HR policy bots, insurance and compliance desks",
        "home": True,
    },
    {
        "slug": "data-quality-agent",
        "icon": "data",
        "tagline": "Spots gaps, duplicates and outliers for you",
        "tile": 3,
        "theme": "forest",
        "status": "ready",
        "audience": "Professionals",
        "title": "Build an AI agent that checks your data before anyone trusts it",
        "summary": "Catch missing values, duplicates and outliers in a dataset automatically, and get a plain-English report of what to fix.",
        "leave": "A data quality agent that produces a written report, ready to use on your own spreadsheets",
        "minutes": 90,
        "level": "Some Python helpful",
        "flow": ["Your dataset", "Quality checks", "Outlier detection", "Plain-English report"],
        "steps": ["Run the agent on a sample dataset", "Explore missing values and outliers visually", "Write your own quality rule", "Get an AI-written report of what to fix"],
        "skills": ["Data validation", "Pandas", "Anomaly detection", "LangChain", "FastAPI"],
        "used_in": "Analytics teams, data pipelines, finance and healthcare reporting",
        "home": False,
    },
    {
        "slug": "code-reviewer",
        "icon": "code",
        "tagline": "Find bugs and fixes before your team does",
        "tile": 6,
        "theme": "plum",
        "status": "ready",
        "audience": "Professionals",
        "title": "Build an AI code reviewer that flags issues before your team does",
        "summary": "Run an AI reviewer on real code, get structured findings with severity and fixes, and tune what it checks.",
        "leave": "A working code review agent with a history dashboard, ready to plug into your workflow",
        "minutes": 90,
        "level": "Comfortable with Python",
        "flow": ["Your code", "Rule checks", "AI review", "Fixes by severity"],
        "steps": ["Send code to the reviewer and read its findings", "Explore past reviews in a dashboard", "Change what it focuses on, such as speed or style", "Switch between AI providers and compare"],
        "skills": ["AI code review", "Prompt design", "LangChain", "FastAPI", "Testing"],
        "used_in": "Software teams, CI/CD quality gates, developer training",
        "home": False,
    },
    # ── No-code labs: coming soon (reserve to get first place) ──
    {
        "slug": "study-assistant",
        "icon": "book",
        "tagline": "Notes in, flashcards and quizzes out",
        "tile": None,
        "theme": "teal",
        "status": "coming",
        "audience": "Students",
        "title": "Turn your lecture notes into a personal study assistant",
        "summary": "Feed AI your own notes and get summaries, flashcards and practice questions that match your course, without it making things up.",
        "leave": "A reusable study workflow and a practice quiz for your next exam",
        "minutes": 60,
        "level": "No coding needed",
        "home": False,
    },
    {
        "slug": "meeting-to-actions",
        "icon": "list",
        "tagline": "Decisions, owners and deadlines from every meeting",
        "tile": None,
        "theme": "ink",
        "status": "coming",
        "audience": "Professionals",
        "title": "Turn any meeting into clear decisions and action points",
        "summary": "Build a prompt you can reuse every day that turns notes or a transcript into decisions, owners and deadlines.",
        "leave": "A tested prompt template for your role, ready to use on Monday",
        "minutes": 60,
        "level": "No coding needed",
        "home": False,
    },
    {
        "slug": "faq-assistant",
        "icon": "shop",
        "tagline": "Answers your customers 24/7 from your own info",
        "tile": 4,
        "theme": "wine",
        "status": "coming",
        "audience": "Small business",
        "title": "Set up an AI assistant that answers your customers' questions",
        "summary": "Give AI your prices, policies and FAQs, and get an assistant that answers customers accurately and knows when to hand over to you.",
        "leave": "A tested customer FAQ assistant built on your own information",
        "minutes": 90,
        "level": "No coding needed",
        "home": True,
    },
    {
        "slug": "content-month",
        "icon": "calendar",
        "tagline": "A month of posts in your own voice",
        "tile": None,
        "theme": "wine",
        "status": "coming",
        "audience": "Small business",
        "title": "Plan a month of social posts in your own voice",
        "summary": "Teach AI how your business sounds, then produce a month of posts and captions you would actually publish.",
        "leave": "A 30-day content calendar and a brand-voice prompt to reuse",
        "minutes": 60,
        "level": "No coding needed",
        "home": False,
    },
    {
        "slug": "automate-admin",
        "icon": "bolt",
        "tagline": "Put one weekly chore on autopilot",
        "tile": None,
        "theme": "forest",
        "status": "coming",
        "audience": "Small business",
        "title": "Automate one repetitive admin task you do every week",
        "summary": "Pick a chore such as invoice reminders, order emails or booking confirmations, and connect AI and simple tools so it runs on its own.",
        "leave": "One working automation saving you time every week, and a list of what to automate next",
        "minutes": 90,
        "level": "No coding needed",
        "home": False,
    },
]
