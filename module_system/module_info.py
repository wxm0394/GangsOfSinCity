import os

# Default export directory is the mod root (one level above module_system/).
# Override with MB_EXPORT_DIR=/path/to/out/ for test builds.
export_dir = os.environ.get("MB_EXPORT_DIR", "../")
if not export_dir.endswith("/"):
    export_dir += "/"
