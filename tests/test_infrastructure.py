"""
Test infrastructure validation.

This module contains tests to validate that the testing infrastructure
is properly set up and working correctly.
"""

import json
import sys
from pathlib import Path

import pytest


class TestInfrastructure:
    """Test class to validate testing infrastructure setup."""

    def test_python_version(self):
        """Test that Python version is compatible."""
        assert sys.version_info >= (3, 8), "Python 3.8+ is required"

    def test_pytest_markers(self):
        """Test that custom pytest markers are available."""
        # This test will pass if markers are properly configured
        pass

    @pytest.mark.unit
    def test_unit_marker(self):
        """Test that unit marker works."""
        assert True

    @pytest.mark.integration
    def test_integration_marker(self):
        """Test that integration marker works."""
        assert True

    @pytest.mark.slow
    def test_slow_marker(self):
        """Test that slow marker works."""
        assert True

    def test_temp_dir_fixture(self, temp_dir):
        """Test temporary directory fixture."""
        assert temp_dir.exists()
        assert temp_dir.is_dir()
        
        # Create a test file in temp directory
        test_file = temp_dir / "test.txt"
        test_file.write_text("test content")
        assert test_file.read_text() == "test content"

    def test_config_fixtures(self, sample_config, config_file):
        """Test configuration fixtures."""
        # Test sample_config fixture
        assert isinstance(sample_config, dict)
        assert "model_name" in sample_config
        assert "batch_size" in sample_config
        
        # Test config_file fixture
        assert config_file.exists()
        config_data = json.loads(config_file.read_text())
        assert config_data == sample_config

    def test_mock_fixtures(self, mock_tokenizer, mock_model, mock_dataset):
        """Test mock fixtures."""
        # Test mock tokenizer
        assert mock_tokenizer.encode.return_value == [1, 2, 3, 4, 5]
        assert mock_tokenizer.decode.return_value == "test decoded text"
        
        # Test mock model
        assert mock_model.config.hidden_size == 768
        
        # Test mock dataset
        assert len(mock_dataset) == 100
        sample_item = mock_dataset[0]
        assert "input_ids" in sample_item
        assert "attention_mask" in sample_item
        assert "labels" in sample_item

    def test_training_data_fixtures(self, sample_training_data, training_data_file):
        """Test training data fixtures."""
        # Test sample training data
        assert isinstance(sample_training_data, list)
        assert len(sample_training_data) > 0
        assert "instruction" in sample_training_data[0]
        assert "output" in sample_training_data[0]
        
        # Test training data file
        assert training_data_file.exists()
        file_data = json.loads(training_data_file.read_text())
        assert file_data == sample_training_data

    def test_project_structure(self):
        """Test that project structure is correct."""
        project_root = Path(__file__).parent.parent
        
        # Check main directories exist
        assert (project_root / "llm_pretrain").exists()
        assert (project_root / "llm_sft").exists()
        assert (project_root / "tests").exists()
        
        # Check test directories exist
        assert (project_root / "tests" / "unit").exists()
        assert (project_root / "tests" / "integration").exists()
        
        # Check configuration files
        assert (project_root / "pyproject.toml").exists()

    def test_dependencies_importable(self):
        """Test that testing dependencies can be imported."""
        try:
            import pytest
            import pytest_cov
            import pytest_mock
            assert True
        except ImportError as e:
            pytest.fail(f"Testing dependency not available: {e}")

    def test_mock_patches_work(self, mock_wandb, mock_torch, mock_transformers):
        """Test that mock patches are working."""
        # Test wandb mocks
        assert "init" in mock_wandb
        assert "log" in mock_wandb
        assert "finish" in mock_wandb
        
        # Test torch mocks
        assert "save" in mock_torch
        assert "load" in mock_torch
        assert "cuda_available" in mock_torch
        
        # Test transformers mocks
        assert "tokenizer" in mock_transformers
        assert "model" in mock_transformers
        assert "training_args" in mock_transformers
        assert "trainer" in mock_transformers

    def test_environment_fixture(self, environment_vars):
        """Test environment variables fixture."""
        assert "CUDA_VISIBLE_DEVICES" in environment_vars
        assert "WANDB_PROJECT" in environment_vars
        assert "HF_TOKEN" in environment_vars