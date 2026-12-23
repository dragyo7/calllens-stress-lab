"""Skip the tests that read real benchmark audio when the data folder is not there (a fresh clone, CI)."""
import os
from pathlib import Path

import pytest

NEEDS_DATA = {
    "test_get_clips", "test_stress_endpoint_valid_clip", "test_fleurs_manifest_and_audio",
    "test_noise_and_silence_dataset", "test_bfsi_utterances_and_ground_truth", "test_01_valid_clip_and_condition",
    "test_04_missing_condition_defaults_to_clean", "test_09_unexpected_extra_fields",
    "test_10_repeated_identical_requests", "test_11_rapid_repeated_requests_trigger_rate_limit",
    "test_12_concurrent_mock_requests", "test_13_database_isolation", "test_stt_transcribe_preloaded_clip",
    "test_history_crud", "test_stt_response_structure_and_alias_fields",
}


def pytest_collection_modifyitems(items):
    data = Path(os.getenv("DATA_DIR", "../calllens-data"))
    if (data / "fleurs" / "manifest.json").exists():
        return
    skip = pytest.mark.skip(reason=f"benchmark data not found in {data}")
    for item in items:
        if item.originalname in NEEDS_DATA:
            item.add_marker(skip)
