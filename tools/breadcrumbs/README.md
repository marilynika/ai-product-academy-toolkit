# Breadcrumbs

> **Go beyond this resource:** Join the [AI Product Management Bootcamp & Certification by AI Product Academy](https://maven.com/marily-nika/ai-pm-bootcamp) with Dr. Marily Nika to learn how to build, evaluate, and ship AI products through live instruction and hands-on projects. Connect with fellow AI builders in the [AI Product Academy community on Skool](https://www.skool.com/aiproductacademy).

**Turn your browser history into personal intelligence.** Rediscover dormant opportunities, emerging interests, related research trails and behavioral patterns.

A standalone, offline-first HTML tool by Dr. Marily Nika / AI Product Academy.

## Try it

1. Download [index.html](index.html) (click the file and use the download button), then open it in your browser.
2. Explore the fictional demo, or choose **Import history**.
3. In Google Takeout, select only Chrome, include Browser History, export and unzip the archive. Select the `History.json` file (not the complete ZIP).
4. Use the dates, opportunity filters, review status, and evidence sections. Export a summary JSON if you want to keep your findings.

No server, installation, account, API key, or external script is needed. Browser history is read locally into memory and is not uploaded or persisted; reload to discard it. The demo is synthetic. The downloaded report has no raw URL paths, search text or page titles, but still contains interests and domains — review it before sharing.

## What's inside

- **What your browsing suggests:** evidence-backed emerging, persistent and resurfacing topics.
- **Dormant opportunities:** potentially interesting external research destinations last seen before the selected period's end date. Filter and mark leads as pursue, resolved or dismissed.
- **Interest graph:** distinct active days per topic and earlier/later half comparisons.
- **Hidden connections:** same-day topic co-occurrences, not causal relationships.
- **Decision journeys:** ordered samples of dated topic evidence. Outcomes are unknown.
- **Things to explore:** hypothesis prompts from topic overlaps.
- **Behavioral patterns:** monthly active days, time-of-day events and 30-minute browsing episodes.

## Method and limitations

The v1 uses transparent, deterministic URL-domain and keyword heuristics. It is not an LLM or a psychological assessment. It can misclassify interest, miss niche topics and cannot prove intent, duration, purchases, applications, or decisions. Visit counts do not equal attention time. Active days and chronological specific evidence are proxies. Categories may overlap; transitions and rapid repeats may include redirects or automated activity. Dates are interpreted in the viewer's local time zone. The dormancy gap is relative to the latest event in the selected view, not the present wall-clock date. Sensitive/account-page titles and recognized secrets are suppressed as a best-effort measure, not a comprehensive privacy scrub.

An explicit user-approved semantic AI analysis could be a future extension; this version makes zero API calls.

## Data care

Do not add private History.json files, screenshots with personal history, account URLs or generated private reports to a public repository. All examples in this tool are fictional.

## License

Breadcrumbs is distributed under the [AI Product Academy Toolkit Community License](LICENSE), the same license that governs the Toolkit. You may use, modify and incorporate it into personal, academic, internal or commercial projects, subject to the license terms. Credit Dr. Marily Nika / AI Product Academy. This is a custom source-available license, not an OSI-approved open-source license.

## Development check

Run `node test.js` to smoke-test the inline analysis with fictional data. The test does not replace real-browser or accessibility testing.

---

> **Go beyond this resource:** Join the [AI Product Management Bootcamp & Certification by AI Product Academy](https://maven.com/marily-nika/ai-pm-bootcamp) with Dr. Marily Nika to learn how to build, evaluate, and ship AI products through live instruction and hands-on projects. Connect with fellow AI builders in the [AI Product Academy community on Skool](https://www.skool.com/aiproductacademy).
