package top.m7a.ui

/** Upstream part of our release body: `<!-- m7a:hide -->\n## vX\n...\n---\nWindows:` (see android-vi.yml). */
private val upstreamPart = Regex("""<!--\s*m7a:hide\s*-->\s*##[ \t]+(\S+)[ \t]*\n(.*?)\n---\s*\nWindows:""", RegexOption.DOT_MATCHES_ALL)

/** Card "vX.Y.Z.n (Việt hóa)" with our changes, then a card for the upstream base version it is built on. */
internal fun viReleaseCards(version: String, notes: String): List<VersionNote> {
    val upstream = upstreamPart.find(notes)?.let { VersionNote(it.groupValues[1], it.groupValues[2].trim()) }
    return listOfNotNull(VersionNote("$version (Việt hóa)", cleanUpdateNote(notes)), upstream)
}
