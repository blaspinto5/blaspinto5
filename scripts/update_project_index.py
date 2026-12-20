#!/usr/bin/env python3
"""Refresh the profile README's public project index."""

import html
import json
import os
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import quote
from urllib.request import Request, urlopen

START_MARKER = "<!-- PROJECT_INDEX_START -->"
END_MARKER = "<!-- PROJECT_INDEX_END -->"
README_PATH = Path(__file__).resolve().parents[1] / "README.md"


def fetch_repositories(username):
    repositories = []
    page = 1
    token = os.environ.get("GITHUB_TOKEN")

    while True:
        url = (
            f"https://api.github.com/users/{quote(username, safe='')}/repos"
            f"?type=owner&sort=pushed&per_page=100&page={page}"
        )
        headers = {
            "Accept": "application/vnd.github+json",
            "User-Agent": "profile-project-index",
        }
        if token:
            headers["Authorization"] = f"Bearer {token}"

        request = Request(url, headers=headers)
        try:
            with urlopen(request, timeout=30) as response:
                page_repositories = json.load(response)
        except (HTTPError, URLError) as error:
            raise RuntimeError(f"Unable to fetch repositories: {error}") from error

        repositories.extend(page_repositories)
        if len(page_repositories) < 100:
            return repositories
        page += 1


def escape_cell(value):
    return html.escape(str(value).replace("\n", " ").replace("\r", " "), quote=True)


def render_index(repositories, username):
    projects = [
        repository
        for repository in repositories
        if not repository["fork"]
        and repository["name"].casefold() != username.casefold()
        and repository.get("pushed_at")
    ]
    projects.sort(key=lambda repository: repository["pushed_at"], reverse=True)

    if not projects:
        return "No public projects found."

    rows = [
        "<table>",
        "<thead><tr><th>Project</th><th>Last push (UTC)</th><th>Description</th></tr></thead>",
        "<tbody>",
    ]
    for project in projects:
        name = escape_cell(project["name"])
        url = escape_cell(project["html_url"])
        pushed_at = escape_cell(project["pushed_at"][:10])
        description = escape_cell(project.get("description") or "—")
        rows.append(
            f'<tr><td><a href="{url}">{name}</a></td>'
            f"<td>{pushed_at}</td><td>{description}</td></tr>"
        )
    rows.extend(["</tbody>", "</table>"])
    return "\n".join(rows)


def update_readme(readme, index):
    if readme.count(START_MARKER) != 1 or readme.count(END_MARKER) != 1:
        raise ValueError("README must contain each project index marker exactly once")

    content_start = readme.index(START_MARKER) + len(START_MARKER)
    content_end = readme.index(END_MARKER)
    if content_end < content_start:
        raise ValueError("Project index markers are out of order")

    return readme[:content_start] + "\n" + index + "\n" + readme[content_end:]


def main():
    username = os.environ.get("GITHUB_REPOSITORY_OWNER")
    if not username:
        raise RuntimeError("GITHUB_REPOSITORY_OWNER must be set")

    repositories = fetch_repositories(username)
    readme = README_PATH.read_text(encoding="utf-8")
    updated_readme = update_readme(readme, render_index(repositories, username))
    README_PATH.write_text(updated_readme, encoding="utf-8")


if __name__ == "__main__":
    main()
