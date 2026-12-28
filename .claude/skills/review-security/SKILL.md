---
name: review-security
description: Review a pull request's changes for security problems - unchecked input, injection, unsafe defaults.
---

# Security review

Review only the lines the pull request changes. Report a finding for each of these:

- Input from a request or caller used without validation.
- `eval`, `exec`, shell commands or SQL built from strings.
- Errors swallowed silently, or internal details returned to the caller.

For each finding give the file, the line, what can go wrong and the smallest fix.
