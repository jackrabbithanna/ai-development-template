#!/usr/bin/env python3
"""What each package of a lead session took: minutes, models, tokens and context summaries, from Claude Code's own logs.

    session_report.py                 the newest session of this project that used subagents
    session_report.py SESSION         another one, by its ID or the start of it
    session_report.py --part wp-07    one package, from every session that worked on it
    session_report.py --list          the sessions there are
    --checks REGEX                    what the lead's check command looks like, to count its minutes

Claude Code only. It reads the logs under ~/.claude/projects and writes nothing. The log format is not a public interface
and may change. A subagent belongs to the package its description names, so start every description with the role and the
package ID ("Build WP-07 import preview"). Build, review and fix times run from the first reply to the report.
"""
import argparse
import collections
import datetime
import json
import os
import pathlib
import re
import subprocess
import sys
import time

ROOT = pathlib.Path(subprocess.run(['git', 'rev-parse', '--show-toplevel'], capture_output=True, text=True).stdout.strip() or '.').resolve()
LOGS = pathlib.Path(os.environ.get('CLAUDE_CONFIG_DIR') or pathlib.Path.home() / '.claude') / 'projects' / re.sub(r'[^A-Za-z0-9]', '-', str(ROOT))

QUIET = 1800  # seconds without a word after which an agent that gave no report counts as stopped


def when(record):
    return datetime.datetime.fromisoformat(record['timestamp'].replace('Z', '+00:00')).astimezone()


def records(path):
    with open(path, encoding='utf-8', errors='replace') as file:
        for line in file:
            if '"assistant"' in line or 'compact_boundary' in line or '"user"' in line or 'task-notification' in line:
                try:
                    record = json.loads(line)
                except ValueError:
                    continue
                if record.get('timestamp'):
                    yield record


def calls(record):
    content = (record.get('message') or {}).get('content')
    return [each for each in content if isinstance(each, dict) and each.get('type') == 'tool_use'] if isinstance(content, list) else []


def part_of(text):
    found = re.search(r'\bwp-?(\d+(?:[a-z]\d*)?)', text, re.I)
    return found.group(1).lower() if found else '-'


def role_of(kind, text):
    """By the name of the agent's definition (package-builder), else by the first of these words in its description."""
    signs = (('review', 'review'), ('map', 'map'), ('build', 'build'), ('fix', 'build'))
    for words in (kind.lower(), text.lower()):
        found = [(words.find(sign), role) for sign, role in signs if sign in words]
        if found:
            return min(found)[1]
    return 'other'


def agent(path):
    meta = path.with_suffix('').with_suffix('.meta.json') if path.name.endswith('.meta.jsonl') else path.with_name(path.stem + '.meta.json')
    about = json.loads(meta.read_text()) if meta.exists() else {}
    text = about.get('description') or ''
    log = list(records(path))
    hands_back = any(call['name'] == 'SubagentHandback' for record in log if record.get('type') == 'assistant' for call in calls(record))
    rounds, begun, last, asked, usage, summaries, model, most = [], None, None, True, {}, [], '?', 0
    for record in log:
        if record.get('subtype') == 'compact_boundary':
            summaries.append((record.get('compactMetadata') or {}).get('preTokens') or 0)
        if record.get('type') == 'user' and begun is None and rounds and '"tool_result"' not in json.dumps(record):
            if '<task-notification>' in json.dumps(record):  # it had only waited for something in the background
                begun = rounds.pop()[0]
            else:
                asked = True
        if record.get('type') != 'assistant':
            continue
        last, message = when(record), record['message']
        if begun is None and asked:
            begun, asked = last, False
        model = message.get('model') or model
        used = message.get('usage') or {}
        usage[message.get('id')] = used.get('output_tokens') or 0
        most = max(most, sum(used.get(key) or 0 for key in ('input_tokens', 'cache_read_input_tokens', 'cache_creation_input_tokens')))
        ended = any(call['name'] == 'SubagentHandback' for call in calls(record)) if hands_back else message.get('stop_reason') == 'end_turn'
        if begun and ended:
            rounds.append((begun, last))
            begun = None
    if begun:  # no report yet: still at work, or stopped if its log has been quiet for a while
        rounds.append((begun, last if time.time() - path.stat().st_mtime > QUIET else None))
    return {'part': part_of(text), 'role': role_of(about.get('agentType') or '', text), 'text': text, 'rounds': rounds, 'model': model,
            'out': sum(usage.values()), 'summaries': summaries, 'most': most}


def lead(path, pattern):
    """(the lead's figures, minutes of its checks by part)."""
    checks, waiting, usage, summaries, most, first, last, model = collections.Counter(), {}, {}, [], 0, None, None, '?'
    for record in records(path):
        now = when(record)
        if record.get('subtype') == 'compact_boundary':
            summaries.append((record.get('compactMetadata') or {}).get('preTokens') or 0)
        elif record.get('type') == 'assistant':
            first, last = first or now, now
            used = record['message'].get('usage') or {}
            model = record['message'].get('model') or model
            usage[record['message'].get('id')] = used.get('output_tokens') or 0
            most = max(most, sum(used.get(key) or 0 for key in ('input_tokens', 'cache_read_input_tokens', 'cache_creation_input_tokens')))
            for call in calls(record):
                command = (call['input'].get('command') or '') if call['name'] == 'Bash' else ''
                if pattern and re.search(pattern, command):
                    waiting[call['id']] = now, part_of(command)
        else:
            told = json.dumps(record)
            ended = re.findall(r'<tool-use-id>(\w+)</tool-use-id>', told)
            ended += [each.get('tool_use_id') for each in (record.get('message') or {}).get('content') or [] if isinstance(each, dict)
                      and each.get('type') == 'tool_result' and 'running in background' not in json.dumps(each)]
            for name in ended:
                if name in waiting:
                    begun, part = waiting.pop(name)
                    checks[part] += (now - begun).total_seconds() / 60
    return {'out': sum(usage.values()), 'summaries': summaries, 'most': most, 'first': first, 'last': last, 'model': model}, checks


def minutes(pair):
    begun, ended = pair
    return ((ended or datetime.datetime.now().astimezone()) - begun).total_seconds() / 60


def short(model):
    return re.sub(r'^claude-|-\d+(-\d+)?$', '', model)


def main():
    ask = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ask.add_argument('session', nargs='?', default='')
    ask.add_argument('--part', metavar='WP')
    ask.add_argument('--checks', metavar='REGEX')
    ask.add_argument('--list', action='store_true')
    args = ask.parse_args()
    sessions = sorted((path for path in LOGS.glob(f'{args.session}*.jsonl') if any((LOGS / path.stem / 'subagents').glob('*.jsonl'))),
                      key=lambda each: each.stat().st_mtime, reverse=True)
    if not sessions:
        ask.error(f'no session with subagents in {LOGS}' + (f' begins with {args.session}' if args.session else ''))
    if args.list:
        for path in sessions[:20]:
            print(path.stem, datetime.datetime.fromtimestamp(path.stat().st_mtime).strftime('%Y-%m-%d %H:%M'),
                  len(list((LOGS / path.stem / 'subagents').glob('*.jsonl'))), 'subagents')
        return 0
    wanted = args.part and part_of('wp' + re.sub(r'^wp-?', '', args.part.lower()))
    if wanted:
        sessions = [path for path in reversed(sessions) if any(
            part_of(json.loads(meta.read_text()).get('description') or '') == wanted for meta in (LOGS / path.stem / 'subagents').glob('*.meta.json'))]
        if not sessions:
            ask.error(f'no session has a subagent whose description names {args.part}')
    for path in sessions if wanted else sessions[:1]:
        show(path, wanted, args.checks)
    return 0


def show(path, wanted, pattern):
    own, checks = lead(path, pattern)
    agents = sorted((each for each in map(agent, (LOGS / path.stem / 'subagents').glob('*.jsonl')) if each['rounds']),
                    key=lambda each: each['rounds'][0][0])
    parts = collections.OrderedDict()
    for each in agents:
        if not wanted or each['part'] == wanted:
            parts.setdefault(each['part'], []).append(each)
    print(f"Session {path.stem[:8]}, {own['first']:%Y-%m-%d %H:%M} to {own['last']:%H:%M}. Minutes, but for the tokens.\n")
    print('| Part | Lead | Build | Review | Fixes | Lead checks | Written, in 1,000 tokens | Summaries |')
    print('| --- | --- | --- | --- | --- | --- | --- | --- |')
    total = collections.Counter()
    for part, each in parts.items():
        if part == '-':
            continue
        cell = collections.defaultdict(list)
        for one in each:
            role = one['role']
            for number, pair in enumerate(one['rounds']):
                name = 'fixes' if role == 'build' and number else role
                open_ = '' if pair[1] else ' so far'
                cell[name].append(f"{minutes(pair):.0f} {short(one['model'])}{open_}" if name != 'fixes' else f'{minutes(pair):.0f}{open_}')
                total[name] += minutes(pair)
        out = sum(one['out'] for one in each) / 1000
        sums = ', '.join(f"{one['role']} {len(one['summaries'])}" for one in each if one['summaries'])
        print(f"| {part} | {short(own['model'])} | {' + '.join(cell['build']) or '-'} | {' + '.join(cell['review']) or '-'} | {' + '.join(cell['fixes']) or '-'} | "
              f"{checks[part]:.0f} | {out:.0f} | {sums or '-'} |")
    if wanted:
        print()
        return
    total['checks'] = sum(checks.values())
    print(f"\nAll: build {total['build']:.0f}, review {total['review']:.0f}, fixes {total['fixes']:.0f}, lead checks {total['checks']:.0f} minutes.")
    print(f"The lead ({short(own['model'])}): {own['out'] / 1000:.0f},000 tokens written, {len(own['summaries'])} summaries of its context.")
    for model in sorted({each['model'] for each in agents if each['role'] in ('build', 'review', 'map')}):
        held = [each for each in agents if each['model'] == model]
        most, cut = max(each['most'] for each in held), [n for each in held for n in each['summaries']]
        print(f"Subagents on {short(model)}: at most {most:,} tokens in context, {len(cut)} summaries"
              + (f', at {min(cut):,} to {max(cut):,} tokens' if cut else '') + '.')


if __name__ == '__main__':
    sys.exit(main())
