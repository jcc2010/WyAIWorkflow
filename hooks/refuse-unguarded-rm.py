#!/usr/bin/env python3
"""PreToolUse Bash: refuse a recursive rm (-r, -R or --recursive, before or after the targets; rm by any path,
behind \\, sudo, doas, command, builtin, exec, env, nice, nohup, time, timeout, stdbuf, ionice or xargs)
whose target is an unguarded variable, or the cwd, its parent, home or root (quoted, or followed by /*).
Heredoc bodies and single-quoted text are data (a file being written, a script for python, an issue title), so
they are skipped, unless the line feeds a shell (bash, sh, zsh, ssh; eval for quotes), where the text runs."""
import json, re, sys

# Words that run the next word as a command, with their options (nice -n 10, timeout 5, env FOO=1, xargs -I {}).
PREFIX = (r"""(?:\\?(?:sudo|doas|command|builtin|exec|env|nice|nohup|time|timeout|stdbuf|ionice|xargs)"""
          r"""(?:\s+(?:-[uIgknPLsCdEp]\s+(?!-)\S+|-\S+|\d\S*|[A-Za-z_]\w*=\S*))*\s+)*""")
RM = re.compile(r"""(?:^|[;&|(`\n'"]|\b(?:then|do|else)\b)\s*""" + PREFIX + r"""\\?(?:[\w.~-]*/)*rm\s+([^;&|\n`)]*)""")
HOMES = {'~', '$HOME', '${HOME}', '$PWD', '${PWD}', '.', '..', ''}


HEREDOC = re.compile(r"""(?<!<)<<-?(?!<)\s*(['"]?)([A-Za-z_][A-Za-z0-9_]*)\1""")
SHELL = re.compile(r"""(?:^|[\s;&|(])(?:bash|sh|zsh|ssh)\b""")


def heredoc_start(line):
    """The first <<WORD outside quotes and outside $((...)), or None (`echo "a <<EOF"`, `$((1<<N))`)."""
    for m in HEREDOC.finditer(line):
        q, arith, i, pre = None, 0, 0, line[:m.start()]
        while i < len(pre):
            c = pre[i]
            if q:
                q = None if c == q else q
                i += 2 if c == '\\' and q == '"' else 1
                continue
            if c in '\'"':
                q = c
            elif pre.startswith('$((', i):
                arith += 1; i += 2
            elif pre.startswith('))', i) and arith:
                arith -= 1; i += 1
            elif c == '\\':
                i += 1
            i += 1
        if not q and not arith:
            return m
    return None


def strip_heredocs(cmd):
    """Drop heredoc bodies (data), unless the heredoc feeds a shell. A body whose delimiter never comes is kept."""
    out, lines, i = [], cmd.split('\n'), 0
    while i < len(lines):
        line = lines[i]
        out.append(line)
        i += 1
        m = heredoc_start(line)
        if not m:
            continue
        delim, runs, body = m.group(2), bool(SHELL.search(line)), []
        while i < len(lines) and lines[i].strip() != delim:
            body.append(lines[i])
            i += 1
        if i == len(lines) or runs:
            out.extend(body)  # no delimiter: not a heredoc after all, so every later line is still checked
        if i < len(lines):
            out.append(lines[i])
            i += 1
    return '\n'.join(out)


def recursive(args):
    """-r/-R in any short-flag cluster or --recursive, before or after the operands, until `--`."""
    for a in args:
        if a == '--':
            return False
        if a == '--recursive' or (re.fullmatch(r'-[A-Za-z]+', a) and re.search('[rR]', a)):
            return True
    return False


def operands(args):
    out, ended = [], False
    for a in args:
        if not ended and a == '--':
            ended = True
        elif ended or not a.startswith('-'):
            out.append(a)
    return out


def bad_literal(a):
    """/, ~, ., .., $HOME, $PWD, quoted or not, alone or followed by /, /* or /.* (and a bare * or .*)."""
    t = a.strip('\'"')
    while True:
        u = re.sub(r'(/\.?\*|\.?\*|/)$', '', t)
        if u == t:
            break
        t = u
    return t in HOMES


QUOTED = re.compile(r"'[^']*'|\"(?:[^\"\\]|\\.)*\"")


def mask_data(cmd):
    """Blank single-quoted text on a line that runs no shell: `gh issue create -t 'rm -rf /* is allowed'` is data.
    On a line with bash, sh, zsh, ssh or eval the quoted text may run, so it stays."""
    def line(l):
        if SHELL.search(l) or re.search(r'\beval\b', l):
            return l
        return QUOTED.sub(lambda m: "''" if m.group(0)[0] == "'" else m.group(0), l)
    return '\n'.join(line(l) for l in cmd.split('\n'))


def check(cmd):
    for m in RM.finditer(mask_data(strip_heredocs(cmd))):
        args = m.group(1).split()
        if not recursive(args):
            continue
        for a in operands(args):
            if bad_literal(a):
                return f'rm -r of {a}'
            if '$' in a and ':?' not in a and not a.startswith("'"):
                return f'rm -r of {a}: an empty or failed variable would delete from the cwd. Write "${{VAR:?}}/..." instead'
    return None


if __name__ == '__main__':
    d = json.load(sys.stdin)
    why = check(d.get('tool_input', {}).get('command', ''))
    if why:
        print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse",
              "permissionDecision": "deny", "permissionDecisionReason": why}}))
