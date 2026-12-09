# Codex for PMs 101: You're still PMing

By [Dr. Marily Nika](../../ABOUT.md) · [AI Product Academy](https://aiproductacademy.com)

**45-minute, self-paced, hands-on masterclass.** No coding experience required. You will take a small product, define a feature, work with Codex to implement it, and review the evidence that it meets your requirements.

## 1. Set up (10 min)

- Create a GitHub account and a personal practice repository. Initialize it with a README. Use fictional data only.
- Create two files in the repository using the starter content below: `index.html` and `app.js`.
- Open [Codex](https://chatgpt.com/codex), connect GitHub if prompted, and select your practice repository. Alternatively, use Codex locally in a clone of your repository. See the [official Codex documentation](https://developers.openai.com/codex/) for setup and access requirements. Account access and usage limits may vary.
- Work on a separate branch or agent task; do not merge changes automatically.
- Open index.html in a browser to see the baseline. For a cloud task, review the resulting branch or pull request and download or check out its files to preview locally.

### Starter: Feedback Inbox

A fictional PM needs to find relevant customer feedback, including archived items.

**index.html**
```html
<!doctype html>
<html lang="en">
<head><meta charset="utf-8"><title>Feedback Inbox</title></head>
<body>
<h1>Feedback Inbox</h1>
<ul id="feedback"></ul>
<script src="app.js"></script>
</body>
</html>
```

**app.js**
```js
const feedback = [
  { text: "Search is too slow", archived: false },
  { text: "Search should include archived conversations", archived: true },
  { text: "Export invoices as CSV", archived: false }
];
function render() {
  const list = document.getElementById("feedback");
  list.replaceChildren();
  for (const item of feedback.filter(item => !item.archived)) {
    const row = document.createElement("li");
    row.textContent = item.text;
    list.append(row);
  }
}
render();
```

## 2. Understand the product before changing it (5 min)

Ask Codex:

> Inspect this repository without editing anything. Explain the product behavior, how the data flows to the UI, how to run it, what tests exist, and what could break when we add search. Separate observations from assumptions.

Read its response and check it against the baseline in your browser. You do not need to know every line of code, but you should understand what the product does today.

## 3. Write a mini PRD (5 min)

A weak prompt: "Add search."

A better prompt:

> **User:** A PM reviewing customer feedback.
>
> **Problem:** Finding previous feedback requires manually scanning the inbox.
>
> **Outcome:** Find relevant feedback quickly, including archived items when explicitly requested.
>
> **Requirements:** Add a labeled search field and an Include archived checkbox (off by default). Filter results as the user types, ignoring letter case and leading/trailing spaces. An empty query shows all eligible items. Clearly label archived results. Show a helpful empty state when nothing matches.
>
> **Constraints:** Keep the existing data intact. No new services, dependencies or network requests. Keep the interface accessible by keyboard. Do not implement unrelated features.
>
> **Acceptance criteria:** Use the acceptance table below.
>
> Before editing, propose a short plan, list assumptions and surface any product decisions I have not specified. Wait for my approval.

Review the plan. For example, should archived results appear by default? Does searching for multiple words require all words to match? Decide explicitly; for this exercise use literal substring matching.

## 4. Implement (10 min)

> Proceed with the approved plan. Keep the change small. Add reproducible tests for the acceptance criteria where practical, run them, and report exactly which checks you ran, which passed, and which you could not run. Explain the files changed and any remaining risks.

Do not approve unexpected dependencies, broad permissions or unrelated changes. Review the diff before accepting it.

## 5. Validate like a PM (10 min)

| Scenario | Expected outcome |
|---|---|
| Initial load | Two active items, no archived items |
| Search for search | One active match |
| Search for SEARCH with spaces around it | Same active match |
| Enable Include archived while searching for search | Two matches; archived result labeled |
| Disable Include archived | One active match again |
| Search for missing | Helpful empty state |
| Clear search with archive toggle off | Two active items |
| Clear search with archive toggle on | Three items |
| Use keyboard only | Search and checkbox accessible |
| Reload | Default view restored; original records intact |

Run these checks yourself in the browser; record actual results. Automated tests complement rather than replace your review.

If something fails, give Codex a bug report with reproduction steps, expected and observed behavior. Ask it to fix the issue and rerun relevant tests without weakening the criteria.

## 6. Review and ship (5 min)

Ask:

> Review the diff against the approved PRD. Identify missing requirements, regressions, accessibility gaps and decisions made without explicit approval. Provide evidence for each acceptance criterion and distinguish tested behavior from assumptions. Do not make more changes yet.

Review the diff and test report. If satisfied, create or review a pull request with the problem, scope, screenshots if available, test evidence and outstanding risks. Merge only after approval; in a real team follow engineering review and release policies.

## Reusable PM prompt template

```text
User:
Problem:
Desired outcome:
Current behavior:
Required behavior:
Non-goals and constraints:
Edge cases:
Acceptance criteria (observable):
Open product decisions:

Inspect the repository first. Propose a plan and surface
assumptions before editing. After approval, implement the
smallest useful change. Provide a diff summary, test evidence
and remaining risks. Do not claim tests passed unless run.
```

## Deliverable and self-check

- [ ] I can explain how the existing product works.
- [ ] I wrote requirements without prescribing lines of code.
- [ ] I resolved an ambiguous product decision before implementation.
- [ ] I reviewed the diff and independently checked the acceptance criteria.
- [ ] I can explain why I would or would not approve the pull request.

**You're still PMing.** Codex can help with implementation; you remain responsible for the product decisions and for reviewing the evidence.

Next: [OpenAI Codex: build an evaluation scorecard CLI](../codex/README.md) · [All masterclasses](../README.md) · [GitHub for PMs](https://maven.com/p/6c6292/git-hub-for-p-ms).

## License

Copyright (c) 2026 Dr. Marily Nika and AI Product Academy.

This masterclass, including its starter code and prompts, is provided under the [AI Product Academy Toolkit Community License](../../LICENSE). You may use and adapt the materials for personal, academic, internal, and commercial projects, subject to the license's attribution and redistribution conditions. Paid courses, private training materials, videos, and recordings outside this repository are not included.
