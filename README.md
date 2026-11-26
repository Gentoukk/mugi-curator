# Mugi-Curator

Modular Python workflow template for curating lifestyle and productivity items, estimating net prices after point rewards, masking exact model SKUs, generating length-checked `#PR` drafts, and deduplicating items locally via JSON.

## Quick Start (Mock Mode)

cd mugi-curator-github
cp .env.example .env
python3 src/main.py

## Planned Next Steps

- Connect live product search endpoints and guarded API publishing after account warm-up.
- Migrate scheduled execution to serverless cloud components (EventBridge, Lambda, S3).
