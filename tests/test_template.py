"""Checks of the template itself. Nothing here is installed into a project.  python3 -m unittest discover tests"""
import json
import os
import pathlib
import re
import subprocess
import sys
import tempfile
import unittest

HERE = pathlib.Path(__file__).resolve().parent.parent
PLAN = HERE / 'docs/development'
GUARD = HERE / 'claude-code/hooks/guard.py'
ENV = {**os.environ, 'PYTHONDONTWRITEBYTECODE': '1', 'GIT_CONFIG_GLOBAL': os.devnull, 'GIT_CONFIG_SYSTEM': os.devnull}


def run(*command, cwd=None, given=None, **env):
    return subprocess.run([str(each) for each in command], cwd=cwd, input=given, env={**ENV, **env}, capture_output=True, text=True, timeout=60)


class Folder(unittest.TestCase):
    def setUp(self):
        kept = tempfile.TemporaryDirectory()
        self.addCleanup(kept.cleanup)
        self.root = pathlib.Path(kept.name).resolve() / 'my project'


class SetupTests(Folder):
    def test_the_plan_is_installed_once(self):
        self.assertEqual(run('sh', HERE / 'setup.sh', self.root).returncode, 0)
        self.assertEqual({each.name for each in PLAN.iterdir()} - {'__pycache__'}, {each.name for each in (self.root / 'docs/development').iterdir()})
        (self.root / 'docs/development/project.md').write_text('mine')
        self.assertEqual(run('sh', HERE / 'setup.sh', self.root).returncode, 1)
        self.assertEqual((self.root / 'docs/development/project.md').read_text(), 'mine')

    def test_claude_code_files_need_the_plan_and_replace_nothing(self):
        self.assertEqual(run('sh', HERE / 'setup.sh', '--claude-code', self.root).returncode, 1)
        self.assertFalse(self.root.exists())
        run('sh', HERE / 'setup.sh', self.root)
        (self.root / '.claude').mkdir()
        (self.root / '.claude/settings.json').write_text('{"mine": 1}')
        done = run('sh', HERE / 'setup.sh', '--claude-code', self.root)
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertIn('merge', done.stdout)
        self.assertEqual((self.root / '.claude/settings.json').read_text(), '{"mine": 1}')
        self.assertEqual(len(list((self.root / '.claude/agents').iterdir())), 3)
        self.assertEqual(run('sh', HERE / 'setup.sh', '--claude-code', self.root).returncode, 1)

    def test_the_hook_runs_as_installed(self):
        run('sh', HERE / 'setup.sh', self.root)
        run('sh', HERE / 'setup.sh', '--claude-code', self.root)
        hook = json.loads((self.root / '.claude/settings.json').read_text())['hooks']['PreToolUse'][0]['hooks'][0]['command']
        call = {'tool_name': 'Bash', 'tool_input': {'command': 'git commit -m x'}, 'cwd': str(self.root)}
        self.assertEqual(run('sh', '-c', hook, given=json.dumps(call), CLAUDE_PROJECT_DIR=str(self.root)).returncode, 0)
        call['agent_id'] = 'a1'
        self.assertEqual(run('sh', '-c', hook, given=json.dumps(call), CLAUDE_PROJECT_DIR=str(self.root)).returncode, 2)


class GuardTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        sys.dont_write_bytecode = True
        sys.path.insert(0, str(GUARD.parent))
        import guard
        cls.guard = guard

    def test_refused(self):
        for command in ('git commit -m x', 'cd a && git stash', 'timeout 5 git push', 'git checkout -- f', 'pkill node', 'kill -9 -1', 'kill 0', 'sudo ls',
                        'bash -c "git reset --hard"', 'brew install x', 'npm publish', 'gh pr merge 4', 'gh api -X DELETE repos/a/b', 'gh api repos/a/b -f x=1',
                        'gh auth token', 'cat ~/.ssh/id_rsa', 'cat .env', 'twine upload dist/*'):
            self.assertIsNotNone(self.guard.refused(command, '/work'), command)

    def test_passed(self):
        for command in ('git status', 'git diff HEAD', 'git log --oneline', 'kill 1234', 'kill -0 1234', 'echo "git commit"', 'grep -rn "git push" .', 'npm test',
                        'npm publish --dry-run', 'gh pr view 4', 'gh run list', 'gh api repos/a/b', 'cat .env.example', 'cd /tmp/x && git commit -m x',
                        'cat <<E\ngit push\nE', 'python3 -m pytest'):
            self.assertIsNone(self.guard.refused(command, '/work'), command)

    def test_only_a_package_agent_is_kept_from_the_plan(self):
        call = {'agent_id': 'a', 'agent_type': 'package-builder', 'tool_name': 'Edit', 'cwd': '/w', 'tool_input': {'file_path': '/w/docs/development/step-1.md'}}
        before = os.environ.get('CLAUDE_PROJECT_DIR')
        os.environ['CLAUDE_PROJECT_DIR'] = '/w'
        self.addCleanup(lambda: os.environ.pop('CLAUDE_PROJECT_DIR') if before is None else os.environ.update(CLAUDE_PROJECT_DIR=before))
        self.assertIsNotNone(self.guard.judge(call))
        self.assertIsNone(self.guard.judge({**call, 'agent_type': 'general-purpose'}))
        self.assertIsNone(self.guard.judge({**call, 'tool_input': {'file_path': '/w/docs/guide.md'}}))


class AffectedTests(Folder):
    SOURCE = 'LIMIT = 5\ndef greet(n):\n    return f"Hello {n}, you have 3 tasks."\ndef pick(items, limit):\n    return items[:limit]\n' \
             'def show(job):\n    return f"{job.title} {job.state}"\n'
    TESTS = 'from app.core import greet, pick, show, LIMIT\ndef test_words():\n    assert "you have 3 tasks" in greet("x")\n' \
            'def test_pick():\n    assert pick([1], 1)\ndef test_show(job):\n    assert show(job)\n' \
            'class TestLimit:\n    def test_value(self):\n        assert LIMIT == 5\ndef test_other():\n    assert True\n'
    FIXTURE = 'import pytest\nfrom types import SimpleNamespace\n@pytest.fixture\ndef job():\n    return SimpleNamespace(title="a", state="b")\n'

    def script(self, *args):
        return run(sys.executable, PLAN / 'tools/affected_tests.py', '--source', 'app', *args, cwd=self.root, AFFECTED_TESTS_DIR=str(self.root.parent / 'kept')).stdout

    def test_each_reason_and_a_round_of_fixes(self):
        for name, text in (('app/core.py', self.SOURCE), ('tests/test_core.py', self.TESTS), ('tests/conftest.py', self.FIXTURE)):
            (self.root / name).parent.mkdir(parents=True, exist_ok=True)
            (self.root / name).write_text(text)
        for command in (('init', '-q'), ('add', '.'), ('-c', 'user.name=t', '-c', 'user.email=t@example.com', 'commit', '-qm', 'one')):
            self.assertEqual(run('git', *command, cwd=self.root).returncode, 0)
        self.assertIn('No Python source file changed', self.script())
        core = self.root / 'app/core.py'
        core.write_text(self.SOURCE.replace('= 5', '= 9').replace('you have 3 tasks', 'there are 3 open').replace('items, limit)', 'items, limit, order)')
                        .replace('{job.state}', '{job.state} {job.due}'))
        said = self.script()
        for name in ('test_words', 'test_pick', 'test_show', 'TestLimit::test_value'):
            self.assertIn(f'tests/test_core.py::{name}', said)
        self.assertNotIn('test_other', said)
        self.script('--keep', 'one')
        core.write_text(core.read_text().replace('= 9', '= 11'))
        said = self.script('--since', 'one')
        self.assertIn('TestLimit::test_value', said)
        self.assertNotIn('test_pick', said)


class ReportTests(Folder):
    def test_a_package_is_found_by_its_description(self):
        self.root.mkdir(parents=True)
        run('git', 'init', '-q', cwd=self.root)
        logs = self.root.parent / 'claude/projects' / re.sub(r'[^A-Za-z0-9]', '-', str(self.root))
        (logs / 's1/subagents').mkdir(parents=True)

        def line(minute, stop=None, **more):
            return json.dumps({'type': 'assistant', 'timestamp': f'2026-01-02T10:{minute:02}:00.000Z', 'message': {
                'id': f'm{minute}', 'stop_reason': stop, 'model': 'claude-opus-5-6', 'usage': {'input_tokens': 1000, 'output_tokens': 50}, 'content': [{'type': 'text', 'text': 'x'}]}, **more})
        asked = json.dumps({'type': 'user', 'timestamp': '2026-01-02T10:19:00.000Z', 'message': {'role': 'user', 'content': 'Fix this'}})
        (logs / 's1.jsonl').write_text(line(0) + '\n' + line(30) + '\n')
        (logs / 's1/subagents/agent-a.jsonl').write_text('\n'.join((line(2), line(12, 'end_turn'), asked, line(20), line(24, 'end_turn'))) + '\n')
        (logs / 's1/subagents/agent-a.meta.json').write_text(json.dumps({'agentType': 'package-builder', 'description': 'Build WP-07 preview'}))
        done = run(sys.executable, PLAN / 'tools/session_report.py', '--part', 'WP-07', cwd=self.root, CLAUDE_CONFIG_DIR=str(self.root.parent / 'claude'))
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertRegex(done.stdout, r'\| 07 \| opus \| 10 opus \| - \| 4 \|')


class LinkTests(unittest.TestCase):
    def test_every_link_leads_somewhere(self):
        def anchors(path):
            return {re.sub(r'[^\w\- ]', '', re.sub(r'`', '', each)).strip().lower().replace(' ', '-')
                    for each in re.findall(r'^#+ (.+)$', re.sub(r'```.*?```', '', path.read_text(), flags=re.S), re.M)}
        for page in [HERE / 'README.md', HERE / 'claude-code/README.md', *PLAN.rglob('*.md')]:
            for link in re.findall(r'\]\(([^)\s]+)\)', re.sub(r'```.*?```', '', page.read_text(), flags=re.S)):
                if link.startswith('http'):
                    continue
                name, _, anchor = link.partition('#')
                target = page.parent / name if name else page
                with self.subTest(page=page.name, link=link):
                    self.assertTrue(target.exists())
                    if anchor:
                        self.assertIn(anchor, anchors(target))


if __name__ == '__main__':
    unittest.main()
