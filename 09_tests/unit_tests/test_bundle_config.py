"""Offline CI checks that run on every push and pull request.

These tests need no Databricks connection: they guard the bundle
configuration file so a bad edit fails CI before it reaches the
validate-and-deploy stage.
"""

from pathlib import Path

import yaml

REPO_ROOT = Path(__file__).resolve().parents[2]
BUNDLE_FILE = REPO_ROOT / "databricks.yml"


def test_bundle_file_exists():
    assert BUNDLE_FILE.is_file(), f"{BUNDLE_FILE} not found"


def test_bundle_has_required_keys():
    config = yaml.safe_load(BUNDLE_FILE.read_text())
    assert isinstance(config, dict), "databricks.yml must be a mapping"
    assert config.get("bundle", {}).get("name"), "bundle.name must be set"


def test_bundle_defines_dev_and_prod_targets():
    config = yaml.safe_load(BUNDLE_FILE.read_text())
    targets = config.get("targets", {})
    assert "dev" in targets, "dev target missing"
    assert "prod" in targets, "prod target missing"
    assert targets["dev"].get("default") is True, "dev must be the default target"
    assert targets["dev"].get("mode") == "development"
    assert targets["prod"].get("mode") == "production"
