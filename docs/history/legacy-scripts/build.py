#!/usr/bin/env python3
"""Chunk raw GitLab doc markdown into gnosis-mcp vault files.

ponytail: fence-aware H2/H3 greedy packer targeting 2-4KB files. Built for
this one batch (~10 source pages); if the vault grows to hundreds of pages,
this needs streaming/parallelism, not more hand-tuning.
"""
import re, os

RAW = "/tmp/gitlab-vault/raw"
OUT = "/tmp/gitlab-vault/vault/by-subject/gitlab"
TARGET_MAX = 4200
TODAY = "2026-09-02"
VERSION = "GitLab v18.11.11-ee"
TAGS_COMMON = ["gitlab-18.11"]

def fence_aware_split(text, heading_re):
    lines = text.split("\n")
    blocks, cur_heading, cur_lines, in_fence = [], None, [], False
    for line in lines:
        if line.strip().startswith("```"):
            in_fence = not in_fence
        if not in_fence and heading_re.match(line):
            blocks.append((cur_heading, "\n".join(cur_lines).strip("\n")))
            cur_heading, cur_lines = line, []
        else:
            cur_lines.append(line)
    blocks.append((cur_heading, "\n".join(cur_lines).strip("\n")))
    return blocks

def h2_blocks(text):
    return fence_aware_split(text, re.compile(r"^## "))

def h3_blocks(text):
    return fence_aware_split(text, re.compile(r"^### "))

def block_text(heading, body):
    parts = [p for p in (heading, body) if p]
    return ("\n\n".join(parts)).strip() + "\n"

def expand_oversized(heading, body):
    full = block_text(heading, body)
    if len(full) <= TARGET_MAX + 800:
        return [(heading, body)]
    sub = h3_blocks(body)
    if len(sub) <= 1:
        return [(heading, body)]
    out = []
    lead_heading, lead_body = sub[0]
    # text before first H3 stays under the parent H2 heading
    out.append((heading, lead_body))
    for h, b in sub[1:]:
        # promote H3 -> H2 so it stands as its own chunk heading
        out.append((h.replace("### ", "## ", 1), b))
    return out

def pack(blocks):
    chunks, cur, cur_len = [], [], 0
    for heading, body in blocks:
        t = block_text(heading, body)
        if cur and cur_len + len(t) > TARGET_MAX:
            chunks.append(cur); cur, cur_len = [], 0
        cur.append((heading, body)); cur_len += len(t)
    if cur:
        chunks.append(cur)
    return chunks

def slugify(s):
    s = s.lower()
    s = re.sub(r"[`*_]", "", s)
    s = re.sub(r"[^a-z0-9]+", "-", s)
    return s.strip("-")[:50]

def fm(title, category, tags, source_url, task, relates_to):
    tag_list = ", ".join(f'"{t}"' for t in tags)
    rel_list = ", ".join(f'"{r}"' for r in relates_to)
    return (f"---\ntitle: {title}\ncategory: {category}\naudience: agent\n"
            f"tags: [{tag_list}]\nsource_url: {source_url}\n"
            f"last_reviewed: {TODAY}\nverified_against: {VERSION}\n"
            f"task: {task}\nrelates_to: [{rel_list}]\n---\n\n")

def chunk_title(heading, fallback):
    if heading:
        return heading.lstrip("#").strip().split(" [Permalink]")[0].strip()
    return fallback

def write(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w").write(content)
    return len(content)

SURVEY_NOISE = re.compile(
    r"^/\s*$\n+^Help us learn about your current experience.*$\n+^\* \* \*\s*$\n*",
    re.M)

PERMALINK = re.compile(r"[ \t]*\[Permalink\]\([^)]*\)[ \t]*")

def clean(text):
    text = SURVEY_NOISE.sub("", text)
    text = text.replace("Was this page helpful?YesNo", "")
    text = PERMALINK.sub("", text)
    text = re.sub(r"\\([#|.])", r"\1", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip("\n")

def convert(src_file, source_url, page_title, base_slug, category, tags, task_verb,
            relates_to_extra=None):
    """Split one source page into 1+ vault files under OUT/<category>/."""
    text = clean(open(os.path.join(RAW, src_file)).read())
    blocks = h2_blocks(text)
    preamble_heading, preamble_body = blocks[0]  # H1 + tier/offering + intro
    real = blocks[1:]
    expanded = []
    for h, b in real:
        expanded.extend(expand_oversized(h, b))
    chunks = pack(expanded)

    if not chunks:
        # page has no H2 sections (e.g. secrets.md) -- preamble alone is the content
        chunks = [[]]

    files_written = []
    n = len(chunks)
    for i, chunk in enumerate(chunks):
        first_heading = chunk[0][0] if chunk else None
        title = page_title if i == 0 else chunk_title(first_heading, page_title)
        if i == 0:
            body = block_text(preamble_heading, preamble_body) + "\n" + "\n".join(
                block_text(h, b) for h, b in chunk)
            slug = base_slug
        else:
            body = "\n".join(block_text(h, b) for h, b in chunk)
            sub = slugify(title)
            slug = f"{base_slug}-{sub}" if sub else f"{base_slug}-part{i+1}"
        content = fm(title, category, tags + TAGS_COMMON, source_url,
                     f"{task_verb} {title.lower()}.",
                     relates_to_extra or []) + body.strip() + "\n"
        path = os.path.join(OUT, category, f"{slug}.md")
        size = write(path, content)
        files_written.append((slug, title, size))
    return files_written

def clean_heading_text(h):
    if not h:
        return ""
    h = h.lstrip("#").strip()
    h = re.sub(r"\s*\[Permalink\]\([^)]*\)\s*", "", h).strip()
    return h

def convert_release_notes():
    """Release notes: H2 = feature category, H3 = individual feature. Each
    output file groups the H3 items of one H2 category, promoted to H2s,
    packed to the size target. Notable Contributor / Related topics H2s
    (not administration-relevant content) are dropped."""
    src_file = "release-notes-18-11.md"
    source_url = "https://docs.gitlab.com/releases/18/gitlab-18-11-released/"
    text = clean(open(os.path.join(RAW, src_file)).read())
    blocks = h2_blocks(text)
    skip_categories = {"This month’s Notable Contributor: Rinku C", "Related topics"}

    manifest = []
    for h2_heading, h2_body in blocks:
        cat_title = clean_heading_text(h2_heading)
        if not cat_title or cat_title in skip_categories:
            continue
        items = h3_blocks(h2_body)
        # first element of items is text before first H3 (intro line, usually empty)
        real_items = [(h, b) for h, b in items if h]
        expanded = []
        for h, b in real_items:
            expanded.extend(expand_oversized(h.replace("### ", "## ", 1), b))
        chunks = pack(expanded)
        base_slug = f"release-18-11-{slugify(cat_title)}"
        n = len(chunks)
        for i, chunk in enumerate(chunks):
            body = "\n".join(block_text(h, b) for h, b in chunk)
            title = f"GitLab 18.11: {cat_title}" if n == 1 else \
                f"GitLab 18.11: {cat_title} ({i+1}/{n})"
            slug = base_slug if n == 1 else f"{base_slug}-{i+1}"
            content = fm(title, "release-notes", ["release-notes"] + TAGS_COMMON,
                         source_url,
                         f"Summarize GitLab 18.11 {cat_title.lower()} changes.",
                         []) + body.strip() + "\n"
            path = os.path.join(OUT, "release-notes", f"{slug}.md")
            size = write(path, content)
            manifest.append((slug, title, size))
    return manifest

if __name__ == "__main__":
    manifest = []
    manifest += convert_release_notes()

    manifest += convert(
        "gitlab_sshd.md",
        "https://docs.gitlab.com/administration/operations/gitlab_sshd/",
        "gitlab-sshd", "gitlab-sshd", "maintain",
        ["ssh", "gitlab-shell"], "Configure",
        ["gitlab-sshd-ssh-certificates", "fast-ssh-key-lookup", "ssh-certificates"])

    manifest += convert(
        "fast_ssh_key_lookup.md",
        "https://docs.gitlab.com/administration/operations/fast_ssh_key_lookup/",
        "Fast lookup of SSH keys", "fast-ssh-key-lookup", "maintain",
        ["ssh", "performance", "geo"], "Configure",
        ["gitlab-sshd", "ssh-certificates"])

    manifest += convert(
        "filesystem_benchmarking.md",
        "https://docs.gitlab.com/administration/operations/filesystem_benchmarking/",
        "File system performance benchmarking", "filesystem-benchmarking", "maintain",
        ["performance", "nfs", "gitaly"], "Benchmark",
        [])

    manifest += convert(
        "gitlab_sshd_ssh_certificates.md",
        "https://docs.gitlab.com/administration/operations/gitlab_sshd_ssh_certificates/",
        "Instance-level SSH certificates with gitlab-sshd", "gitlab-sshd-ssh-certificates",
        "maintain", ["ssh", "gitlab-shell", "certificates"], "Configure",
        ["gitlab-sshd", "ssh-certificates"])

    manifest += convert(
        "migrate_to_subdomain.md",
        "https://docs.gitlab.com/administration/operations/migrate_to_subdomain/",
        "Migrate from a relative URL to a subdomain", "migrate-to-subdomain", "maintain",
        ["url", "migration"], "Migrate",
        [])

    manifest += convert(
        "moving_repositories.md",
        "https://docs.gitlab.com/administration/operations/moving_repositories/",
        "Moving repositories managed by GitLab", "moving-repositories", "maintain",
        ["gitaly", "repositories", "migration"], "Move",
        [])

    manifest += convert(
        "rails_console.md",
        "https://docs.gitlab.com/administration/operations/rails_console/",
        "Rails console", "rails-console", "maintain",
        ["rails", "troubleshooting", "active-record"], "Use",
        [])

    manifest += convert(
        "ssh_certificates.md",
        "https://docs.gitlab.com/administration/operations/ssh_certificates/",
        "User lookup with the OpenSSH AuthorizedPrincipalsCommand", "ssh-certificates",
        "maintain", ["ssh", "openssh", "certificates"], "Configure",
        ["gitlab-sshd-ssh-certificates", "fast-ssh-key-lookup"])

    manifest += convert(
        "puma.md",
        "https://docs.gitlab.com/administration/operations/puma/",
        "Configure the bundled Puma instance of the GitLab package", "puma", "maintain",
        ["puma", "performance", "web-server"], "Configure",
        [])

    manifest += convert(
        "ci_index.md",
        "https://docs.gitlab.com/ci/",
        "Get started with GitLab CI/CD", "ci-get-started", "ci-cd",
        ["ci-cd", "pipelines", "getting-started"], "Understand",
        ["pipelines", "jobs", "runners", "variables", "components"])

    manifest += convert(
        "pipelines.md",
        "https://docs.gitlab.com/ci/pipelines/",
        "CI/CD pipelines", "pipelines", "ci-cd",
        ["ci-cd", "pipelines"], "Configure",
        ["ci-get-started", "jobs"])

    manifest += convert(
        "jobs.md",
        "https://docs.gitlab.com/ci/jobs/",
        "CI/CD Jobs", "jobs", "ci-cd",
        ["ci-cd", "jobs"], "Configure",
        ["pipelines", "runners"])

    manifest += convert(
        "runners.md",
        "https://docs.gitlab.com/ci/runners/",
        "Runners", "runners", "ci-cd",
        ["ci-cd", "runners"], "Understand",
        ["jobs"])

    manifest += convert(
        "variables.md",
        "https://docs.gitlab.com/ci/variables/",
        "CI/CD variables", "variables", "ci-cd",
        ["ci-cd", "variables"], "Configure",
        ["ci-get-started", "secrets"])

    manifest += convert(
        "environments.md",
        "https://docs.gitlab.com/ci/environments/",
        "Environments", "environments", "ci-cd",
        ["ci-cd", "environments", "deployments"], "Configure",
        ["pipelines", "variables"])

    manifest += convert(
        "caching.md",
        "https://docs.gitlab.com/ci/caching/",
        "Caching in GitLab CI/CD", "caching", "ci-cd",
        ["ci-cd", "caching", "performance"], "Configure",
        ["jobs"])

    manifest += convert(
        "components.md",
        "https://docs.gitlab.com/ci/components/",
        "CI/CD components", "components", "ci-cd",
        ["ci-cd", "components", "reuse"], "Create and use",
        ["ci-get-started"])

    manifest += convert(
        "secrets.md",
        "https://docs.gitlab.com/ci/secrets/",
        "Use external secrets in CI/CD", "secrets", "ci-cd",
        ["ci-cd", "secrets", "security"], "Configure",
        ["variables"])

    manifest += convert(
        "debugging.md",
        "https://docs.gitlab.com/ci/debugging/",
        "Debugging CI/CD pipelines", "debugging", "ci-cd",
        ["ci-cd", "troubleshooting", "debugging"], "Debug",
        ["pipelines", "variables"])

    manifest += convert(
        "quick_start.md",
        "https://docs.gitlab.com/ci/quick_start/",
        "Tutorial: Create and run your first GitLab CI/CD pipeline", "quick-start",
        "ci-cd", ["ci-cd", "tutorial", "getting-started"], "Create",
        ["ci-get-started", "pipelines"])

    for slug, title, size in manifest:
        print(f"{size:6d}  {slug}.md  ({title})")
    print(f"\n{len(manifest)} files written")
