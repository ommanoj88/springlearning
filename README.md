# 🌱 Spring on Kubernetes — Learning Garden

A free, beginner-first companion to the (locked) LinkedIn course
**"Spring on Kubernetes — Deploying and Managing Cloud-Native Applications."**

A long-scroll, magazine-style learning notebook covering the entire course path —
from a blank Java file to a multi-pod, monitored, CI-deployed service —
with hand-drawn SVG diagrams, ~30 code samples, and zero jargon walls.

## Run it in one command

```bash
python3 run.py
```

That's it. The Python launcher:
- Verifies Node.js is installed
- Starts the local server on `http://localhost:3000`
- Opens your default browser

To run without opening the browser:

```bash
python3 run.py --no-open
```

To stop: press `Ctrl+C`.

## Or run directly with Node

```bash
node server.js
```

No `npm install` needed — the server uses only Node's built-in `http` module.

## What's inside

| Chapter | What you'll learn |
|---|---|
| **00 · Introduction & Setup** | Spring↔Kubernetes mental model, the 7 tools, install commands, the daily dev loop |
| **01 · Cloud-Native Spring** | `spring init`, `@Entity`, `JpaRepository`, `@RestController`, logging, Actuator metrics |
| **02 · Spring Images** | What containers are, buildpacks, multi-stage Dockerfiles, registries, GraalVM native images |
| **03 · Deploying to Kubernetes** | Cluster ↔ pods ↔ nodes, Deployment + Service + Ingress YAML, monitoring, Helm |
| **04 · Tests · CI/CD · Security** | Testing pyramid, GitHub Actions, the four-layer security stack |
| **★ · Next steps** | A 30-day study plan + free reading list |

## File layout

```
spring-k8s-app/
├── run.py              ← Python launcher
├── server.js           ← Tiny static-file server (no deps)
├── README.md
└── public/
    ├── index.html      ← All chapter content
    ├── styles.css      ← Theme (white + forest green)
    └── script.js       ← Scroll reveals, progress bar
```

## Design

- **Theme:** white paper + forest green ink, no generic AI gradients
- **Typography:** Fraunces (display serif) + Bricolage Grotesque (body) + JetBrains Mono (code)
- **Diagrams:** 12 custom SVGs, hand-built
- **Code samples:** Java, YAML, Dockerfile, shell, GitHub Actions

Built for absolute beginners — every concept is anchored in something you already understand.

---

*Light a candle, not a server. 🌿*
