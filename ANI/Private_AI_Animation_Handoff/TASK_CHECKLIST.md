# Application development checklist

## A1 — Studio UI (first assignment)
- [ ] Project name, prompt, style (2D/anime/handcrafted/stylized), duration (8–120 s target), ratio (9:16 or 16:9), auto quality.
- [ ] Prompt validation and clear demo mode banner.
- [ ] Responsive layout, accessible labels, keyboard input and preview player.
- [ ] No misleading claim of real generation.

## A2 — Job manager (first assignment)
- [ ] API adapter: submit, poll, cancel, fetch video; retry creates a new job.
- [ ] Show queued/running/completed/failed/cancelled. Stop polling on terminal states.
- [ ] Use bounded polling, clear network errors and no silent retry loops.
- [ ] Save project history locally; handle expired jobs after mock restart.
- [ ] Show requested settings separately from actual video metadata.
- [ ] Submit screenshots, source, startup instructions and smoke-test results.

## A3 — Director and storyboard (after A1/A2 review)
- [ ] Editable structured story plan with stable scene and character IDs.
- [ ] Each scene includes action, setting, camera, duration and narration.
- [ ] Validate durations sum to request, references exist, IDs unique.
- [ ] Use deterministic templates first. Do not add external LLM calls or download a new model without approval.

## A4 — Project and character library
- [ ] Local storage for project, scene plan, character descriptions and approved reference metadata.
- [ ] Separate storage owned by coworker; no shared engine filesystem.
- [ ] Safe file imports and unique output names.

## A5 — Audio and media assembly
- [ ] Assemble local demo clips with FFmpeg; support owned/licensed audio files.
- [ ] Test clip timing, narration alignment, music/SFX mixing and export.
- [ ] Handle missing inputs, invalid media, cancellation and nonzero process exit.
- [ ] Narration provider remains pluggable. Real automated audio generation is a future feature.

## A6 — Integration readiness
- [ ] Replaceable mock/live worker adapter with explicit mode and API version checks.
- [ ] Capability negotiation, actual output metadata and user-approved quality changes.
- [ ] Real worker disabled until AI owner authorizes integration.
- [ ] Joint review; isolated one-job smoke test only after owner approval. No concurrent training/inference by default.
- [ ] Document rollback to mock mode and ensure owner repository remains untouched.
