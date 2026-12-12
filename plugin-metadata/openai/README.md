# OpenAI skill display metadata

These files belong in `skills/<name>/agents/openai.yaml` in the OpenAI candidate
ZIP. The builder at `scripts/prepare_submission.py` combines them with the shared
source in `plugins/deepagentlabs`.

Keep this directory outside the folder submitted to Claude. Its directory
policy can classify `agents/` paths as restricted agent components, even when
their YAML content is only OpenAI UI metadata. Workflow instructions remain in
the shared source skills.
