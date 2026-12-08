# Security

Found a security problem in Muzli, in the Muzli MCP server at mcp.muz.li, or in this repo? Email security@muz.li with what you found and the steps to reproduce it. Please don't open a public issue for it.

We reply within 5 business days. There is no paid bug bounty.

## What this repo installs

The plugin adds the Muzli skill, which is instructions in Markdown, and the address of the Muzli MCP server. Nothing in it runs on your machine. You sign in to Muzli in your browser, and your AI tool keeps the token, not this repo.

`scripts/well_known.py` is a maintainer tool that writes the skill files muz.li serves. Installing the plugin doesn't run it.
