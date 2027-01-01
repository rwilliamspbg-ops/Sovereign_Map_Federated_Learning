# `exec /usr/local/bin/python: operation not permitted` — real root cause

## Symptom

```
$ docker logs sovereign-backend
exec /usr/local/bin/python: operation not permitted   (repeats forever)

$ docker ps
sovereign-backend   Restarting (255)
sovereign_map_federated_learning-auto-tuner-1   Restarting (255)
sovereign-tokenomics-metrics   Restarting (255)
```

Compose then reports:

```
✘ Container sovereign-backend   Error dependency backend failed to start
dependency failed to start: container sovereign-backend is unhealthy
curl: (7) Failed to connect to localhost port 8000 after 0 ms
make: *** [Makefile:91: stack-verify] Error 7
```

Every service with `security_opt: no-new-privileges:true` is affected:
`backend`, `node-agent` (and its profiles), `auto-tuner`, `tokenomics-metrics`.
Services without it (`prometheus`, `grafana`, `alertmanager`) start fine.

## Root cause: Docker is installed as a **snap**

```
$ snap list docker
docker   29.8.0   3613   latest/stable   canonical**

$ ps aux | grep dockerd
root  dockerd --group docker --exec-root=/run/snap.docker \
      --data-root=/var/snap/docker/common/var-lib-docker ...
```

The snap-packaged `dockerd` runs under snapd's own AppArmor confinement,
`snap.docker.dockerd`. That profile grants container execs by emitting
**unsafe** profile transitions:

```
change_profile unsafe /usr/local/bin/python -> docker-default,
```

When a container sets `no-new-privileges`, `no_new_privs` is set on the
process, and the kernel refuses *unsafe* profile transitions for such
processes. The first `execve` of the entrypoint is therefore denied and the
container dies before running anything.

Proof — the kernel log right after a crash:

```
$ journalctl -k --since "20 seconds ago" | grep -i apparmor
audit: type=1400 ... apparmor="DENIED" operation="exec" class="file"
  info="no new privs" error=-1 profile="snap.docker.dockerd"
  name="/usr/local/bin/python" comm="runc:[2:INIT]"
  requested_mask="x" denied_mask="x" fsuid=0 ouid=0 target="docker-default"
```

## Isolation tests (one variable at a time)

| Flags                                                     | Result |
|-----------------------------------------------------------|--------|
| (none)                                                    | ok     |
| `--cap-drop ALL`                                          | ok     |
| `--cap-drop ALL --cap-add CHOWN --cap-add SETUID --cap-add SETGID` | ok |
| `-u 10001:10001` (any user)                               | ok     |
| `--security-opt no-new-privileges:true`                   | **operation not permitted** |
| `--security-opt apparmor=unconfined` + `no-new-privileges:true` | **operation not permitted** |

So `cap_drop` / `cap_add` / the image / the UID are all innocent.
`no-new-privileges:true` alone is the trigger, and `apparmor=unconfined`
does **not** help — that only swaps the *container's* profile, while the
denial comes from the *daemon's* (snap's) confinement, which a
container-level option cannot reach.

Non-Python entrypoints fail the same way, confirming it is not image-specific:

```
$ docker run --rm --security-opt no-new-privileges:true alpine /bin/echo hi
exec /bin/echo: operation not permitted
```

Known snapd limitation: LP #1908448.

## Fixes

### A. Remove `no-new-privileges` (works with snap Docker, immediate)

Delete the `security_opt: - no-new-privileges:true` entry from the affected
services in `docker-compose.full.yml`. The stack comes up; you lose that one
hardening flag (it blocks gaining privileges inside the container — relevant
only if a container is ever compromised).

### B. Replace snap Docker with apt Docker (keeps the hardening flag)

```
sudo snap remove docker
curl -fsSL https://get.docker.com | sudo sh     # or docs.docker.com/engine/install/ubuntu
sudo usermod -aG docker $USER
```

This removes the snap confinement entirely, so `no-new-privileges:true` works.
Cost: the data root moves from `/var/snap/docker/common/var-lib-docker`
to `/var/lib/docker`, so images must be re-pulled / re-built. Anything on
host bind-mounts (`backend_data` is a named volume, so re-created) is affected;
check `docker volume` contents first.

## Verify

```bash
docker run --rm --security-opt no-new-privileges:true \
  --entrypoint /usr/local/bin/python \
  sovereign_map_federated_learning-backend:latest -c "print('ok')"
```

Must print `ok` (fix B), or remove the flag and confirm (fix A). Then:

```bash
make stack-up && make stack-verify
```

## Secondary bugs (all fixed)

Once the containers could actually run, three more real bugs surfaced. All are
fixed in `docker-compose.full.yml`.

### 1. Bind-mount target typos

`/ap./scripts/...` and `/etc/prometheu./...` — Docker silently creates the
misspelled directory, so the mount "succeeds" while the file lands where nothing
reads it. Corrected to the real paths.

### 2. Exporter mount targets pointed at the wrong directory

`auto-tuner`, `tokenomics-metrics`, `tpm-metrics`, `fl-performance` and the
backend's `tpm_cert_manager` all mounted to `/app/scripts/<name>.py`, but their
commands run `python <name>.py` with `working_dir: /app`, and the backend does
`from tpm_cert_manager import ...`. All targets corrected to `/app/<name>.py`.

### 3. `backend_data` volume owned by uid 10001, container runs as root

The backend image (`Dockerfile`, which compose builds) sets no `USER`, so the
container runs as uid 0 — but the `backend_data` volume was seeded with
`/app/data` owned by uid 10001 (left over from a build of
`Dockerfile.backend.optimized`, which chowns `/app` to its `appuser`). With
`cap_drop: ALL`, root loses `CAP_DAC_OVERRIDE`, so uid 0 cannot write a
directory it does not own:

```
PermissionError: [Errno 13] Permission denied: '/app/data/verification_policy_state.json'
```

Fixed by aligning the volume with the container's uid:

```
docker run --rm -v sovereign_map_federated_learning_backend_data:/data \
  alpine:latest chown -R 0:0 /data
```

If you later switch compose to `Dockerfile.backend.optimized` (which sets
`USER appuser`, uid 10001), chown that volume to `10001:10001` instead.

### 4. Empty stray directories at the repo root

`./hardware_auto_tuner.py/`, `./tokenomics_metrics_exporter.py/`,
`./tpm_cert_manager.py/` are empty directories at the repo root (Docker creates
them when a bind-mount source is missing). The real files live in `scripts/`.
Harmless, but they can be deleted.
