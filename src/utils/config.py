"""
config.py

Responsible for loading, validating and exposing project configuration
from YAML files in a type-safe way.

Author: Data Science Team
Project: Datarisk Credit Risk Scoring
"""

from __future__ import annotations

import os
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict, Optional

import yaml


# ---------------------------------------------------------------------------
# Project root resolution
# ---------------------------------------------------------------------------

def find_project_root(marker: str = "pyproject.toml") -> Path:
    """Walk upwards from current file until the project root is found.

    Args:
        marker: Filename that identifies the project root.

    Returns:
        Path to the project root.

    Raises:
        FileNotFoundError: If the marker cannot be found.
    """
    current = Path(__file__).resolve()
    for parent in [current] + list(current.parents):
        if (parent / marker).exists():
            return parent
    raise FileNotFoundError(
        f"Could not find project root (marker '{marker}' not found)."
    )


PROJECT_ROOT: Path = find_project_root()


# ---------------------------------------------------------------------------
# Dataclasses (type-safe configuration)
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class ProjectConfig:
    name: str = "datarisk-credit-risk"
    version: str = "0.1.0"
    random_seed: int = 42


@dataclass(frozen=True)
class PathsConfig:
    raw_data: str = "data/raw"
    processed_data: str = "data/processed"
    models: str = "models"
    figures: str = "reports/figures"
    logs: str = "logs"

    def resolve(self, key: str) -> Path:
        """Return absolute path for a given key."""
        relative = getattr(self, key)
        return PROJECT_ROOT / relative


@dataclass(frozen=True)
class DataFilesConfig:
    cadastral: str = "base_cadastral.csv"
    info: str = "base_info.csv"
    pagamentos_dev: str = "base_pagamentos_desenvolvimento.csv"
    pagamentos_test: str = "base_pagamentos_teste.csv"


@dataclass(frozen=True)
class DataConfig:
    files: DataFilesConfig = field(default_factory=DataFilesConfig)
    separator: str = ";"
    encoding: str = "utf-8"
    decimal: str = "."


@dataclass(frozen=True)
class TargetConfig:
    delay_threshold_days: int = 5
    name: str = "inadimplencia"


@dataclass(frozen=True)
class ValidationConfig:
    test_size: float = 0.2
    strategy: str = "time"  # "time" | "random"


@dataclass(frozen=True)
class ModelParams:
    n_estimators: int = 200
    max_depth: int = 6
    learning_rate: float = 0.05
    subsample: float = 0.8
    colsample_bytree: float = 0.8
    min_samples_leaf: int = 50
    n_jobs: int = -1


@dataclass(frozen=True)
class ModelingConfig:
    baseline_strategy: str = "most_frequent"
    random_forest: ModelParams = field(default_factory=lambda: ModelParams(n_estimators=200, max_depth=8))
    xgboost: ModelParams = field(default_factory=lambda: ModelParams(n_estimators=300, max_depth=6))
    lightgbm: ModelParams = field(default_factory=lambda: ModelParams(n_estimators=300, max_depth=6))


@dataclass(frozen=True)
class FeaturesConfig:
    categorical_encoding: str = "target"
    numerical_scaling: bool = False
    missing_indicator: bool = True


@dataclass(frozen=True)
class LoggingConfig:
    level: str = "INFO"
    format: str = "{time:YYYY-MM-DD HH:mm:ss} | {level} | {message}"


@dataclass(frozen=True)
class AppConfig:
    """Root configuration object."""

    project: ProjectConfig = field(default_factory=ProjectConfig)
    paths: PathsConfig = field(default_factory=PathsConfig)
    data: DataConfig = field(default_factory=DataConfig)
    target: TargetConfig = field(default_factory=TargetConfig)
    validation: ValidationConfig = field(default_factory=ValidationConfig)
    modeling: ModelingConfig = field(default_factory=ModelingConfig)
    features: FeaturesConfig = field(default_factory=FeaturesConfig)
    logging: LoggingConfig = field(default_factory=LoggingConfig)


# ---------------------------------------------------------------------------
# Loader
# ---------------------------------------------------------------------------

_CONFIG_CACHE: Optional[AppConfig] = None


def _dict_to_dataclass(cls: type, data: Dict[str, Any]) -> Any:
    """Recursively convert a nested dict into the corresponding dataclass."""
    if not isinstance(data, dict):
        return data

    field_types = {f.name: f.type for f in cls.__dataclass_fields__.values()}  # type: ignore
    kwargs = {}

    for key, value in data.items():
        if key not in field_types:
            continue
        field_type = field_types[key]

        # Handle nested dataclasses
        origin = getattr(field_type, "__origin__", None)
        if origin is None and hasattr(field_type, "__dataclass_fields__"):
            kwargs[key] = _dict_to_dataclass(field_type, value)
        else:
            kwargs[key] = value

    return cls(**kwargs)


def load_config(
    config_path: Optional[str | Path] = None,
    force_reload: bool = False,
) -> AppConfig:
    """Load configuration from YAML file.

    Args:
        config_path: Path to the YAML file. Defaults to configs/default.yaml.
        force_reload: If True, ignore cache and reload from disk.

    Returns:
        Fully typed AppConfig instance.
    """
    global _CONFIG_CACHE

    if _CONFIG_CACHE is not None and not force_reload:
        return _CONFIG_CACHE

    if config_path is None:
        config_path = PROJECT_ROOT / "configs" / "default.yaml"
    else:
        config_path = Path(config_path)

    if not config_path.exists():
        raise FileNotFoundError(f"Config file not found: {config_path}")

    with open(config_path, "r", encoding="utf-8") as f:
        raw: Dict[str, Any] = yaml.safe_load(f) or {}

    # Manual mapping because of nested structure differences
    project = ProjectConfig(**raw.get("project", {}))
    paths = PathsConfig(**raw.get("paths", {}))

    data_raw = raw.get("data", {})
    files_raw = data_raw.pop("files", {})
    data = DataConfig(
        files=DataFilesConfig(**files_raw),
        **{k: v for k, v in data_raw.items() if k in DataConfig.__dataclass_fields__},
    )

    target = TargetConfig(**raw.get("target", {}))
    validation = ValidationConfig(**raw.get("validation", {}))

    modeling_raw = raw.get("modeling", {})
    rf_raw = modeling_raw.get("random_forest", {})
    xgb_raw = modeling_raw.get("xgboost", {})
    lgb_raw = modeling_raw.get("lightgbm", {})

    modeling = ModelingConfig(
        baseline_strategy=modeling_raw.get("baseline", {}).get("strategy", "most_frequent"),
        random_forest=ModelParams(**{k: v for k, v in rf_raw.items() if k in ModelParams.__dataclass_fields__}),
        xgboost=ModelParams(**{k: v for k, v in xgb_raw.items() if k in ModelParams.__dataclass_fields__}),
        lightgbm=ModelParams(**{k: v for k, v in lgb_raw.items() if k in ModelParams.__dataclass_fields__}),
    )

    features = FeaturesConfig(**raw.get("features", {}))
    logging_cfg = LoggingConfig(**raw.get("logging", {}))

    config = AppConfig(
        project=project,
        paths=paths,
        data=data,
        target=target,
        validation=validation,
        modeling=modeling,
        features=features,
        logging=logging_cfg,
    )

    _CONFIG_CACHE = config
    return config


def get_config() -> AppConfig:
    """Convenience accessor that uses the cached config."""
    return load_config()
