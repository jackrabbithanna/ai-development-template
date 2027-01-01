#!/usr/bin/env python3
"""A Claude Code PreToolUse hook that holds subagents to the rules in docs/development/agent-brief.md.

It checks calls made by subagents only. The lead's own calls and what the user types always pass. It catches a rule
forgotten during a long run. It is no sandbox: it does not look inside a script that an agent writes and runs, and it lets
through what it cannot parse. Adjust the lists below to the project, then try it:  guard.py --try 'git stash'
"""
import json
import os
import re
import shlex
import sys
import tempfile

PLANS = 'docs/development'  # only the lead edits these pages
AGENTS = 'package-'  # the agents that may not edit them, by the start of their name
SCRATCH = ('/tmp/', '/var/tmp/', '/private/tmp/', tempfile.gettempdir().rstrip('/') + '/')  # git is free to work here
PRIVATE = re.compile(  # files no subagent opens: add the project's own
    r'((~|\$\{?HOME\}?|/home/[^/]+|/Users/[^/]+|/root)/(\.ssh|\.aws|\.gnupg|\.kube|\.config/gh|\.config/gcloud)(/|$)'
    r'|(~|\$\{?HOME\}?|/home/[^/]+|/Users/[^/]+|/root)/\.(netrc|pypirc|npmrc|git-credentials)$'
    r'|(.*/)?\.env(\.(local|production|staging))?$)')
READS = {  # git's subcommands that change nothing
    'status', 'diff', 'show', 'log', 'grep', 'blame', 'annotate', 'ls-files', 'ls-tree', 'ls-remote', 'cat-file', 'rev-parse',
    'rev-list', 'describe', 'shortlog', 'archive', 'check-ignore', 'check-attr', 'merge-base', 'name-rev', 'for-each-ref',
    'show-ref', 'version', 'help', 'whatchanged', 'count-objects', 'var', 'diff-tree', 'diff-index', 'diff-files', 'cherry',
    'range-diff', 'merge-tree', 'show-branch', 'fsck', 'verify-commit', 'get-tar-commit-id', 'stripspace', 'patch-id', 'init'}
GIT = 'A subagent changes nothing in git: the lead commits. Leave the change in the tree and say it in your report. ' \
      'To see an older text: git show HEAD:path, or git diff.'
KILL = 'End only an exact PID that you started: kill PID. Never pkill, killall, a process group, PID 0 or -1.'
HOST = 'This changes the user\'s machine or session, which a subagent never does. If the work needs it, stop and say so in your report.'
SEND = 'This publishes or changes something outside this machine, which a subagent never does. Say in your report what should be sent.'
KEYS = 'This file may hold credentials. Subagents do not open it. Use a synthetic value, or say in your report what you need.'
DOCS = f'The lead edits {PLANS}/. Say in your report what a page should say.'
BEFORE = {'timeout', 'nohup', 'env', 'nice', 'ionice', 'time', 'exec', 'command', 'builtin', 'xargs', 'stdbuf', 'setsid', 'then',
          'do', 'else', 'elif', 'if', 'while', 'until', '!', '{', 'eval'}


def without_heredocs(text):
    """The command without the texts given to it, and those of them that a shell runs."""
    lines, out, inner = text.split('\n'), [], []
    waiting = []
    for line in lines:
        if waiting:
            end, runs, body = waiting[0]
            if line.strip() == end:
                if runs:
                    inner.append('\n'.join(body))
                waiting.pop(0)
            else:
                body.append(line)
            continue
        out.append(line)
        for found in re.finditer(r'(?<!<)<<-?\s*([\'"]?)([A-Za-z_]\w*)\1', line):
            runs = re.search(r'(^|[;&|]\s*)(ba|da|z)?sh(\s+-\w+)*\s*$', line[:found.start()]) is not None
            waiting.append((found.group(2), runs, []))
    return '\n'.join(out), inner


def segments(text):
    """The simple commands of a command line, each a list of words."""
    reader = shlex.shlex(text.replace('\\\n', ' '), posix=True, punctuation_chars=';|&()\n')
    reader.whitespace, reader.whitespace_split, reader.commenters = ' \t\r', True, ''
    found, comment = [[]], False
    for word in reader:
        if word and not word.strip(';|&()\n'):
            comment = comment and '\n' not in word
            found.append([])
        elif comment or not found[-1] and word.startswith('#'):
            comment = True
        else:
            found[-1].append(word)
    return [each for each in found if each]


def command_of(words):
    """The words from the program on, past `timeout 60`, `env A=b` and their like."""
    words = list(words)
    while words:
        first = words[0]
        if re.match(r'\w+\+?=', first):
            words.pop(0)
        elif os.path.basename(first) in BEFORE:
            words.pop(0)
            while words and (words[0].startswith('-') or re.fullmatch(r'[\d.]+[smhd]?', words[0]) or re.match(r'\w+=', words[0])):
                words.pop(0)
        else:
            break
    return words


def project():
    return os.path.normpath(os.environ.get('CLAUDE_PROJECT_DIR') or os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))


def git(args, here):
    """Why a git command is refused, or None."""
    where = here
    while args and args[0].startswith('-'):
        option = args.pop(0)
        if option in ('-C', '-c', '--git-dir', '--work-tree') and args:
            value = args.pop(0)
            if option == '-C':
                where = os.path.join(here, os.path.expanduser(value))
        elif option in ('--version', '--help'):
            return None
    at, root = os.path.normpath(where) + '/', project()
    if not args or '$' in where or at.startswith(SCRATCH) and not at.startswith(root + '/'):
        return None
    what, rest = args[0], args[1:]
    if '--help' in rest or rest == ['-h']:
        return None
    plain = [each for each in rest if not each.startswith('-') and not re.match(r'\d*[<>]', each)]
    if what in READS:
        return None
    if what in ('branch', 'tag'):
        only_lists = not plain or any(each in ('-l', '--list', '--contains', '--merged', '--no-merged', '--points-at') for each in rest)
        changes = any(re.match(r'-[dDmMcCfuas]|--(delete|move|copy|force|set-|unset|edit)', each) and each != '-a' for each in rest)
        return None if only_lists and not changes else GIT
    allowed = {'stash': ('list', 'show'), 'worktree': ('list',), 'remote': ('show', 'get-url'), 'reflog': ('show', 'exists'),
               'submodule': ('status', 'summary'), 'notes': ('list', 'show'), 'bisect': ('log',), 'bundle': ('verify', 'list-heads')}
    if what in allowed:
        return None if plain[:1] and plain[0] in allowed[what] or not plain and what in ('remote', 'reflog', 'submodule', 'notes') else GIT
    if what == 'config':
        return None if any(each in ('-l', '--list', 'get', 'list') or each.startswith('--get') for each in rest) or len(plain) == 1 else GIT
    if what == 'apply':
        return None if any(each in ('--check', '--stat', '--numstat', '--summary') for each in rest) else GIT
    if what == 'hash-object':
        return GIT if '-w' in rest else None
    if what == 'format-patch':
        return None if '--stdout' in rest else GIT
    return GIT


def kill(args):
    args = [each for each in args if not re.match(r'\d*[<>]', each)]
    if args[:1] and args[0] in ('-l', '-L', '--list', '--help'):
        return None
    if args[:1] == ['-1']:
        return KILL
    if args[:1] == ['-0']:  # asks whether it lives, and ends nothing
        return None
    if args[:1] in (['-s'], ['-n']):
        args = args[2:]
    elif args[:1] and re.match(r'-\w', args[0]) and len(args) > 1:
        args = args[1:]
    if args[:1] == ['--']:
        args = args[1:]
    return KILL if any(each == '0' or each.startswith('-') for each in args) else None


def gh(args):
    plain = [each for each in args if not each.startswith('-')]
    if plain[:1] == ['api']:
        sends = any(each in ('-f', '-F', '--field', '--raw-field', '--input') for each in args)
        method = next((args[n + 1] for n, each in enumerate(args[:-1]) if each in ('-X', '--method')), 'POST' if sends else 'GET')
        return None if method.upper() == 'GET' else SEND
    if plain[:2] == ['auth', 'token']:
        return KEYS
    reads = ('view', 'list', 'status', 'diff', 'checks', 'watch', 'download')
    return None if len(plain) < 2 or plain[0] in ('search', 'help', 'version', 'status') or plain[1] in reads else SEND


def refused(command, here='', depth=0):
    """Why a subagent may not run this command line, or None."""
    text, inner = without_heredocs(command)
    for each in inner if depth < 3 else ():
        why = refused(each, here, depth + 1)
        if why:
            return why
    try:
        simple = segments(text)
    except ValueError:  # quotes this reader does not follow, as in "$(grep '"' x)": line by line, what can be read
        simple = []
        for line in text.split('\n'):
            try:
                simple += segments(line)
            except ValueError:
                pass
    for words in simple:
        words = command_of(words)
        if not words:
            continue
        program, args = os.path.basename(words[0]), words[1:]
        why = None
        if program == 'cd' and args:
            here = os.path.join(here, os.path.expanduser(args[0]))
        elif program == 'git':
            why = git(list(args), here)
        elif program in ('pkill', 'killall', 'killall5', 'skill'):
            why = KILL
        elif program == 'kill':
            why = kill(args)
        elif program == 'gh':
            why = gh(args)
        elif (program in ('npm', 'pnpm', 'yarn', 'cargo', 'poetry', 'uv') and args[:1] == ['publish'] or program == 'twine' and args[:1] == ['upload']
              or program in ('docker', 'podman', 'gem') and args[:1] == ['push']):
            why = None if '--dry-run' in args else SEND
        elif program in ('sudo', 'su', 'pkexec', 'doas', 'dconf', 'crontab', 'shutdown', 'reboot', 'poweroff', 'launchctl',
                         'apt', 'apt-get', 'dnf', 'yum', 'pacman', 'zypper', 'snap', 'brew'):
            why = None if args[:1] and args[0] in ('list', 'show', 'info', 'policy', 'search', 'services', 'connections', 'version', 'find', '-l', '--version',
                                                            '--help') else HOST
        elif program == 'gsettings':
            why = None if args[:1] and args[0] in ('get', 'list-keys', 'list-schemas', 'list-recursively', 'range', 'describe') else HOST
        elif program in ('systemctl', 'loginctl'):
            plain = [each for each in args if not each.startswith('-')]
            why = None if not plain or plain[0] in ('status', 'show', 'cat', 'is-active', 'is-enabled', 'show-session', 'show-user', 'user-status',
                                                    'session-status') or plain[0].startswith('list-') else HOST
        elif program in ('sh', 'bash', 'dash') and '-c' in args[:3] and depth < 3:
            at = args.index('-c') + 1
            why = refused(args[at], here, depth + 1) if at < len(args) else None
        why = why or next((KEYS for each in args if PRIVATE.match(each)), None)
        if why:
            return why
    return None


def judge(call):
    """Why a call is refused, or None, from the hook's input."""
    if not call.get('agent_id'):
        return None
    tool, given = call.get('tool_name'), call.get('tool_input') or {}
    if tool in ('Bash', 'Monitor'):
        return refused(given.get('command') or '', call.get('cwd') or '')
    path = given.get('file_path') or given.get('notebook_path') or ''
    if path and PRIVATE.match(path):
        return KEYS
    if tool in ('Write', 'Edit', 'NotebookEdit') and str(call.get('agent_type') or '').startswith(AGENTS):
        root = project()
        if os.path.normpath(os.path.join(call.get('cwd') or root, path)).startswith(os.path.join(root, PLANS) + os.sep):
            return DOCS
    return None


def main():
    if sys.argv[1:2] == ['--try']:
        print(refused(' '.join(sys.argv[2:]), os.getcwd()) or 'passes')
        return 0
    try:
        why = judge(json.load(sys.stdin))
    except Exception as error:  # a fault of the guard stops no work
        print(f'guard.py could not read this call: {error}', file=sys.stderr)
        return 0
    if why:
        print(why, file=sys.stderr)
        return 2
    return 0


if __name__ == '__main__':
    sys.exit(main())
