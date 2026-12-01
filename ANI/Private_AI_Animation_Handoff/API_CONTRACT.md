# Proposed API contract v1 — mock first

Local base URL: `http://127.0.0.1:8765/v1`. This contract is a proposal for joint review, not an implemented real-model interface. JSON requests/responses use UTF-8. Use a same-origin development proxy; the demo intentionally does not enable cross-origin requests.

## GET /capabilities
Returns `api_version`, `mode`, `real_generation`, `styles`, `aspect_ratios`, `duration_seconds`, `qualities`, and `note`. A real worker must report verified capabilities instead of the UI target range.

## POST /jobs
Example JSON:
```json
{"prompt":"A warrior discovers a glowing sword in a temple.","style":"handcrafted","duration_seconds":16,"aspect_ratio":"16:9","quality":"auto"}
```
`prompt` nonempty string up to 4000 characters; duration integer 8–120; style one of `2d`, `anime`, `handcrafted`, `stylized`; ratio `9:16` or `16:9`; quality `auto` only. HTTP 202 returns `job_id`, `status`, `progress`, `mode`, `request`, `output`, `error`. Invalid requests return 400 with `error`. A mock prompt exactly `MOCK_FAIL` simulates a job failure. Every successful job returns the same sample clip, not requested settings.

## GET /jobs/{job_id}
HTTP 200 job object or 404. Status enum: `queued`, `running`, `completed`, `failed`, `cancelled`. `progress` is simulated 0–100; terminal cancellation/failure may be below 100. Poll at about one-second intervals. On success `output` includes `video_url`, `duration_seconds`, `width`, `height`, `fps`, `audio` and `is_demo`. URL is relative to the local server root. `error` is null or a human-readable string. Never show simulated progress as actual GPU progress.

## POST /jobs/{job_id}/cancel
200 with current status. Terminal jobs are unchanged. Unknown IDs return 404. Retry by submitting a new job; no automatic retries.

## GET /jobs/{job_id}/video
200 `video/mp4` for completed jobs; 409 if not complete; 404 for unknown jobs. The demo is an 8-second 512×512, 4 fps silent MP4. No range support is required for this tiny sample. Future production media delivery needs appropriate range support and authorization.

## Important implementation limits
Mock state is in memory, resets on restart, and is not production-ready. No authentication, persistent queue, model execution, scheduling or external network calls. It binds to localhost only. The real API must use authorization, bounded queues, validated structured plans, actual progress where available, safe cancellation and a separately versioned worker adapter. Never add training routes. Do not send arbitrary shell commands or server file paths from the UI. Real GPU access requires explicit owner approval and scheduling coordination.
