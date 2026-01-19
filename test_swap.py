import subprocess

def test_swap():
    result = subprocess.check_output(
        ["python", "swap.py", "5", "10"],
        text=True
    )
    assert result.strip() == "10 5"
