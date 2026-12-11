# GROW-3908 planview test plans

`render.yaml` makes the `all-types-create` and `all-types-update` plans in
renderinc/api `pkg/iac/plan/publicplan/testdata/plans`. Their commits on this
branch are the two steps:

1. Create step (`b06cf86`, then `eae3b40`): sync it on an empty workspace and approve it.
2. Before the update step, create these outside any Blueprint through the REST
   API, so the update adopts them: Postgres `pv-db2` (free), Key Value
   `pv-kv2` (free), env group `pv-evg2`, workflow `pv-wf2`, build source
   `pv-bs2`, and the Docker registry credential `pv-regcred`.
3. Update step (this commit and the next): turn off auto-sync, then plan a sync. Do not approve it.

The workspace needs a team tier, because root previews need one, and
Tier 3 or above for the update step's `ipAllowList` on `pv-image`. It also
needs the vexi flags `artifact_reuse` and `workflow_rollout` (namespace) and
`oauth_proxy` (owner ID).
