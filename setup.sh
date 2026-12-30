#!/bin/sh
# Install the planning documents only. Project choices belong to the setup prompt.
set -eu

usage() {
    echo "Usage: $0 PROJECT_DIR"
    echo "Create PROJECT_DIR/docs/development without replacing an existing plan."
}

case "${1-}" in
    -h|--help) usage; exit 0 ;;
    ''|-*) usage >&2; exit 2 ;;
esac
if [ "$#" -ne 1 ]; then
    usage >&2
    exit 2
fi

template=$(CDPATH= cd -P "$(dirname "$0")/docs/development" && pwd)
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
