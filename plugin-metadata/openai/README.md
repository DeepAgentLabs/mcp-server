# OpenAI-only package files

The portable `plugin.json` and `mcp.json` belong at the root of the OpenAI
candidate ZIP. The skill display files belong in `skills/<name>/agents/openai.yaml`. The builder at `scripts/prepare_submission.py` combines them with the shared
source in `plugins/deepagentlabs`.

Keep this directory outside the folder submitted to Claude. Its directory
policy can classify `agents/` paths as restricted agent components, even when
their YAML content is only OpenAI UI metadata. Workflow instructions remain in
the shared source skills.

The original 1254 px icon also lives here, under `.claude-plugin/icon.png`.
OpenAI ZIP assembly overlays it onto the smaller Claude source icon, preserving
OpenAI's minimum 256 px logo requirement. The Claude folder uses the existing
152 px Control Tower brand asset (34,319 bytes), keeping all bundled images
below the unverified organization's 500 KiB aggregate limit.
