<a href="https://rileytrottier.com">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/masthead-dark.svg">
    <img src="assets/masthead-light.svg" alt="Riley Trottier, Senior Product Manager at Workday. Building agentic AI for enterprises." width="100%">
  </picture>
</a>

Senior Product Manager at Workday, building AI agents for enterprise finance.
Victoria, BC · [Website](https://rileytrottier.com) · [LinkedIn](https://www.linkedin.com/in/rileytrottier/)

Before Workday I worked on transit payments for 6M riders at Umo (Cubic Transportation Systems), a health platform serving 15,000 veterans across Canada at WCG, and payments for Canadian merchants at Zomaron (now Paystone).

Outside work I build and ship my own AI apps and tools. Everything below is live or installable.

## Things I've built

<table>
<tr>
<td width="50%" valign="top">
<a href="https://reflectai.net"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/projects/reflectai-dark.webp"><img src="assets/projects/reflectai-light.webp" alt="ReflectAI journal screen with a calendar of past entries and today's entry with a 1 to 10 happiness rating"></picture></a>

### [ReflectAI](https://github.com/rileytrottier23/ReflectAI)
Journaling app where Claude writes monthly reports on your entries. Live at [reflectai.net](https://reflectai.net) · [write-up](https://rileytrottier.com/posts/building-reflectai/)

<kbd>React</kbd> <kbd>Express</kbd> <kbd>Postgres</kbd> <kbd>Claude API</kbd> <kbd>Railway</kbd>
</td>
<td width="50%" valign="top">
<a href="https://github.com/rileytrottier23/journal-mcp-server"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/projects/journal-mcp-server-dark.webp"><img src="assets/projects/journal-mcp-server-light.webp" alt="Example: asked about mood in October, Claude calls the read-only get_mood_summary and search_entries tools"></picture></a>

### [journal-mcp-server](https://github.com/rileytrottier23/journal-mcp-server)
Remote MCP server with OAuth sign-in, pulled out of ReflectAI so Claude can read and write entries

<kbd>TypeScript</kbd> <kbd>MCP SDK</kbd> <kbd>Zod</kbd> <kbd>OAuth 2.0 + PKCE</kbd>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://onepage-production-a1c7.up.railway.app"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/projects/onepage-dark.webp"><img src="assets/projects/onepage-light.webp" alt="OnePage home page: The simplest way to manage your tasks"></picture></a>

### [OnePage](https://github.com/rileytrottier23/OnePage)
One-screen task manager with AI monthly reports. My first AI build · [write-up](https://rileytrottier.com/posts/onepage-lessons/)

<kbd>React</kbd> <kbd>Express</kbd> <kbd>Postgres</kbd> <kbd>Clerk</kbd> <kbd>Railway</kbd>
</td>
<td width="50%" valign="top">
<a href="https://rileytrottier.com"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/projects/personal-site-dark.webp"><img src="assets/projects/personal-site-light.webp" alt="The rileytrottier.com home page, styled like a newspaper"></picture></a>

### [Personal-Site](https://github.com/rileytrottier23/Personal-Site)
My [website and blog](https://rileytrottier.com), with diagrams drawn from code at build time

<kbd>Node</kbd> <kbd>Markdown</kbd> <kbd>Railway</kbd> <kbd>Cloudflare</kbd>
</td>
</tr>
</table>

## Latest dispatches

<!-- dispatches:start -->
- **[Finding Flow While Building with AI](https://rileytrottier.com/posts/building-with-ai-flow-state/)** · Nov 30, 2026
- **[Agent Skills Moves to a Neutral Home](https://rileytrottier.com/posts/agent-skills-neutral-home/)** · Nov 22, 2026
- **[Maintaining Your Own Apps as a PM](https://rileytrottier.com/posts/running-my-own-apps/)** · Nov 19, 2026
<!-- dispatches:end -->

## Claude skills

The skills I use every day, split into three repos: [PM](https://github.com/rileytrottier23/Riley-PM-Skills) (PRDs, stakeholder decks, competitive research), [coding](https://github.com/rileytrottier23/Riley-Coding-Skills) and [thinking](https://github.com/rileytrottier23/riley-thinking-skills) (decision reviews, reflection, practice). [Riley-Claude-Skills](https://github.com/rileytrottier23/Riley-Claude-Skills) installs all of them at once.

## How I build with AI

- In finance software every number has to be explainable, so I let the model read the messy input and propose a plan, and plain code does the math and checks the result. [Probabilistic Planner, Deterministic Executor](https://rileytrottier.com/posts/probabilistic-planner-deterministic-executor/)
- My AI assistant works under written rules, like placeholders instead of invented numbers and drafts only for anything shared, and each rule has a check behind it. [Guardrails for an AI Assistant](https://rileytrottier.com/posts/guardrails-for-my-ai-assistant/)
- Prompts I reuse become skill files in git with version numbers, so I can tell which version produced an output. [Building an AI Skills Library](https://rileytrottier.com/posts/library-of-ai-skills/)
- Those skills follow the open Agent Skills format, which Anthropic handed to the Linux Foundation's Agentic AI Foundation in October. Nothing in my library needed to change. [Agent Skills Moves to a Neutral Home](https://rileytrottier.com/posts/agent-skills-neutral-home/)
- I run three small apps, and keeping them up means hosting bills, expiring sign-ins, database backups and a monthly security scan. [Maintaining Your Own Apps as a PM](https://rileytrottier.com/posts/running-my-own-apps/)
- [journal-mcp-server](https://github.com/rileytrottier23/journal-mcp-server) gives Claude a narrow tool for each job: search entries, pull up a day, or summarize happiness scores over a date range. It's also where I'm building test cases that check whether an agent uses those tools correctly.

I write about this at [rileytrottier.com](https://rileytrottier.com). Always happy to compare notes with other PMs building with AI - riley.a.trottier@gmail.com
