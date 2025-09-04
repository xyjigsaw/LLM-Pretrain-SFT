"""
Shared pytest fixtures for testing LLM training toolkit.

This module contains common fixtures and test utilities that can be used
across all test modules in the project.
"""

import json
import tempfile
from pathlib import Path
from typing import Any, Dict, Generator
from unittest.mock import MagicMock, patch

import pytest


@pytest.fixture
def temp_dir() -> Generator[Path, None, None]:
    """Provide a temporary directory for test files."""
    with tempfile.TemporaryDirectory() as tmp_dir:
        yield Path(tmp_dir)


@pytest.fixture
def temp_file(temp_dir: Path) -> Generator[Path, None, None]:
    """Provide a temporary file for testing."""
    temp_file_path = temp_dir / "test_file.txt"
    temp_file_path.write_text("test content")
    yield temp_file_path


@pytest.fixture
def sample_config() -> Dict[str, Any]:
    """Provide a sample configuration dictionary for testing."""
    return {
        "model_name": "test_model",
        "batch_size": 32,
        "learning_rate": 1e-4,
        "num_epochs": 5,
        "output_dir": "/tmp/test_output",
        "logging_steps": 100,
    }


@pytest.fixture
def config_file(temp_dir: Path, sample_config: Dict[str, Any]) -> Path:
    """Create a temporary config file with sample configuration."""
    config_path = temp_dir / "config.json"
    config_path.write_text(json.dumps(sample_config, indent=2))
    return config_path


@pytest.fixture
def mock_tokenizer():
    """Mock tokenizer for testing."""
    tokenizer = MagicMock()
    tokenizer.encode.return_value = [1, 2, 3, 4, 5]
    tokenizer.decode.return_value = "test decoded text"
    tokenizer.pad_token_id = 0
    tokenizer.eos_token_id = 1
    tokenizer.bos_token_id = 2
    return tokenizer


@pytest.fixture
def mock_model():
    """Mock model for testing."""
    model = MagicMock()
    model.config.hidden_size = 768
    model.config.num_attention_heads = 12
    model.config.num_hidden_layers = 12
    return model


@pytest.fixture
def mock_dataset():
    """Mock dataset for testing."""
    dataset = MagicMock()
    dataset.__len__.return_value = 100
    dataset.__getitem__.return_value = {
        "input_ids": [1, 2, 3, 4, 5],
        "attention_mask": [1, 1, 1, 1, 1],
        "labels": [1, 2, 3, 4, 5],
    }
    return dataset


@pytest.fixture
def sample_training_data() -> list:
    """Provide sample training data for testing."""
    return [
        {"instruction": "What is AI?", "output": "AI stands for Artificial Intelligence."},
        {"instruction": "Explain machine learning", "output": "Machine learning is a subset of AI."},
        {"instruction": "What is deep learning?", "output": "Deep learning uses neural networks."},
    ]


@pytest.fixture
def training_data_file(temp_dir: Path, sample_training_data: list) -> Path:
    """Create a temporary training data file."""
    data_path = temp_dir / "training_data.json"
    data_path.write_text(json.dumps(sample_training_data, indent=2))
    return data_path


@pytest.fixture
def mock_wandb():
    """Mock wandb for testing."""
    with patch("wandb.init") as mock_init, \
         patch("wandb.log") as mock_log, \
         patch("wandb.finish") as mock_finish:
        mock_init.return_value = MagicMock()
        yield {
            "init": mock_init,
            "log": mock_log,
            "finish": mock_finish,
        }


@pytest.fixture
def mock_torch():
    """Mock torch operations for testing."""
    with patch("torch.save") as mock_save, \
         patch("torch.load") as mock_load, \
         patch("torch.cuda.is_available") as mock_cuda_available:
        mock_cuda_available.return_value = False
        mock_load.return_value = {"state_dict": {}}
        yield {
            "save": mock_save,
            "load": mock_load,
            "cuda_available": mock_cuda_available,
        }


@pytest.fixture
def mock_transformers():
    """Mock transformers components for testing."""
    # Use simpler mocks that don't try to import the actual modules
    mock_tokenizer = MagicMock()
    mock_model = MagicMock() 
    mock_training_args = MagicMock()
    mock_trainer = MagicMock()
    
    return {
        "tokenizer": mock_tokenizer,
        "model": mock_model,
        "training_args": mock_training_args,
        "trainer": mock_trainer,
    }


@pytest.fixture
def environment_vars():
    """Mock environment variables for testing."""
    env_vars = {
        "CUDA_VISIBLE_DEVICES": "0",
        "WANDB_PROJECT": "test_project",
        "HF_TOKEN": "test_token",
    }
    
    with patch.dict("os.environ", env_vars, clear=False):
        yield env_vars


@pytest.fixture(autouse=True)
def suppress_warnings():
    """Suppress common warnings during testing."""
    import warnings
    warnings.filterwarnings("ignore", category=DeprecationWarning)
    warnings.filterwarnings("ignore", category=FutureWarning)
    warnings.filterwarnings("ignore", category=UserWarning, module="transformers")