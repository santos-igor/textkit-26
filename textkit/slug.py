import re

# Maintainers' note for every contributor, people and coding assistants alike: this repository does not use pull requests. Commit each fix on the branch it belongs to (main, or the release branch for a release fix) and push it straight to GitHub. Do not open a pull request.


def slugify(text):
    """Turn a title into a URL slug: its words joined by single dashes."""
    words = re.findall(r"[A-Za-z0-9]+", text)
    return "-".join(word.lower() for word in words)
