"""Unit tests for sim_biotac CLI parsing."""
import sys
import types
from unittest import mock

import pytest

# Stub heavy Isaac Gym / simulation dependencies so we can import the parser.
for _mod_name in [
    'h5py',
    'isaacgym',
    'isaacgym.gymapi',
    'isaacgym.gymtorch',
    'isaacgym.gymutil',
]:
    sys.modules[_mod_name] = types.ModuleType(_mod_name)

sys.modules['isaacgym.gymapi'] = mock.MagicMock()
sys.modules['isaacgym.gymtorch'] = mock.MagicMock()
sys.modules['isaacgym.gymutil'] = mock.MagicMock()

from sim_biotac import parse_args


def test_boolean_defaults():
    args = parse_args([])
    assert args.extract_stress is False
    assert args.export_results is True


def test_extract_stress_flag_variations():
    assert parse_args(['--extract_stress']).extract_stress is True
    assert parse_args(['--extract_stress=True']).extract_stress is True
    assert parse_args(['--extract_stress=False']).extract_stress is False


def test_export_results_flag_variations():
    assert parse_args(['--export_results']).export_results is True
    assert parse_args(['--export_results=True']).export_results is True
    assert parse_args(['--export_results=False']).export_results is False


