# BIOSTAT 615 Final Project Description

## Overview

Throughout this course you will learn statistical algorithms and how to use generative AI tools productively and critically. The final project is where you put both together: you will use **AI-assisted agentic coding at full power** to build and publicly share a real, working software artifact — something ambitious enough that it would be difficult or infeasible to build on your own within a semester without AI assistance.

You will build **one** of the following:

- **Track A — Interactive web application**: an interactive app related to statistical computing, such as a visualization that illustrates an algorithm from this course (or beyond).
- **Track B — Statistical software package**: a new, useful R or Python package implementing one or more statistical methods.

This is an **individual** project. You choose the topic; the proposal milestone exists so you can get feedback on your idea early.

## Why this project?

Professional software development is rapidly shifting toward AI-assisted, agent-driven workflows. The purpose of this project is **not** to test how much code you can type — it is to give you supervised, structured experience in the workflow you will actually use in your career:

1.  **Specifying** a problem precisely enough that an AI agent can build it.
2.  **Directing** an agentic coding tool through a multi-week development effort.
3.  **Verifying** code you did not write line-by-line, using the algorithmic knowledge you gained in this course.
4.  **Shipping**: packaging, documenting, and publicly sharing working software.

Aim high. A project that feels slightly beyond what you could code by hand is exactly the right size.

## The agentic coding requirement

Use of **AI-assisted agentic coding tools is required** — this means CLI/IDE agents that can read your repository, write files, run code, and iterate, such as:

- [Claude Code](https://code.claude.com/)
- [OpenAI Codex](https://github.com/openai/codex)
- [Google Antigravity](https://antigravity.google/)
- [GitHub Copilot](https://github.com/features/copilot) (agent mode), [Cursor](https://cursor.com/), [OpenCode](https://opencode.ai/), or similar

Using only a chat interface (e.g., copy-pasting code to and from a chatbot in the browser) does **not** satisfy this requirement. Chatbots are welcome as a supplement, but the core of your development should be driven by an agentic tool. Topic 2 lectures and the project workshop (Topic 11) will demonstrate these workflows, and the course setup guide lists free and discounted student plans.

Describing **how AI agents were used to construct the tool** (e.g., in an `AI_USAGE.md` file; see the *Video Presentation and Code Submission Guidelines* document) is optional but encouraged. An ideal project goes further and provides a **comprehensive tutorial** on agentic coding written during development — a document (or GitHub Pages site) that a reader could follow to reproduce your development process. The tutorial component is **optional, not required**, but it is the single best way to make your project stand out.

## Deliverables

1.  **Code repository** — publicly available on GitHub, containing the working artifact and a README. If public release is not appropriate for your project (e.g., it involves unpublished research), you may instead share a private repository with the instructor or arrange another form of submission — contact the instructor before the checkpoint.
2.  **Deployment** — in principle, a deployed app (Track A) or a package published on PyPI or submitted to CRAN (Track B). If you do not deploy or publish, explain why in your README.
3.  **Video presentation** — a 5–10 minute recorded presentation (an unlisted or public YouTube video is ideal), submitted separately. **Videos will be shared with your classmates**, so everyone can see what agentic coding made possible in one semester.
4.  **Milestone documents** — a proposal and a checkpoint report (templates provided).

Details for all deliverables are in the *Video Presentation and Code Submission Guidelines* document, provided alongside this one.

## Milestones and deadlines

| Date                              | Milestone                                                                            | Points |
|-----------------------------------|--------------------------------------------------------------------------------------|--------|
| **Mon Oct 26, 2026, 11:59 PM ET** | Project proposal (your agent-ready project specification; template provided)         | 10     |
| **Mon Nov 23, 2026, 11:59 PM ET** | Project checkpoint (current code on GitHub + short status report; template provided) | 10     |
| **Thu Dec 17, 2026, 3:30 PM ET**  | Final submission (repository + video + deployed app or published package)            | 80     |

Project milestones, deadlines, and points.

That gives you roughly **7 weeks** from proposal to final submission. The proposal is not an essay about your project — it is the **detailed specification you will feed your AI agent as its kickoff prompt** (the template shows a recommended path: have an AI grill your rough idea until the spec is unambiguous). Start thinking about your topic early — you are welcome to submit your proposal before the deadline, and to start building before the proposal is approved.

Milestone deadlines are firm: **late submissions are not accepted.** If a genuine emergency arises, contact the instructor **before** the deadline.

## Grading

A complete, working, honestly documented project can receive full or near-full credit. You are being graded on *doing the process well* — proposing a sensible scope, building with agents, verifying your artifact works, and communicating clearly — not on producing a polished commercial product.

| Component                                                                                                                     | Points  |
|-------------------------------------------------------------------------------------------------------------------------------|---------|
| Proposal (a complete, agent-ready specification with a feasible MVP, or minimum viable product)                               | 10      |
| Checkpoint (current code on GitHub, honest status report, video plan)                                                         | 10      |
| Final: working artifact (app runs / package installs and works as documented)                                                 | 40      |
| Final: repository quality and reproducibility (packaging on CRAN / PyPI or a deployed app, structure, documentation, license) | 20      |
| Final: video presentation (5–10 min, demo + AI workflow)                                                                      | 20      |
| **Total**                                                                                                                     | **100** |

Grading components of the final project (100 points total).

Detailed rubrics for each component appear in the corresponding template or guideline document.

One requirement is non-negotiable: **a project developed without agentic coding tools cannot receive full credit.**

### Going beyond full credit

Full credit is attainable for every student who engages seriously. But some of you will want to build something excellent — and excellence is rewarded outside the point total:

- **Outstanding projects are a primary consideration for the A+ grade** (awarded to the top-performing students in the course).
- The instructor is happy to write **strong recommendation letters** grounded in concrete, impressive project work — a deployed app with real users, a package others can install and cite, or a genuinely useful agentic-coding tutorial is exactly the kind of evidence that makes a letter specific and credible.
- Your project is **public and portable**: it becomes a portfolio piece you can link on your CV, personal site, or job applications.

Signs of an outstanding project: a comprehensive agentic-coding tutorial; automated tests and CI; a deployed, genuinely usable app; a method not available in existing software; documentation good enough for strangers.

## Choosing a topic

### Scope guidance

A good project has a clearly achievable **core** plus **stretch goals**. The core is your **MVP (minimum viable product)**: the smallest version of your tool that works from start to finish and is already useful. For example, an app that runs one algorithm on one built-in dataset and plots the result, or a package with one main function, its documentation, and an example. Stretch goals are everything you add after that.

Ideally, aim for a working prototype of the MVP by the checkpoint (Nov 23), though it is not required. With agentic tools, the MVP is often reachable faster than you expect — the hard part is verification and polish, so budget time for those.

- Too small: a single static plot; a wrapper around one existing library call; something you could write by hand in an afternoon.
- Right-sized: an interactive multi-view visualization of an algorithm’s internals; a package with 3–6 coherent functions, documentation, and tests.
- Too large (as an MVP): a full inference framework; anything requiring data you do not yet have; anything requiring a paid server.

### Example ideas — Track A (interactive app)

- Step-through visualizer for a dynamic programming algorithm (edit distance table filling, Viterbi trellis for HMMs).
- Interactive explorer of numerical precision: catastrophic cancellation, summation orderings, floating-point representation.
- Matrix decomposition playground: watch LU / QR / SVD proceed step by step on user-supplied matrices.
- Optimization path visualizer: Nelder–Mead, gradient descent, and quasi-Newton trajectories on user-chosen surfaces.
- Monte Carlo lab: rejection sampling, importance sampling, or Metropolis–Hastings with live diagnostics (acceptance rate, trace plots).
- Bootstrap / permutation test simulator with animated resampling.

Zero-cost deployment options: **GitHub Pages with WebR or Pyodide** (runs R or Python entirely in the browser — no server), **shinyapps.io** (Shiny), **Streamlit Community Cloud**, or a pure JavaScript app on GitHub Pages. The project workshop will demonstrate these.

### Example ideas — Track B (statistical package)

- An R or Python package implementing an efficient algorithm from the course (e.g., exact tests via dynamic programming, a fast HMM toolkit, a numerically careful special-function library).
- A software implementation of a published statistical method that currently has no usable package.
- A port: take a method available only in R and build the Python package (or vice versa), with tests verifying agreement.
- A simulation toolkit for a class of models relevant to your research.
- A method from your own research area — encouraged, as long as the repository sharing question is settled early (public preferred; private arrangement possible).

A Track B package should be published on PyPI or submitted to CRAN, so anyone can install it with `pip install` or `install.packages()`. It should include documentation and examples, and ideally automated tests. If you decide not to publish it, explain why in your README; it must then be installable from GitHub (`remotes::install_github()` / `pip install git+...`).

## Academic integrity and AI policy

For this project, AI use is not merely allowed — it is **required and unrestricted**. There is no such thing as “too much AI” here. What we ask in return:

- **Disclose honestly.** When you describe your workflow (in the video, or in an optional `AI_USAGE.md`), describe your real workflow, including what went wrong. Honest accounts of failures and course corrections are valued, not penalized.
- **Understand what you ship.** You must be able to explain how your artifact works and how you checked that it works correctly. The video presentation is where you demonstrate this.
- **Respect others’ work.** Follow licenses of any code or data you build on, and credit them in your README.

## Recorded instructor decisions

- **Original-proposal requirements (owner-reported, 2026-12-05):** The instructor confirmed there is no obligation to meet each requirement in the original proposal; final projects are assessed on novelty or practical utility and the complexity of the final outcome. Recorded in `INTERVIEW_DECISIONS.md` (PC-07) and `docs/spec-deviations.md`.

## Questions?

Post on Piazza (tag: `project`), come to office hours, or email <hmkang@umich.edu> with “BIOSTAT615” in the subject line. Proposal feedback is the main mechanism for calibrating your scope — use it.

## Newer final-submission instructions (recorded 2026-12-16; supersede conflicts above)
Supplied by the owner from `project_final_code.html` and `project_final_video.html` (summarised; files not in this repository). Both due Dec 17, 2026, 3:30 PM ET, no late submissions. Code (60 points): one Website URL, the GitHub repository. Video (20 points): one Website URL to an MP4 on U-M Google Drive, general access University of Michigan, role Viewer, confirmed playable by a classmate, kept working through Dec 31, 2026; this replaces the YouTube suggestion above. Requirement-by-requirement status: `docs/FINAL_STUDENT_CHECKLIST.md`.

