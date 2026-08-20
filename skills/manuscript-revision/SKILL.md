---
name: manuscript-revision
description: Use when applying critique findings (from `critic-loop`, a co-author, or peer reviewers) to a manuscript or protocol — reconciling conflicting feedback, tracking what was addressed versus consciously rejected, and keeping a revision record. Trigger phrases "apply these comments", "address the reviewer feedback", "revise the manuscript", "respond to reviewer 2". Takes `critic-loop`'s output as its typical input, but works equally for external peer-review comments.
---

# Manuscript revision

## The problem this solves

A pile of critique findings is not, on its own, a set of edits. Some
findings conflict with each other. Some are correct but out of scope for
this revision round. Some point at a real problem whose right fix isn't
the one the critic suggested. Applying findings mechanically, one by one,
in the order they arrived, produces a manuscript that's been through a
lot of edits and is not obviously better — and produces no record a
future editor or co-author can use to see what was decided and why.

## Procedure

1. **Group findings by the section or claim they touch**, not by which
   critic raised them. Two findings from different critics that touch the
   same paragraph should be resolved together, not as two independent
   edits that might conflict.
2. **For each finding, make an explicit disposition**, not just a diff:
   - *Fixed* — the edit made, and where.
   - *Rejected, with reason* — a correct-sounding finding can still be
     out of scope (e.g. a statistics critic suggesting a meta-analysis
     when the protocol pre-specified narrative synthesis) or based on a
     misunderstanding the critic didn't have context for. State the
     reason briefly; a silent rejection is indistinguishable from an
     overlooked finding to anyone reviewing the revision later.
   - *Deferred* — valid, but belongs in a later stage (e.g. a
     completeness finding that depends on a search not yet re-run).
3. **Resolve conflicts before editing, not while editing.** If the
   evidence critic wants a claim softened and the consistency critic
   wants it strengthened to match the protocol's stated objective, that's
   a real tension to think through, not two edits to apply in whatever
   order they were listed.
4. **Re-run empirical checks touched by the revision.** An edit that
   changes a claim's wording can change which citation supports it, or
   whether a number needs updating (see `empirical-integrity`) — a
   revision pass is exactly the moment previously-verified content
   silently drifts out of sync with its source.
5. **Keep a revision record**: findings, dispositions, and reasons, dated.
   For external peer review this doubles as the point-by-point response
   letter. For internal critique it's what lets the next `critic-loop`
   pass avoid re-litigating settled decisions.

## Anti-patterns

- Applying every finding as literally suggested without checking whether
  the suggested fix is actually correct — a critic's diagnosis can be
  right while its proposed fix introduces a new problem.
- Treating "rejected" findings as embarrassing and omitting them from the
  record — a documented, reasoned rejection is exactly the artifact that
  prevents the same finding from being re-raised (or re-missed) next
  round.
- Batch-accepting all findings from one critic and batch-rejecting all
  from another based on which critic "seems more reliable" this round,
  rather than evaluating each finding on its merits.
