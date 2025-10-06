import subprocess
import sys
from pathlib import Path


def test_compile_erc20mintburn():
    """Test that compile.py correctly compiles erc20mintburn.py with all imports resolved."""

    # Run compile.py
    result = subprocess.run(
        [sys.executable, "compile.py", "test/erc20mintburn.py"],
        capture_output=True,
        text=True,
        cwd=Path(__file__).parent.parent,
    )

    assert result.returncode == 0, f"compile.py failed with error: {result.stderr}"

    output = result.stdout

    # Verify that the erc20 function is present in the output
    assert (
        "def erc20():" in output
    ), "erc20 function should be present in compiled output"

    # Verify that the query function is present
    assert (
        "def query():" in output
    ), "query function should be present in compiled output"

    # Verify that glider imports are preserved
    assert "from glider import" in output, "glider imports should be preserved"

    # Verify that local imports are removed
    assert (
        "from src.erc20 import" not in output
    ), "local imports should be resolved and removed"

    # Verify that the erc20 function appears before the query function
    erc20_pos = output.find("def erc20():")
    query_pos = output.find("def query():")
    assert erc20_pos < query_pos, "erc20 function should appear before query function"

    # Verify that key content is present
    assert "totalSupply" in output, "erc20 function content should be present"
    assert "balanceOf" in output, "erc20 function content should be present"
    assert "mint" in output, "query function content should be present"
    assert "burn" in output, "query function content should be present"

    # Verify that the erc20 function call in query is preserved
    assert (
        "erc20().with_one_of_the_function_names" in output
    ), "Function call should be preserved"

    # Verify that glider imports appear at the beginning
    lines = output.strip().split("\n")
    first_import_line = None
    for i, line in enumerate(lines):
        if "from glider import" in line:
            first_import_line = i
            break
    assert first_import_line is not None, "Should have at least one glider import"
    assert first_import_line == 0, "First glider import should be at the beginning"


def test_compile_nonexistent_file():
    """Test that compile.py handles nonexistent files gracefully."""

    result = subprocess.run(
        [sys.executable, "compile.py", "nonexistent_file.py"],
        capture_output=True,
        text=True,
        cwd=Path(__file__).parent.parent,
    )

    assert result.returncode != 0, "Should fail for nonexistent file"
    assert "not found" in result.stderr.lower(), "Should report file not found"


def test_compile_usage():
    """Test that compile.py shows usage when called without arguments."""

    result = subprocess.run(
        [sys.executable, "compile.py"],
        capture_output=True,
        text=True,
        cwd=Path(__file__).parent.parent,
    )

    assert result.returncode != 0, "Should fail when called without arguments"
    assert "Usage:" in result.stderr, "Should show usage information"
