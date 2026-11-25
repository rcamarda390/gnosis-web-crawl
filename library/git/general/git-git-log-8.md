---
title: "git git-log: History Simplification (cont. 3)"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-log
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git git-log: History Simplification (cont. 3)."
relates_to:
  - by-subject/git/general/git-git-log.md
  - by-subject/git/general/git-git-log-7.md
  - by-subject/git/general/git-git-log-9.md
---

# git git-log

> Source: https://git-scm.com/docs/git-log · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git git-log: History Simplification (cont. 3).

## History Simplification (cont. 3)

```
	  .-A---M---N---O---P---Q
	 /     /   /   /   /
	I     B   /   D   /
	 \   /   /   /   /
	  `-------------'
```

Compare to --full-history without rewriting above. Note that E was pruned away because it is TREESAME, but the parent list of P was rewritten to contain E's parent I. The same happened for C and N, and X, Y and Q.

In addition to the above settings, you can change whether TREESAME affects inclusion:

  --dense

Commits that are walked are included if they are not TREESAME to any parent.  --sparse

All commits that are walked are included.

Note that without --full-history, this still simplifies merges: if one of the parents is TREESAME, we follow only that one, so the other sides of the merge are never walked.   --simplify-merges

First, build a history graph in the same way that --full-history with parent rewriting does (see above).

Then simplify each commit C to its replacement C' in the final history according to the following rules:

-

Set C' to C.
-

Replace each parent P of C' with its simplification P'. In the process, drop parents that are ancestors of other parents or that are root commits TREESAME to an empty tree, and remove duplicates, but take care to never drop all parents that we are TREESAME to.
-

If after this parent rewriting, C' is a root or merge commit (has zero or >1 parents), a boundary commit, or !TREESAME, it remains. Otherwise, it is replaced with its only parent.

The effect of this is best shown by way of comparing to --full-history with parent rewriting. The example turns into:

```
	  .-A---M---N---O
	 /     /       /
	I     B       D
	 \   /       /
	  `---------'
```

Note the major differences in N, P, and Q over --full-history:

-

N's parent list had I removed, because it is an ancestor of the other parent M. Still, N remained because it is !TREESAME.
-

P's parent list similarly had I removed. P was then removed completely, because it had one parent and is TREESAME.
-

## History Simplification (cont. 4)

Q's parent list had Y simplified to X. X was then removed, because it was a TREESAME root. Q was then removed completely, because it had one parent and is TREESAME.

There is another simplification mode available:

  --ancestry-path[=<commit>]

Limit the displayed commits to those which are an ancestor of <commit>, or which are a descendant of <commit>, or are <commit> itself.

As an example use case, consider the following commit history:

```
	    D---E-------F
	   /     \       \
	  B---C---G---H---I---J
	 /                     \
	A-------K---------------L--M
```

A regular D..M computes the set of commits that are ancestors of M, but excludes the ones that are ancestors of D. This is useful to see what happened to the history leading to M since D, in the sense that "what does M have that did not exist in D". The result in this example would be all the commits, except A and B (and D itself, of course).

When we want to find out what commits in M are contaminated with the bug introduced by D and need fixing, however, we might want to view only the subset of D..M that are actually descendants of D, i.e. excluding C and K. This is exactly what the --ancestry-path option does. Applied to the D..M range, it results in:

```
		E-------F
		 \       \
		  G---H---I---J
			       \
				L--M
```

We can also use --ancestry-path=D instead of --ancestry-path which means the same thing when applied to the D..M range but is just more explicit.

If we instead are interested in a given topic within this range, and all commits affected by that topic, we may only want to view the subset of D..M which contain that topic in their ancestry path. So, using --ancestry-path=H D..M for example would result in:

```
		E
		 \
	      C---G---H---I---J
			       \
				L--M
```

Whereas --ancestry-path=K D..M would result in

```
		K---------------L--M
```

Before discussing another option, --show-pulls, we need to create a new example history.
