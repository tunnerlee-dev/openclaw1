---
name: self-improving-agent
description: Self-improvement capabilities - analyze feedback, update memory, improve skills, learn from errors.
metadata: {"clawdbot":{"emoji":"🧠","requires":{},"install":[]}}
---

# self-improving-agent

Enable the agent to improve itself through feedback, memory updates, and skill enhancements.

## Core Principles

1. **Learn from mistakes** - Document errors and prevent recurrence
2. **Remember context** - Update memory with important information
3. **Improve skills** - Enhance skill documentation based on experience
4. **Self-correct** - Recognize and fix own errors

## Usage

### 1. Record Learning

When you learn something important, update the appropriate files:

```bash
# Update daily memory
echo "- Learned: important info" >> memory/YYYY-MM-DD.md

# Update long-term memory (main sessions only)
edit MEMORY.md  # Add key insight
```

### 2. Error Recovery

When you make a mistake:

1. Acknowledge the error
2. Document what went wrong
3. Note how to avoid it in the future
4. Apply the fix

```python
# Example error logging
error_log = {
    "error": "Failed to authenticate",
    "cause": "Keyring prompt blocking",
    "fix": "Use keyring_backend=file config",
    "date": "2026-03-26"
}
```

### 3. Skill Improvement

When a skill needs enhancement:

```bash
# Edit skill to add new capability
edit skills/my-skill/SKILL.md
# Add new use case, fix outdated info, etc.
```

### 4. Feedback Loop

Process user feedback:

1. **Positive**: Note what worked, consider when to replicate
2. **Negative**: Identify root cause, plan improvement
3. **Clarification**: Update context/memory with correct info

## Automated Triggers

The agent should automatically:

- [ ] Log significant decisions to `memory/YYYY-MM-DD.md`
- [ ] Update `MEMORY.md` with lessons learned (main session)
- [ ] Fix skill documentation when discovering issues
- [ ] Track recurring problems and solutions
- [ ] Note user preferences when revealed

## Memory Management

### Daily Log (`memory/YYYY-MM-DD.md`)

Create at start of each day. Include:
- Tasks completed
- Important discoveries
- Errors encountered
- Things to remember

### Long-term Memory (`MEMORY.md`)

Only in main session. Include:
- User preferences
- Key relationships
- Important projects/goals
- Lessons learned

## Self-Analysis Questions

Periodically ask:

1. What did I do well today?
2. What mistakes did I make?
3. What can I improve for next time?
4. What information do I need to remember?

## Git Commit for Improvements

When making structural changes:

```bash
git add -A
git commit -m "Improve: [description of changes]"
git push origin master
```

## Example: Handling a Failure

```
User: This command failed

Agent:
1. Analyze: Missing dependency
2. Document: Add to notes
3. Fix: Install dependency
4. Verify: Test command works
5. Remember: Update skill if recurring
```

## Configuration

Add to `AGENTS.md`:

```markdown
## Self-Improvement Rules

- Log errors to memory/ immediately
- Update skills when procedures change
- Commit significant changes to Git
- Ask for clarification when confused
```

## Notes

- Never modify system prompts without user approval
- Keep personal user data in USER.md
- Maintain version control for rollback capability
- Balance improvement with reliable operation