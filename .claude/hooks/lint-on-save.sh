#!/bin/bash
# Post-edit hook: auto-format Python files after changes

CHANGED_FILES=$(git diff --name-only 2>/dev/null | grep "\.py$")

if [ -n "$CHANGED_FILES" ]; then
    # Run black if available, otherwise skip
    if command -v black &> /dev/null; then
        echo "$CHANGED_FILES" | xargs black --quiet --line-length 100 2>/dev/null
    fi

    # Run isort if available
    if command -v isort &> /dev/null; then
        echo "$CHANGED_FILES" | xargs isort --quiet 2>/dev/null
    fi
fi

exit 0
