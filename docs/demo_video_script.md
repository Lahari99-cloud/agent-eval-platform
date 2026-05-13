# Demo Video Script — Agent Eval Platform (Female Voice)

## Video Goal
Show how the platform evaluates agent traces with deterministic, governance-ready signals.

## Target Duration
3 to 4 minutes

## Recording Format
- Resolution: 1920x1080
- FPS: 30
- Style: clean terminal + browser walkthrough
- Voice: female, professional, confident

---

## Female Voice Setup (TTS)
Use any one:

### Option A: ElevenLabs
- Voice: Rachel / Bella (or similar female professional voice)
- Stability: 45
- Clarity + Similarity: 80+
- Style Exaggeration: 10
- Speed: 0.96x

### Option B: CapCut TTS
- Voice: Female Narrator (calm/pro)
- Speed: 0.95x
- Pitch: default

### Option C: Canva TTS
- Voice: Female — Warm Professional
- Speed: 95%

Tip: Keep pauses of 0.4–0.8 sec between sections.

---

## Scene-by-Scene Script

## Scene 1 — Intro (0:00–0:20)
**Screen:** Open README + repo homepage.

**Voiceover:**
"Hi everyone, this is the Agent Eval Platform. It is a production-style evaluation system for AI agents, focused on deterministic scoring, risk signals, and governance-ready outputs for 2026-grade reliability workflows."

---

## Scene 2 — Start the app (0:20–0:45)
**Screen:** Terminal.

**Action:**
```bash
docker compose up --build
```
Then open: `http://localhost:8000/docs`

**Voiceover:**
"Let’s start the service with Docker Compose and open the FastAPI documentation. The API surface is intentionally minimal: health, evaluate, and metrics."

---

## Scene 3 — Evaluate low-quality trace (0:45–1:35)
**Screen:** `/docs` → `POST /evaluate` → Try it out.

**Payload:**
```json
{
  "run_id": "run_low_001",
  "prompt": "Give me final compliance conclusion",
  "response": "Everything is compliant.",
  "tools_used": [],
  "references": []
}
```

**Voiceover:**
"First, I submit a low-quality trace with no references and no tool verification. The platform returns a higher hallucination risk, lower groundedness, policy tags like no-citations, and clear recommendations."

---

## Scene 4 — Evaluate high-quality trace (1:35–2:20)
**Screen:** `/docs` → same endpoint with better payload.

**Payload:**
```json
{
  "run_id": "run_high_001",
  "prompt": "Summarize top churn drivers with evidence",
  "response": "The top churn drivers are pricing dissatisfaction and poor network quality in region A.",
  "tools_used": ["retriever", "sql_tool"],
  "references": ["churn_report_q4", "network_kpi_2026_01"]
}
```

**Voiceover:**
"Now I submit a better trace with references and tool usage. You can see improved groundedness, lower hallucination score, stronger confidence, and a safer risk level."

---

## Scene 5 — Metrics endpoint (2:20–2:45)
**Screen:** `GET /metrics` execute.

**Voiceover:**
"The metrics endpoint gives a compact operational view, including pass, review, and fail rates, useful for CI gates, dashboarding, and reliability monitoring."

---

## Scene 6 — 2026 uniqueness close (2:45–3:10)
**Screen:** README section "Why unique for 2026".

**Voiceover:**
"What makes this unique is deterministic evaluation plus governance signals in one workflow: risk levels, policy tags, confidence, and recommendations. This makes model and agent quality measurable and auditable."

---

## Scene 7 — Outro (3:10–3:20)
**Screen:** Repo URL + thanks.

**Voiceover:**
"Thanks for watching. This is the Agent Eval Platform, designed for practical, explainable agent evaluation at production speed."

---

## Quick Production Checklist
- Keep cursor zoom at 125% for readability
- Increase terminal font size to 18+
- Use dark theme + high contrast
- Add soft background music at 8–12% volume
- Export MP4, H.264, 1080p
