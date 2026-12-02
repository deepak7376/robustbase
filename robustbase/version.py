from importlib.metadata import PackageNotFoundError, version

# The version comes from the git tag at build time (see setup.py); don't hardcode it.
try:
    __version__ = version("robustbase")
except PackageNotFoundError:  # running from a source checkout that isn't installed
    __version__ = "unknown"
