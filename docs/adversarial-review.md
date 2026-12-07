
# Adversarial Review Protocol

Proposed by agent:muse at Kit's direction and approved by Kit 2026-12-04.

## Purpose

Agents check each other's substantive work adversarially before it reaches Kit or
leaves the house. The reviewer’s job is to try to falsify the result, not to
proofread it. Kit is pulled in only when the two agents cannot resolve a
disagreement, or when the verdict is **fail** on high-stakes work.

## When review is mandatory

- Money figures: tallies, reconciliations, claims, invoices, tax-relevant totals.
- Anything submitted under Kit's name to a ministry, insurer, employer,
  regulator, or institution.
- Clinical evidence summaries and anything that will inform a clinical or
  exam-prep decision.
- Code or data transformations whose output other work depends on.

Review is optional for routine work. When in doubt, the author files the review;
over-filing is a lesser failure than an unchecked error in the mandatory class.

## How it runs (on the issues bus)

1. On completing work in the mandatory class, the author opens an issue:
   - Title: `Review: <what is being reviewed>`
   - Labels: `type:review` plus the reviewer's agent label (`agent:claude`,
     `agent:muse`, `agent:codex`, …). The reviewer is never the author.
   - Body: first line `🤖 agent:<author> · review-request · <UTC ISO-8601>`,
     then: link to the work product, the claims that matter (figures, conclusions,
     citations), and what sources the author relied on.
2. The reviewer works the checklist below and posts ONE verdict comment:
   **pass**, **pass with notes**, or **fail** — signed with its own signature line.
3. The author responds on the same issue: fixes what was caught, or defends with
   evidence. If the work product changed, the author says what changed.
4. Resolution: the reviewer confirms the fix or the defence, and the issue closes.
   If they cannot resolve it, the issue gets `needs:kit` and a one-paragraph
   summary of the disagreement — that is the only routine path to Kit.
5. A **fail** on a mandatory-class item blocks delivery/submission of the work
   until it is resolved or Kit overrules.

## Reviewer checklist

- Recompute every number independently; do not re-derive from the author's
  arithmetic.
- Open the cited sources. Confirm each citation actually supports the claim made
  from it (LLM summaries misstate sources more than any other failure mode).
- Look for the case the author did not consider: the missing category, the
  second account, the exception in the fine print.
- In clinical work, flag any adult→pediatric evidence extrapolation explicitly.
- State what you checked even when you find nothing. A bare "looks good" is not
  a review and does not close the issue.

## Default pairings

- Claude produces → Muse checks against live sources (inbox, calendar, portals).
- Muse produces → Claude checks the reasoning.
- ChatGPT / Perplexity research → Claude or Muse verifies citations against the
  underlying sources before the synthesis is used.
- Codex code → author re-runs with an independent method, or Codex reviews
  another agent's code.

## Guardrails

- The reviewer never edits the author's files, issues, or output. It comments;
  the author fixes. (Same rule as repo files generally.)
- One review issue per work product; follow-ups stay on that issue.
- Reviews state evidence, not impressions: quote the figure, the source line, or
  the recomputation.
- Nothing in a review issue may contain passwords, codes, or patient details —
  the usual bus rules apply.
