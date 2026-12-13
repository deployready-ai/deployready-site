// DeployReady site configuration. Edit these values; no build step needed.
window.DR_CONFIG = {
  // Newsletter: set to your email platform's webhook (ConvertKit, Beehiiv, Buttondown,
  // a Zapier/Make hook, or your own API). It receives a JSON POST:
  //   { email, source, page, submitted_at }
  // and any 2xx response counts as success. While it's empty, signups go to the
  // Web3Forms inbox below, so nothing is lost before your email platform is set up.
  newsletterEndpoint: "",
  web3formsKey: "741af212-2431-4266-86ff-fc5e9ce5e65a",

  // Kit (ConvertKit) newsletter list. In Kit: Grow → Landing Pages & Forms → your form →
  // Publish → HTML, and copy the form's action URL, which looks like
  //   https://app.kit.com/forms/1234567/subscriptions
  // Paste it below. Every newsletter form on the site then adds people to that Kit form
  // (Kit sends the confirmation email if double opt-in is on, and handles unsubscribes).
  // Leave it empty to keep using the Web3Forms inbox. If Kit can't be reached, a signup
  // falls back to the Web3Forms inbox so nobody is lost.
  kitFormAction: "https://app.kit.com/forms/10311790/subscriptions",
  // Match your Kit form's "double opt-in" setting (recommended on): it changes the success
  // message from "check your inbox to confirm" to "you're subscribed".
  kitDoubleOptIn: true,
  // Optional: tag new subscribers with the kit they picked (student / professional / business),
  // so you can send each group its own emails. In Kit, create three tags, then paste each
  // tag's id (the number in its URL) here. Leave empty to skip tagging.
  kitAudienceTags: { students: "", professionals: "", business: "" },

  // Toolkit is "coming soon". At launch: paste a Stripe Payment Link or LemonSqueezy URL
  // here, and put data-checkout back on the toolkit buttons (see site.js).
  toolkitCheckoutUrl: "",
  toolkitPrice: "$149",   // not shown while the toolkit is "coming soon"; buttons no longer use data-checkout

  // Pinned card on the AI Radar's "For teams" view. Set sponsored: true for paid
  // placements; the card is then labelled "Sponsored".
  featured: {
    sponsored: false,
    label: "Featured Resource",
    title: "The DeployReady AI Toolkit",
    body: "Governance policy templates, an LLM vendor evaluation matrix, a CFO-ready ROI calculator and reference architecture diagrams, ready to adapt. Coming soon.",
    cta: "See what's inside",
    url: "/toolkits/"
  },

  // "Ask DeployReady" free question form. Optional webhook (JSON POST); while it's
  // empty, questions arrive in the Web3Forms inbox above. Visitors who tick the
  // opt-in are also sent to newsletterEndpoint (source: "ask").
  askIntakeEndpoint: "",

  // Product promoted in each blueprint page's bottom banner.
  starterKit: { name: "DeployReady AI Toolkit", price: "Coming soon", url: "/toolkits/#waitlist" },

  feedUrl: "/public/data/feed.json",

  // AI Thoughts comments (Giscus, stored in this repo's GitHub Discussions).
  // Setup: turn on Discussions in the repo, add a category named "AI Thoughts"
  // (type: Announcement), install the Giscus app (https://github.com/apps/giscus),
  // then copy the category ID from https://giscus.app into categoryId below.
  // Comments stay hidden until categoryId is filled in.
  giscus: {
    repo: "deployready-ai/deployready-site",
    repoId: "R_kgDOWNeW0A",
    category: "AI Thoughts",
    categoryId: "DIC_kwDOWNeW0M4DNGJy"
  }
};
