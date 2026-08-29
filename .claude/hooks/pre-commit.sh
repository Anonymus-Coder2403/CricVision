#!/bin/bash
# Pre-commit hook: validate before every commit
# Exit 2 = block the action, Exit 0 = allow

# Check that no API keys are hardcoded
if grep -rn "AIza\|sk-\|GEMINI_API_KEY\s*=" --include="*.py" agents/ utils/ app.py 2>/dev/null | grep -v ".env" | grep -v "os.getenv" | grep -v "st.secrets" | grep -v "#"; then
    echo "BLOCKED: Hardcoded API key detected. Use .env or st.secrets."
    exit 2
fi

# Check that .env is not staged
if git diff --cached --name-only 2>/dev/null | grep -q "^\.env$"; then
    echo "BLOCKED: .env file should not be committed."
    exit 2
fi

# Check Python syntax
for f in $(git diff --cached --name-only 2>/dev/null | grep "\.py$"); do
    python -m py_compile "$f" 2>/dev/null
    if [ $? -ne 0 ]; then
        echo "BLOCKED: Syntax error in $f"
        exit 2
    fi
done

echo "Pre-commit checks passed."
exit 0
