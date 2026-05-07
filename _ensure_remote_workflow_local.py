def _ensure_remote_workflow_local(
    *,
    workspace_root: Path,
    repo_name: str,
    workflow_path: str,
    ref: str,
    token: str | None,
    remote_cache: dict[tuple[str, str, str], Path],
    created_files: set[Path],
) -> tuple[Path, Path]:
    key = (repo_name, workflow_path, ref)
    cached = remote_cache.get(key)
    
    owner, repo = repo_name.split("/", 1)
    repo_root = (
        workspace_root
        / REUSABLE_VENDOR_DIR
        / _sanitize_segment(owner)
        / _sanitize_segment(repo)
        / _sanitize_segment(ref)
    )

    if cached is not None:
        return cached, repo_root

    local_target = repo_root / workflow_path
    if local_target.exists():
        remote_cache[key] = local_target
        return local_target, repo_root

    content = _fetch_github_file_content(
        repo_name=repo_name,
        path=workflow_path,
        ref=ref,
        token=token,
    )
    local_target.parent.mkdir(parents=True, exist_ok=True)
    if not local_target.exists():
        created_files.add(local_target)
    local_target.write_text(content, encoding="utf-8")
    remote_cache[key] = local_target
    return local_target, repo_root
