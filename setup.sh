#!/bin/sh
# Install the planning documents, or the optional Claude Code files. Project choices belong to the setup prompt.
set -eu

usage() {
    echo "Usage: $0 PROJECT_DIR"
    echo "       $0 --claude-code PROJECT_DIR"
    echo "The first creates PROJECT_DIR/docs/development. The second adds agent definitions and"
    echo "a guard hook to PROJECT_DIR/.claude. Neither replaces a file that is already there."
}

part=plan
if [ "${1-}" = --claude-code ]; then
    part=claude
    shift
fi
case "${1-}" in
    -h|--help) usage; exit 0 ;;
    ''|-*) usage >&2; exit 2 ;;
esac
if [ "$#" -ne 1 ]; then
    usage >&2
    exit 2
fi

source=$(CDPATH= cd -P "$(dirname "$0")" && pwd)
template=$source/docs/development

if [ "$part" = claude ]; then
    if [ ! -f "$1/docs/development/agent-brief.md" ]; then
        echo "No development plan in $1. Run $0 \"$1\" first." >&2
        exit 1
    fi
    target=$(CDPATH= cd -P "$1" && pwd)/.claude
    if [ -L "$target" ] || [ -L "$target/agents" ] || [ -L "$target/hooks" ]; then
        echo ".claude or a folder in it is a symbolic link. Check its destination and copy the files manually." >&2
        exit 1
    fi
    # Look at every destination before writing the first file.
    for file in agents/package-builder.md agents/package-reviewer.md agents/package-mapper.md hooks/guard.py; do
        if [ -e "$target/$file" ]; then
            echo "$target/$file already exists. No files were copied." >&2
            exit 1
        fi
    done
    mkdir -p "$target/agents" "$target/hooks"
    cp "$source"/claude-code/agents/*.md "$target/agents/"
    cp "$source/claude-code/hooks/guard.py" "$target/hooks/"
    printf 'Added three agents and a guard hook to %s\n' "$target"
    if [ -e "$target/settings.json" ]; then
        echo "settings.json is already there and was left alone. To turn the guard on, merge in the"
        echo "hooks entry from $source/claude-code/settings.json"
    else
        cp "$source/claude-code/settings.json" "$target/settings.json"
    fi
    echo "Start a new Claude Code session in the project to load them."
    exit 0
fi

mkdir -p "$1"
project=$(CDPATH= cd -P "$1" && pwd)
destination=$project/docs/development

case "$project/" in
    "$template/"*) echo "Choose a project outside the template folder." >&2; exit 1 ;;
esac
if [ -L "$project/docs" ]; then
    echo "docs is a symbolic link. Check its destination and copy the folder manually." >&2
    exit 1
fi
mkdir -p "$project/docs"
# Reserve the directory in one operation, including when two setups run together.
if ! mkdir "$destination"; then
    echo "Could not create $destination. No plan files were copied." >&2
    exit 1
fi
cp -R "$template/." "$destination/"
printf 'Created %s\n\n' "$destination"
echo "Start an agent in the project root and send it this message"
echo "Read and follow docs/development/setup-prompt.txt to set up this project."
echo
echo "Using Claude Code? Add the agent definitions and guard hook with"
echo "$0 --claude-code \"$project\""
