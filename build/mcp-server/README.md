# migasfree MCP Server

Docker build context for the `migasfree/mcp-server` image, exposing database query tools and documentation resources to AI clients over MCP.

## Documentation Corpus (`defaults/app/docs/`)

Static documentation files placed in `defaults/app/docs/` are baked into `/app/docs` at image build time (see [Dockerfile](Dockerfile)) and indexed in [documentation_index.md](defaults/app/docs/documentation_index.md).

Three files in this corpus are generated from the **[fun-with-migasfree-v5](https://github.com/migasfree/fun-with-migasfree-v5/)** book repository:

- `migasfree-user-manual.md`: Complete unabridged user manual in English.
- `migasfree-ai-cheatsheet.md`: Compact semantic technical reference for AI agents in English.
- `faq.md`: Frequently Asked Questions (FAQ) and troubleshooting guide in English (generated from `annex08-faq.rst`).

### Updating Book Documentation from `fun-with-migasfree-v5`

1. Ensure the English `.po` translations in the book repository are up to date if Spanish `.rst` chapters were modified.
2. Generate the English Markdown artifacts from the book repository:
   ```bash
   cd /path/to/fun-with-migasfree-v5
   bash run.sh md
   ```
3. Copy the generated files into this service's documentation directory:
   ```bash
   cp /path/to/fun-with-migasfree-v5/book/build/md/en/migasfree-user-manual.md \
      /path/to/fun-with-migasfree-v5/book/build/md/en/migasfree-ai-cheatsheet.md \
      /path/to/fun-with-migasfree-v5/book/build/md/en/faq.md \
      /path/to/migasfree-swarm/build/mcp-server/defaults/app/docs/
   ```
4. Rebuild the `mcp-server` Docker image and redeploy the service:
   ```bash
   cd /path/to/migasfree-swarm/build
   ./build.sh mcp-server
   ```
