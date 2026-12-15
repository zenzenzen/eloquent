# Updating Eloquent and its derivatives

Start in the Eloquent checkout. Follow [the repository intake order](../AGENTS.md) to load the general skill first, then the selected derivative and its evidence. The checkout’s [entry](../SKILL.md) handles general editing. When its metadata has a `derivative-source` pin, derivative exports keep using that frozen public entry instead of adopting the new default. Change a pin only after testing the resulting specialist packages.

| Change | Maintained source |
| --- | --- |
| How to check a claim, preserve attribution, edit a paragraph or judge a repeated figure of speech | Eloquent’s entry and [editorial patterns](../references/anti-patterns.md) |
| How to recognize sound, syntax and the order of detail in a writer’s own passage | Eloquent’s shared voice guide, when included in the selected revision |
| Fiction craft, viewpoint, character knowledge, scene continuity, branching or reader investment | Authorly’s entry and its fiction references |
| A derivative’s personal register, sample scope or reader-specific voice | That derivative’s own private entry and profile |

Each derivative reads `references/eloquent/core.md` inside its own package. That file leads to `patterns.md` for a detailed style review. The files travel with the skill, including to a host that only knows how to open package-relative links. A derivative with an existing packaged scanner keeps receiving it. The lock beside the generated files records the Eloquent revision and the hashes of their sources and contents. Shared rules can move between hosts without a second installed skill, a network call or a Python runtime during writing.

## Change a shared rule

1. Freeze the current entry and reference hashes. Make the proposed edit in a separate candidate. Use fresh topics, hide the arm labels, and fix the decision rule before reading the answers. Include cases where the original wording is accurate and should survive. Use native host runs to establish discovery or file retrieval when that is the behavior in question.
2. Record the decision and its evidence. A passing candidate can become the checkout’s `SKILL.md`. An inconclusive candidate stays under `revisions/`. Retain the tested baseline. The [November .4 decision](../revisions/2026-11-27.4/record.md) shows a comparison with separately scored claim and attribution targets.
3. Check the dependency projection, refresh the registered packages, then verify the actual files. From this checkout, run:

   ```sh
   python3 tests/run_tests.py
   python3 tests/test_sync_derivatives.py
   python3 scripts/sync_derivatives.py --apply
   python3 scripts/sync_derivatives.py --check
   ```

   The shared section list in [the synchronizer](../scripts/sync_derivatives.py) defines what both derivatives inherit. Edits inside those sections flow through automatically. A revision with the creative and experiential voice section also packages `voice-texture.md` beside `core.md`. Reverting to a revision that predates the guide removes the generated copy after checking for local edits. When adding or renaming a whole section, review whether it belongs in both derivatives. Specialist examples and personal writing samples stay with their owners.
4. For a promoted base release, run `adapters/install.sh --all` to update the local Claude and Codex **Eloquent** installs. This installer backs up each existing base install. The derivative sync can also run on its own. Its write scope is the generated subdirectory inside each named consumer.
5. Check the changed source with GEM’s `graph impact`, inspect the actual dependent entry links and lock files, and run the relevant consumer tests. Compile the affected GEM request again after reviewing and refreshing any changed evidence hashes.

## Update a derivative

Edit the maintained derivative entry and its specialist references. Open the local consumer registry to locate the authoring directory, host exports and Loom’s bundled Authorly. Preserve export-specific frontmatter, UI metadata, and the difference between private and portable references. After editing a private voice profile, copy the reviewed profile into its intended installs and run the package checks. When packaging an overlay for a new host, copy the complete `references/eloquent/` directory with it. A direct skill invocation should open the local core and, on a style review, the linked patterns. Check this on the target host before claiming automatic selection.

To update only the dependency in one package, run:

```sh
python3 scripts/sync_derivatives.py --apply "/absolute/path/to/authorly"
python3 scripts/sync_derivatives.py --check "/absolute/path/to/authorly"
```

The commands read the canonical checkout entry. They honor the checkout entry’s derivative-source pin, if present, and verify that the consumer is a recognized derivative and explicitly links to the shared file. Check mode returns 0 when current, 1 when a refresh is due, and 2 for invalid input or local changes requiring attention. Apply checks every target before writing. A second apply on current files does nothing.

## Set up another checkout

Pass one or more derivative directories explicitly, or list their absolute paths in a JSON array at `.eloquent-local/consumers.json`. Include each maintained source and each installed copy you want to update. To use a different registry, pass `--registry PATH`. The machine-local default registry is excluded from version control. The sync command uses Python 3 on macOS or Linux. Hosts consuming the generated Markdown need only their ordinary skill loader.

Keep local edits to the generated files until their intent is understood. Move an approved change to its owning source and regenerate. The synchronizer rejects an unrecognized local edit instead of silently discarding it. To return to an earlier shared version, use the earlier reviewed entry and references in the canonical checkout and run the same sync and check. Voice samples and authoring files remain outside that operation.
