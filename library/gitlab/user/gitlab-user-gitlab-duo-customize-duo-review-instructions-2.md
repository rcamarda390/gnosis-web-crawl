---
title: "Customize review instructions for GitLab Duo: Configure custom review instructions for a project (cont. 1)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_duo/customize_duo/review_instructions
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Customize review instructions for GitLab Duo: Configure custom review instructions for a project (cont. 1)."
relates_to:
  - by-subject/gitlab/user/gitlab-user-gitlab-duo-customize-duo-review-instructions.md
  - by-subject/gitlab/user/gitlab-user-gitlab-duo-customize-duo-review-instructions-3.md
---

# Customize review instructions for GitLab Duo

> Source: https://docs.gitlab.com/user/gitlab_duo/customize_duo/review_instructions · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Customize review instructions for GitLab Duo: Configure custom review instructions for a project (cont. 1).

## Configure custom review instructions for a project (cont. 1)

   ```yaml
   instructions:
     - name: Ruby Style Guide
       fileFilters:
         - "*.rb"           # Ruby files in the root directory
         - "lib/**/*.rb"    # Ruby files in lib and its subdirectories
         - "!spec/**/*.rb"  # Exclude test files
       instructions: |
         1. Ensure all methods have proper documentation
         2. Follow Ruby style guide conventions
         3. Prefer symbols over strings for hash keys

     - name: TypeScript Source Files
       fileFilters:
         - "**/*.ts"        # Typescript files in any directory
         - "!**/*.test.ts"  # Exclude test files
         - "!**/*.spec.ts"  # Exclude spec files
       instructions: |
         1. Ensure proper TypeScript types (avoid 'any')
         2. Follow naming conventions
         3. Document complex functions

     - name: All Files Except Tests
       fileFilters:
         - "!**/*.test.*"   # Exclude all test files
         - "!**/*.spec.*"   # Exclude all spec files
         - "!test/**/*"     # Exclude test directories
         - "!spec/**/*"     # Exclude spec directories
       instructions: |
         1. Follow consistent code style
         2. Add meaningful comments for complex logic
         3. Ensure proper error handling

     - name: Test Coverage
       fileFilters:
         - "spec/**/*_spec.rb" # Ruby test files in spec directory
       instructions: |
         1. Test both happy paths and edge cases
         2. Include error scenarios
         3. Use shared examples to reduce duplication

     - name: All Files
       fileFilters:
         - "**/*"   # All files in the repository
       instructions: |
         1. Explain the "why" behind each suggestion
   ```

   For glob syntax examples, see the
   file pattern reference.

## Configure custom review instructions for a project (cont. 2)

1. Optional: Add a [Code Owners](https://docs.gitlab.com/user/project/codeowners/_index.md) entry to
   protect changes to the mr-review-instructions.yaml file.
   Replace <owner> and <reviewer> with the usernames of the people
   who should approve any changes:

   ```plaintext
   [GitLab Duo]
   .gitlab/duo @<owner> @<reviewer>
   ```

1. [Create a merge request](https://docs.gitlab.com/user/project/merge_requests/creating_merge_requests.md)
   to review and merge the changes:

   - GitLab Duo automatically applies your custom instructions when the file
     patterns match.
   - Multiple instruction groups can apply to a single file.
   - For review comments triggered by your custom instructions, GitLab Duo uses this format:

     ```plaintext
     According to custom instructions in '[instruction_name]': [feedback comments]
     ```

     The instruction_name value corresponds to the name property from your
     .gitlab/duo/mr-review-instructions.yaml file. Standard GitLab Duo comments
     do not use this format.
     <br><br>
     If GitLab Duo does not find any issues, it leaves a review summary comment. Custom
     instructions do not apply to this summary comment.
1. Optional:
   - Review the feedback and refine your instructions as needed.
   - Test the patterns to ensure they match the intended files.
