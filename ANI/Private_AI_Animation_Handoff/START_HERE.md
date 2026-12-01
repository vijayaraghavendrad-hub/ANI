# Start here — Independent Private AI Animation Studio

This project is **not Liveel AI**. Read `Coworker_Guide.pdf` first. Your teammate is training and improving the animation engine. Your assignment is to build the application in your own repository, using mock data until the engine owner approves integration.

## Start on your own computer

1. Extract this ZIP into a new folder, e.g. `private-animation-app-handoff`. Do not extract into `~/animation-ai`.
2. Use Python 3.10+ (no extra Python packages). From the extracted folder run `python3 mock/server.py` (Windows: `py mock/server.py`).
3. In another terminal run `python3 mock/test_mock.py`. Open `http://127.0.0.1:8765/v1/capabilities` in your browser. The worker is simulated, not AI.
4. Create a separate Git repository for your application. Build the frontend against `API_CONTRACT.md`. Use a same-origin local development proxy to forward `/v1` to `http://127.0.0.1:8765` (no public exposure).
5. Submit A1 + A2 for review before proceeding to A3–A6. No model download, GPU, cloud API, paid credits or authentication needed for this phase.

## Files
- `Coworker_Guide.pdf` — complete simple handoff.
- `TASK_CHECKLIST.md` — implementation tasks and acceptance tests.
- `API_CONTRACT.md` — proposed versioned API and future integration rules.
- `example_storyboard.json` — illustrative structured plan, not AI-generated.
- `mock/server.py` — runnable CPU-only simulated worker (in-memory, not production).
- `mock/test_mock.py` — HTTP smoke test.
- `mock/demo.mp4` — existing 8-second square prototype; silent, 512×512, 4 fps. Not a finished film. Every completed mock job returns the same clip regardless of requested settings.

## Non-interference rules
No access to the AI owner's machine, repository, virtual environment, GPU, checkpoint, training data or outputs. No copying private credentials. Never invoke training from the app. A real worker requires owner approval, versioned API agreement, a separate output directory, authenticated access and mutually exclusive GPU scheduling. Until then, stay in mock mode.
