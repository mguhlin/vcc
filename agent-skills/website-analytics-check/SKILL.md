---
name: website-analytics-check
description: "Use for website analytics. Check GA4 and Search Console setup, catch duplicate events and test whether your site counts completed registrations, inquiries or purchases correctly."
license: CC-BY-4.0
---

# Website Analytics Check

Start with a question the site owner needs answered. For a workshop, “How many people reserved a seat?” and “How many pressed Register?” need different evidence.

## Identify the site and the outcome

Use the supplied domain, platform, intended audience, authorized access and top one to three goals. Ask only for missing details that change the work. Establish what the site records when each action succeeds. A saved registration, accepted inquiry, confirmed subscription or paid order can settle the question. A click alone cannot.

Review first. Make only requested, authorized changes. Keep existing consent choices, working forms and checkout intact. Never request passwords in chat. Work from redacted exports or a test plan when direct inspection is unavailable. A public page cannot prove account settings or receipt of an event.

## Trace measurement from source to report

1. Match the canonical domain and any hosted registration or checkout step to the correct account, Google Analytics 4 (GA4) property, web stream, measurement ID, time zone and currency. Separate test traffic, other sites and internal visits where possible.
2. Trace one page load through the theme or app, plugins, Google Tag Manager and any server events. Compare enhanced measurement with custom triggers. Identify duplicate senders before removing anything. Use Site Kit only for WordPress when appropriate. Avoid adding a second installation, an unnecessary tag manager or an ad connection.
3. Check the correct Google Search Console property, verified ownership, submitted sitemap, indexing of priority pages and any GA4 link. Record what each account actually shows. Treat changes to ownership, integrations or sitemap submissions as separate actions within the owner's authorization.
4. Map each goal to its success signal, event name, parameters, deduplication rule and source of truth. Keep page views, outbound clicks, scrolls, downloads, free lesson starts, carts and checkout starts separate from completions unless a particular action is itself the stated goal. Mark only agreed outcomes as key events. Distinguish inquiries, bookings, enrollments and sales.
5. For a purchase, use a confirmed order with a unique, stable, non-identifying transaction ID, value, currency and product details. Reuse that ID on a retry. Reconcile against the store. If an external service hides the result, report the handoff separately and mark completion unverified.

## Test one journey at a time

Use an approved sandbox, fictional records and a test device. Never charge a card, contact real customers or enroll someone as a test. Without a safe test route, return the steps for the owner. Check mobile and desktop. Respect consent and institutional restrictions, including when consent is declined. Avoid adding tracking to a student-facing service by default.

Inspect the outgoing request and, with access, [GA4 DebugView](https://support.google.com/analytics/answer/7201382?hl=en) and Realtime. Record each layer separately. Check page titles, URLs, query strings, referrers and payloads for names, emails, form text and personal identifiers. Exclude them. Do not copy sensitive payloads into the report.

| Workshop test | New confirmed registrations expected |
| --- | --- |
| Open the form, then leave | 0 |
| Submit an invalid form | 0 |
| Save one valid registration | 1 |
| Reload the confirmation or retry the same request | 0 |
| Save a different valid registration | 1 |

Compare distinct records with the events observed under the tested consent state. Investigate discrepancies before changing tags. Report blocked or delayed observations separately from zero events. Keep the registration system authoritative when analytics coverage is incomplete.

## Hand off a checklist

For each item give the source, expected result, observation, status (verified, issue, untested or not applicable), change made and next step. Show how to undo any change. Recheck after a fix. End with the highest-priority correction and a short list of verified metrics ready for reporting. Do not claim a recurring report is active from an audit.

See Google's guidance on [personal information](https://support.google.com/analytics/answer/6366371?hl=en) and [transaction IDs](https://support.google.com/analytics/answer/12313109?hl=en).

Miguel Guhlin · [Vibe-Coding Center](https://mguhlin.github.io/vcc/) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

## VCC source and reuse

Maintained source: https://mguhlin.github.io/vcc/skills/website-analytics-check/SKILL.md

Readable guide: https://mguhlin.github.io/vcc/guides/skills.html#website-analytics-check

VCC educational prose is CC BY 4.0. Attribute Miguel Guhlin and link to VCC; cited third-party material retains its own terms.

Credits and terms: https://mguhlin.github.io/vcc/CREDITS.md
