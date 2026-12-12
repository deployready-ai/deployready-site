"""DeployReady Labs: short, hands-on AI lessons that end with something that works.

Edit this list to change the catalogue, then run: python3 scripts/build_pages.py
  slug      used in links (/labs/#lab-<slug>) and in the reserve form
  audience  one of AUDIENCES
  title     the outcome, written as what the learner builds
  leave     what they leave with
  minutes   length of the lab
  level     plain-English entry level
  home      True to feature it on the homepage (keep exactly one per audience)
"""

AUDIENCES = ["Students", "Professionals", "Small business"]

LABS = [
    {
        "slug": "study-assistant",
        "audience": "Students",
        "title": "Turn your lecture notes into a personal study assistant",
        "summary": "Feed AI your own notes and get summaries, flashcards and practice questions that match your course, without it making things up.",
        "leave": "A reusable study workflow and a practice quiz for your next exam",
        "minutes": 60,
        "level": "No coding needed",
        "home": True,
    },
    {
        "slug": "portfolio-project",
        "audience": "Students",
        "title": "Build an AI portfolio project you can show employers",
        "summary": "Take a public dataset, use AI to analyse it and publish a short write-up with charts that shows how you think.",
        "leave": "A finished project page you can link from your CV and LinkedIn",
        "minutes": 90,
        "level": "Beginner friendly",
        "home": False,
    },
    {
        "slug": "interview-coach",
        "audience": "Students",
        "title": "Practise for your next interview with an AI coach",
        "summary": "Set up AI to play the interviewer for a real job ad, ask the hard questions and give you honest feedback on your answers.",
        "leave": "A reusable interview-practice prompt and stronger answers to your top 10 questions",
        "minutes": 60,
        "level": "No coding needed",
        "home": False,
    },
    {
        "slug": "meeting-to-actions",
        "audience": "Professionals",
        "title": "Turn any meeting into clear action points in two minutes",
        "summary": "Build a prompt you can reuse every day that turns notes or a transcript into decisions, owners and deadlines.",
        "leave": "A tested prompt template for your role, ready to use on Monday",
        "minutes": 60,
        "level": "No coding needed",
        "home": True,
    },
    {
        "slug": "spreadsheet-analysis",
        "audience": "Professionals",
        "title": "Analyse a spreadsheet with AI and brief your manager",
        "summary": "Clean messy data, find what matters and turn it into a chart and a three-line summary, checking the AI's work as you go.",
        "leave": "A chart and summary from a real dataset, plus the steps to repeat it",
        "minutes": 90,
        "level": "Comfortable with spreadsheets",
        "home": False,
    },
    {
        "slug": "first-ai-agent",
        "audience": "Professionals",
        "title": "Build your first AI agent that researches and reports for you",
        "summary": "Set up a small agent that searches a topic, reads the results and sends you a short summary, and learn where agents go wrong.",
        "leave": "A working research agent and a checklist for using agents safely",
        "minutes": 90,
        "level": "No coding needed",
        "home": False,
    },
    {
        "slug": "faq-assistant",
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
        "audience": "Small business",
        "title": "Plan a month of social posts in your own voice in one hour",
        "summary": "Teach AI how your business sounds, then produce a month of posts and captions you would actually publish.",
        "leave": "A 30-day content calendar and a brand-voice prompt to reuse",
        "minutes": 60,
        "level": "No coding needed",
        "home": False,
    },
    {
        "slug": "automate-admin",
        "audience": "Small business",
        "title": "Automate one repetitive admin task you do every week",
        "summary": "Pick a chore such as invoice reminders, order emails or booking confirmations, and connect AI and simple tools so it runs on its own.",
        "leave": "One working automation saving you time every week, and a list of what to automate next",
        "minutes": 90,
        "level": "No coding needed",
        "home": False,
    },
]
