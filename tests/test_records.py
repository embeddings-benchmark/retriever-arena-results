from pathlib import Path

from retriever_arena import Result


def test_records_load_with_the_arena():
    """Every file loads as an arena record and sits in results/<its task>/."""
    for path in Path("results").rglob("*.json"):
        result = Result.from_disk(path)
        task = result.record["task_name"]
        assert path.parent == Path("results") / task, f"{path}: belongs in results/{task}/"
        assert not result.to_dataframe().empty, f"{path}: no ratings"
