# BookLoop visual improvements

This update adds:
- Smooth horizontal transitions to the existing homepage featured-book carousel.
- More vertical and horizontal spacing between marketplace cards.
- Eight additional catalogue books in `src/seed.py`.
- A subtle snowfall overlay when visitors navigate between internal pages.
- Existing login/authentication logic is preserved because the inspected code already normalizes email, hashes passwords, validates credentials, protects logout, and checks redirect targets.

## Important: making the new books appear as listings

The seed script always adds the eight new book records. Demo marketplace listings are intentionally opt-in, matching the existing project design. To create sample listings for the seeded books, set `SEED_DEMO_DATA=true` in the environment used when `python -m src.seed` runs.

For local testing:
```bash
cd ~/BookLoop
source .venv/bin/activate
SEED_DEMO_DATA=true python -m src.seed
```

For Render, add `SEED_DEMO_DATA=true` as an environment variable only if you want the demo seller's sample listings to appear in the live marketplace. The app's startup command runs the seed script during deployment.

The sample seller's password is generated randomly by the seed script, so these listings are demonstration inventory, not a user account intended for sign-in.

## Authentication test command
```bash
pytest -q tests/test_auth.py tests/test_auth_login.py tests/test_auth_service.py
```
