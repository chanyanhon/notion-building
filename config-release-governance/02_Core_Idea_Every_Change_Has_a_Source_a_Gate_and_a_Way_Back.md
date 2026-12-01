# 2. Core Idea: Every Change Has a Source, a Gate and a Way Back

Navigation: Previous: [[1. Why Config Changes Hurt More Than Code Changes]] | [[Home]] | Next: [[3. The Config Layers and What Each One Needs]]

---

**Time:** 4 minutes.
**Say this:** "Before anybody pushes anything to a shared environment, three questions must have written answers. Which commit is this? What is there now? How do I get back? If one answer is missing, we do not push. Everything else in this series is a way to make those answers cheap."

## The idea

A config change is safe to ship when it has three things.

| Part | Meaning | What it looks like in this workspace |
|---|---|---|
| **Source** | One place the change comes from, with one owner | A commit on a named branch of the service repository: the clean checkout of the merged develop for DEV, of uat for UAT, and one pinned commit for production |
| **Gate** | A check, and a person who approves, before the next environment | The promotion check, the regression gate, the dry run, the user's approval and the read-back |
| **Way back** | A saved copy of what was there, and a tested way to put it back | A backup of the affected items taken just before the push; a restore from that backup; a code redeploy of the previous image |

The three are independent. A source without a gate is a push from a branch that nobody checked. A gate without a source is a check on something you cannot name. A way back without a source cannot be repeated.

## The three questions before any push

| Question | A good answer | A missing answer looks like |
|---|---|---|
| What is the source commit? | "The clean checkout of origin/develop, commit recorded in the case" | "The branch I was working on" (Case AK) |
| What is the current state? | "A backup of the affected items, taken today, with a hash" | "It should be the same as git" |
| How do I get back? | "Restore that backup, then read back and compare" | "I will push the old file again" (this needs the old file and ignores items the push created, see page 7) |

If you cannot answer one of them, the next action is to get the answer, not to push.

## The model in one diagram

```mermaid
flowchart LR
  S[Source: merged commit in git] --> G1{Gate: promotion check and approval}
  G1 -->|pass| B[Backup of the current items]
  B --> D[Dry run]
  D --> P[Push by the person with the login]
  P --> R[Read back and compare with the source]
  R -->|equal| V[Real job on that environment]
  R -->|different| W[Way back: restore the backup]
  V -->|fails| W
  V -->|ok| C[Record the evidence and close]
```

The diagram is the whole procedure. Pages 4, 5 and 6 fill in each box for DEV, UAT and production.

## Who may act

The shared rules of the workspace set an ask-before list: a push, a pull request, a database write, a deploy, a delete, a Jira comment or status change, an email, loading a scheduler. The assistant drafts; the user confirms.

| Action | Who does it | Rule |
|---|---|---|
| Prepare backup, dry run, comparison, report | The assistant, with the user's login | Read-only steps; allowed |
| Push config to DEV or UAT | The assistant after an explicit approval, or the user | The hook asks before any push script without a dry-run flag |
| Push or restore config in production | The user, in their own terminal | The release agent's Principle 4; a hook denies the agent running the production push, rollback and run-all scripts |
| Create a pull request | After approval | The pull-request script is a dry run unless confirmed |
| Decide release or no release | The user | The release agent records it in a decision log |

A typed confirmation word does not protect against an agent that can type it; that is why production writes are denied to the agent by a hook and not only guarded by a prompt. The hook is a second line of defence; the rule remains the first.

## Source, gate and way back in one real example

Case AK again. The source was a feature branch, which is the wrong source: it holds only that ticket's view of the files. The gate was missing: nothing compared the pushed payload with develop, so the flipped flag was not seen until later. The way back was a manual patch of the affected items; a backup taken immediately before the push would have turned it into a restore. After the case, the rule became part of the bug-fix procedure: push only from a clean checkout of the merged branch, one ticket at a time, with a backup immediately before and a read-back after.

## Rules, guidance and choices

| Kind | Example |
|---|---|
| Repository rule | The user runs the production push and restore; no push from a ticket worktree; a backup is pinned once per release |
| Series guidance | Answer the three questions in writing before every push, also in DEV |
| Demo choice | The demo's safe wrapper refuses a push unless the checkout is clean (SIMULATION) |

## What this model does not give you

It does not make a push atomic, it does not add versions to items, and it does not detect a hand edit made after your read-back. It makes the procedure repeatable and the evidence visible. The limits are on page 7.

## Key takeaways

1. Source, gate and way back are three separate things; a change needs all three.
2. Answer three questions in writing before any push: which commit, what is there now, how do I go back.
3. The source is a clean checkout of the merged branch, never a feature branch or a ticket worktree.
4. Production writes belong to the user; the assistant prepares and verifies read-only.
5. The model gives repeatability and evidence, not atomicity or versioning.

---

Related: [[1. Why Config Changes Hurt More Than Code Changes]] | [[4. The Three Environments and the Promotion Path]] | [[6. Pushing Config Safely: Backup, Dry-Run, Read-Back]] | [[Appendix E: Environment and Approval Rules]]

Navigation: Previous: [[1. Why Config Changes Hurt More Than Code Changes]] | [[Home]] | Next: [[3. The Config Layers and What Each One Needs]]
