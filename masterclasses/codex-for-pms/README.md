# Codex for PMs 101: You're still PMing

> **Go beyond this resource:** Join the [AI Product Management Bootcamp & Certification by AI Product Academy](https://maven.com/marily-nika/ai-pm-bootcamp) with Dr. Marily Nika to learn how to build, evaluate, and ship AI products through live instruction and hands-on projects. Connect with fellow AI builders in the [AI Product Academy community on Skool](https://www.skool.com/aiproductacademy).

By [Dr. Marily Nika](../../ABOUT.md) · [AI Product Academy](https://aiproductacademy.com)

A hands-on masterclass for product managers. No coding experience required.

You'll use Codex to add a feature to a simple product, from requirements to review.

## 1. Set up

- Create a practice repository on GitHub.
- Add the two starter files below.
- Open [Codex](https://chatgpt.com/codex), connect GitHub and select your repository, or use Codex locally.
- Open `index.html` in your browser to see the starting product.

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

## 2. Understand the product

Ask Codex:

> Explain how this product works, how to run it and what could break if we add search. Don't change anything yet.

## 3. Define and build a feature

Instead of saying "add search," give Codex a mini PRD:

> Add search to the feedback inbox so PMs can find customer feedback quickly.
>
> - Filter as the user types, ignoring case and surrounding spaces.
> - Add an Include archived checkbox, off by default.
> - Label archived results and show an empty state if nothing matches.
> - Keep the existing data intact. No new dependencies.
>
> Propose a plan and ask me about any unclear product decisions before implementing.

Review the plan, resolve open decisions, then ask Codex to implement the feature and run relevant tests. For this exercise, use literal substring matching.

## 4. Test and review

Open the updated product in your browser.

| Test | Expected result |
|---|---|
| Search for "search" | One active result |
| Turn on Include archived | Two results; archived item labeled |
| Search for "missing" | Empty state |
| Clear search, archive toggle off | Two active items |

Ask Codex:

> Review the changes against my requirements. What did you test, what is missing, and what decisions did you make on my behalf?

Review the diff and test results before approving or merging the pull request.

**You're still PMing.** Codex helps with implementation. You decide what to build and whether it is ready.

[All masterclasses](../README.md) · [GitHub for PMs](https://maven.com/p/6c6292/git-hub-for-p-ms)

## License

© 2026 Dr. Marily Nika and AI Product Academy. [Community License](../../LICENSE).

---

> **Go beyond this resource:** Join the [AI Product Management Bootcamp & Certification by AI Product Academy](https://maven.com/marily-nika/ai-pm-bootcamp) with Dr. Marily Nika to learn how to build, evaluate, and ship AI products through live instruction and hands-on projects. Connect with fellow AI builders in the [AI Product Academy community on Skool](https://www.skool.com/aiproductacademy).
