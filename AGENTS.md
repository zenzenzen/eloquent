# Working on Eloquent

This checkout owns the general Eloquent skill. Its GEM workspace ID is `eloquent`. Begin in the Git root that contains this file. Pin that ID on every GEM command.

1. Identify the reader, requested change, affected skill and evidence needed to decide it. For work on this repository, validate the inventory and compile the intake packet.

   ```sh
   graph-engineering-magic --workspace . --workspace-id eloquent validate
   graph-engineering-magic --workspace . --workspace-id eloquent context compile --request .gem/requests/intake.json --markdown
   ```

2. Start from the current general instructions in `SKILL.md`. For a comparison, record the exact baseline, candidate and shared reference digests. The [revision history](revisions/README.md) identifies the inputs used by earlier experiments and distinguishes the public edition from the research baseline. Use only shareable examples in public archives. The [obvious-slop trial](tests/evaluations/obvious-slop-2026-11-27/README.md) includes the public inputs, writer outputs and blind judgments.
3. Load a derivative skill only when its behavior is at issue. Compile `.gem/requests/authorly.json` for the public fiction-craft example. Use the update guide and machine-local consumer registry to locate the selected skill’s source and distinguish it from installed copies. Keep personal samples and other private evidence in their owning projects.
4. For a proposed promotion compile `.gem/requests/promotion.json`. Run the relevant fixtures using their grading instructions. Compare complete outputs under matched conditions, including fidelity to the source, the writer’s voice and the requested format. Use native loader checks for discovery and retrieval claims. Record the decision before propagating a changed base. The `november-retest.json` request includes the November claim-support decision. Use `november-voice-trial.json` for the separate .5–.7 voice trials. When a user asks to preview the experimental .7 voice guide, compile `creative-voice-preview.json`. Its source stays under the revision directory. Routine editing uses the root entry.
5. After a change, inspect the consumers reported by GEM. Follow `docs/skill-updates.md` for synchronization and checks in affected packages. An installed snapshot can have a different revision from the checkout.

   ```sh
   graph-engineering-magic --workspace . --workspace-id eloquent graph impact --changed SKILL.md
   ```

For another changed source, substitute its repository-relative path. Read changed evidence in the original file before updating the corresponding SHA-256 in `.gem/records.json`. Review the relationships that cite that evidence. Run `validate`, `graph build`, then compile the affected packet again. Project records hold paths, hashes and relationships. Compiled packets contain source text and stay local.
