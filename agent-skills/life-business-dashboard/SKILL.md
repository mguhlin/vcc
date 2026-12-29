---
name: life-business-dashboard
description: "Use for productivity. Start with a short interview, then build an interactive dashboard for goals, daily tasks, finances, projects, habits and weekly progress."
license: CC-BY-4.0
---

# Life & Business Dashboard

Help someone decide what deserves attention today and what to change next week.

## Interview first

Start with a short conversation. Ask only unanswered questions, in small groups. Offer examples and let the user say “choose for me.” Wait for answers before designing or coding. Ask about categories and preferences. Never ask for passwords, bank details, private client records or identifiable student data.

1. When you open this dashboard tomorrow morning, what do you want to know first? What would make Friday feel successful?
2. Which parts of your life and work belong here? Would you like separate views, one combined view or both? Which sections should stay private or be hidden?
3. What goal and project would you like to follow? How do you decide a task is urgent or a milestone is complete?
4. Would a spending limit, income and expenses, unpaid invoices or something else help you manage money? Which currency and reporting period should I use?
5. What habits do you want to practice, on which days, and when does your week begin? What would you like to review each week?
6. Where will you use this most? Ask about preferred tools, device, style, accessibility, shared screens, offline access and whether changes must sync.

Summarize the user's priorities and any defaults in a few sentences. Resolve conflicting requirements before building. For example, explain that a local file alone cannot sync two devices. Respect an existing workflow. If no platform is specified, deliver one self-contained HTML file with embedded CSS and JavaScript.

## Build around a daily decision

Lead with the priority the user named. Provide quick entry and clear navigation. For a combined dashboard, label records Personal or Business and offer an All view. Apply the selected scope to totals and lists. Make each section editable and honor requested omissions.

- **Goals** — Record the outcome, target date, current value and target in the same units. Link a next action. Show milestones for qualitative goals.
- **Daily tasks** — Add, edit, complete, reopen and reschedule tasks. Distinguish overdue work from today's priorities. Keep completed items available for review.
- **Finances** — Record money in and out by date and category. Show the period and currency. Calculate net cash from received income minus paid expenses. Keep pending invoices separate. Offer a hide-amounts control for shared screens, including charts.
- **Projects** — Show status, next milestone, due date and any blocker. Link existing tasks so checking one off updates both views.
- **Habits** — Let users check and undo scheduled dates. Show completed opportunities out of those scheduled so far. Exclude future and unscheduled days.
- **Weekly progress** — Display the week’s dates, completed tasks by completion date, goal changes, habit results and financial summary. Let users record a win, a snag and one next step. Carry a chosen task forward without duplicating it.

For example, a workshop facilitator might set a goal of booking four sessions, link a project called “Family literacy night,” and make “Send the outline” today's first task. Sending the outline counts as a completed task. Only a confirmed booking moves the goal.

## Keep it easy to use and maintain

Use readable type, generous spacing, consistent labels and one accent color. Stack sections on phones. Support keyboard navigation, visible focus, labeled inputs, clear errors and text equivalents for charts. Explain empty states with an action such as “Add your first task.” Show “No scheduled days” for an empty habit denominator.

Start blank with optional fictional demo data kept separate. Never embed private records in shared code. Default to local operation without trackers or external services. Explain where records live and who can access them. Browser storage can be cleared and may be unavailable. Warn if saving fails. Provide JSON export and validated restore with a preview before replacement. Treat imported values as text, reject malformed records and preserve existing data on failure. Offer undo or confirmation for deletion. Keep backups private.

## Verify and deliver

Test the chosen platform with fictional records. Check phone and desktop layouts, keyboard use, reload, backup and restore. Confirm that:

- Completing one linked task updates both views and counts once in the correct week. Reopening reverses it.
- Receiving 500 and paying 125 shows 375 net. A pending invoice leaves that total unchanged.
- Two check-ins on three scheduled days show 2 of 3. Switching views excludes unrelated records.
- Hiding amounts removes them from summaries and chart labels. Invalid imports leave saved work intact.

Deliver the working dashboard, brief opening and backup instructions, and a summary of tests run and any limitations. If the environment cannot create a file, provide complete runnable source and instructions. Never claim untested features work.

Miguel Guhlin · [Vibe-Coding Center](https://mguhlin.github.io/vcc/) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

## VCC source and reuse

Maintained source: https://mguhlin.github.io/vcc/skills/life-business-dashboard/SKILL.md

Readable guide: https://mguhlin.github.io/vcc/guides/skills.html#life-business-dashboard

VCC educational prose is CC BY 4.0. Attribute Miguel Guhlin and link to VCC; cited third-party material retains its own terms.

Credits and terms: https://mguhlin.github.io/vcc/CREDITS.md
