---
title: "git git-rebase: MERGE STRATEGIES (cont. 1)"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-rebase
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git git-rebase: MERGE STRATEGIES (cont. 1)."
relates_to:
  - by-subject/git/general/git-git-rebase.md
  - by-subject/git/general/git-git-rebase-9.md
  - by-subject/git/general/git-git-rebase-11.md
---

# git git-rebase

> Source: https://git-scm.com/docs/git-rebase · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git git-rebase: MERGE STRATEGIES (cont. 1).

## MERGE STRATEGIES (cont. 1)

This is the opposite of ours; note that, unlike ours, there is no theirs merge strategy to confuse this merge option with.  ignore-space-change  ignore-all-space  ignore-space-at-eol  ignore-cr-at-eol

Treats lines with the indicated type of whitespace change as unchanged for the sake of a three-way merge. Whitespace changes mixed with other changes to a line are not ignored. See also [git-diff[1] ](/docs/git-diff) -b, -w, --ignore-space-at-eol, and --ignore-cr-at-eol.

-

If their version only introduces whitespace changes to a line, our version is used;
-

If our version introduces whitespace changes but their version includes a substantial change, their version is used;
-

Otherwise, the merge proceeds in the usual way.     renormalize

This runs a virtual check-out and check-in of all three stages of any file which needs a three-way merge. This option is meant to be used when merging branches with different clean filters or end-of-line normalization rules. See "Merging branches with differing checkin/checkout attributes" in [gitattributes[5] ](/docs/gitattributes) for details.  no-renormalize

Disables the renormalize option. This overrides the merge.renormalize configuration variable.  find-renames[=<n>]

Turn on rename detection, optionally setting the similarity threshold. This is the default. This overrides the merge.renames configuration variable. See also [git-diff[1] ](/docs/git-diff) --find-renames.  rename-threshold=<n>

Deprecated synonym for find-renames=<n>.  no-renames

Turn off rename detection. This overrides the merge.renames configuration variable. See also [git-diff[1] ](/docs/git-diff) --no-renames.  histogram

Deprecated synonym for diff-algorithm=histogram.  patience

Deprecated synonym for diff-algorithm=patience.  diff-algorithm=(histogram|minimal|myers|patience)

## MERGE STRATEGIES (cont. 2)

Use a different diff algorithm while merging, which can help avoid mismerges that occur due to unimportant matching lines (such as braces from distinct functions). See also [git-diff[1] ](/docs/git-diff) --diff-algorithm. Note that ort defaults to diff-algorithm=histogram, while regular diffs currently default to the diff.algorithm config setting.  subtree[=<path>]

This option is a more advanced form of subtree strategy, where the strategy makes a guess on how two trees must be shifted to match with each other when merging. Instead, the specified path is prefixed (or stripped from the beginning) to make the shape of two trees to match.     recursive

This is now a synonym for ort. It was an alternative implementation until v2.49.0, but was redirected to mean ort in v2.50.0. The previous recursive strategy was the default strategy for resolving two heads from Git v0.99.9k until v2.33.0.  resolve

This can only resolve two heads (i.e. the current branch and another branch you pulled from) using a 3-way merge algorithm. It tries to carefully detect criss-cross merge ambiguities. It does not handle renames.  octopus

This resolves cases with more than two heads, but refuses to do a complex merge that needs manual resolution. It is primarily meant to be used for bundling topic branch heads together. This is the default merge strategy when pulling or merging more than one branch.  ours

This resolves any number of heads, but the resulting tree of the merge is always that of the current branch head, effectively ignoring all changes from all other branches. It is meant to be used to supersede old development history of side branches. Note that this is different from the -Xours option to the ort merge strategy.  subtree

This is a modified ort strategy. When merging trees A and B, if B corresponds to a subtree of A, B is first adjusted to match the tree structure of A, instead of reading the trees at the same level. This adjustment is also done to the common ancestor tree.
