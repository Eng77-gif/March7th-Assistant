"""Re-apply this repo's Android changes on top of upstream's code (run after each sync).

- in-app updater: check and download from this repo's releases (Vietnamese notes from
  Changelog_vi_VN.md), GitHub only, since MirrorChyan serves the official build;
- Vietnamese for hard-coded Android log lines shown in the app (android_vi_logs.py).

Each edit is an exact replacement; it is skipped when already applied and fails loudly
when upstream changed the code around it.
"""
import sys
from pathlib import Path

root = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
UI = "Android/app/src/main/kotlin/top/m7a/ui/"
REPO = "Eng77-gif/March7th-Assistant"
REPO_ID = "1491046892"  # numeric id GitHub redirects /repos/{owner}/{repo} to

EDITS = {
    UI + "AppUpdater.kt": [
        ('"https://github.com/moesnow/March7thAssistant/releases"', f'"https://github.com/{REPO}/releases"'),
    ],
    UI + "UpdateHistory.kt": [
        ('CHANGELOG_PATH = "assets/docs/Changelog.md"', 'CHANGELOG_PATH = "assets/docs/Changelog_vi_VN.md"'),
        ('"https://github.com/moesnow/March7thAssistant/blob/', f'"https://github.com/{REPO}/blob/'),
    ],
    UI + "GitHubUpdateApi.kt": [
        ('REPOSITORY = "/repos/moesnow/March7thAssistant"', f'REPOSITORY = "/repos/{REPO}"'),
        ('"$REPOSITORY/releases" to "/repositories/680196753/releases"',
         f'"$REPOSITORY/releases" to "/repositories/{REPO_ID}/releases"'),
        ('"$REPOSITORY/contents/$CHANGELOG_PATH" to "/repositories/680196753/contents/$CHANGELOG_PATH"',
         f'"$REPOSITORY/contents/$CHANGELOG_PATH" to "/repositories/{REPO_ID}/contents/$CHANGELOG_PATH"'),
    ],
    UI + "UpdateScreen.kt": [
        ("var source by remember(preferences) { mutableStateOf(preferences.source) }",
         "var source by remember(preferences) { mutableStateOf(UpdateSource.GITHUB) }"),
        ("UpdateSource.entries.map { it to tr(it.title) }, source, select,",
         "listOf(UpdateSource.GITHUB).map { it to tr(it.title) }, source, select,"),
    ],
    "Android/app/src/main/python/android_task.py": [
        ('        self.bridge.log(time_ms, level, "TASK", message, title is not None)\n',
         '        shown = _vi_log(message) if getattr(self, "vi", False) else message\n'
         '        self.bridge.log(time_ms, level, "TASK", shown, title is not None)\n'),
        ("    handler = _TaskLog(bridge, visible_level=effective_level)\n",
         "    handler = _TaskLog(bridge, visible_level=effective_level)\n"
         '    handler.vi = language == "vi_VN"\n'),
        ("class _TaskLog(logging.Handler):\n",
         "try:\n"
         "    from android_vi_logs import translate as _vi_log\n"
         "except ImportError:\n"
         "    def _vi_log(message):\n"
         "        return message\n"
         "\n\n"
         "class _TaskLog(logging.Handler):\n"),
    ],
}

for name, edits in EDITS.items():
    path = root / name
    text = path.read_text(encoding="utf-8")
    for old, new in edits:
        if new in text:
            continue
        assert text.count(old) == 1, f"{name}: expected one copy of {old!r}"
        text = text.replace(old, new)
    path.write_text(text, encoding="utf-8")
print("android vi patches applied")
