# GROW-3485 Blueprint fixtures

render.yaml fixtures for manually testing Render Blueprint Create (renderinc/api#37189).

- [GROW-3498 production endpoint verification](grow-3498/README.md): one paid
  web service with manual and generated environment variables and a versioned
  HTTP response.
- [Full stack](full-stack/render.yaml): Postgres, Key Value, web service,
  worker, and cron job, wired together with `fromDatabase` and `fromService`.
  Everything builds from this repository with the Python standard library.
