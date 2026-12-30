"""Tests for the additional FRED datasets."""

import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import nbformat
import pandas as pd

from scripts.downloaders.fred_indicators import FRED_INDICATOR_DOWNLOADERS
from scripts.downloaders.registry import get_all_downloaders
from scripts.lib.manifest import verify_dataset


class FredIndicatorsTests(unittest.TestCase):
    def test_registered_indicators_are_unique(self):
        indicators = [cls() for cls in FRED_INDICATOR_DOWNLOADERS]
        registered = get_all_downloaders()
        self.assertEqual(len(indicators), 15)
        self.assertEqual(len({item.series_id for item in indicators}), 15)
        self.assertEqual(len({item.name for item in registered}), len(registered))
        self.assertTrue({item.name for item in indicators} <= {item.name for item in registered})

    def test_each_indicator_generates_valid_dataset_artifacts(self):
        observations = pd.DataFrame({"date": pd.to_datetime(["2024-01-01"]), "value": [1.5]})
        with tempfile.TemporaryDirectory() as directory:
            with patch("scripts.lib.base.DATASETS_DIR", Path(directory)):
                for cls in FRED_INDICATOR_DOWNLOADERS:
                    downloader = cls()
                    frame = observations.rename(columns={"value": downloader.value_column})
                    with self.subTest(name=downloader.name):
                        with patch("scripts.downloaders.fred_indicators._fred_series", return_value=frame) as fetch:
                            result = downloader.run()
                        self.assertTrue(result.success, result.error)
                        fetch.assert_called_once_with(downloader.series_id, downloader.value_column)
                        dataset_dir = Path(directory) / downloader.name
                        self.assertEqual(verify_dataset(dataset_dir), (True, []))
                        self.assertEqual(pd.read_parquet(dataset_dir / "data/data.parquet").columns.tolist(),
                                         ["date", downloader.value_column])
                        nbformat.validate(nbformat.read(dataset_dir / "eda.ipynb", as_version=4))
                        self.assertIn(downloader.series_id, (dataset_dir / "README.md").read_text())

    def test_empty_series_fails_without_creating_dataset(self):
        downloader = FRED_INDICATOR_DOWNLOADERS[0]()
        with tempfile.TemporaryDirectory() as directory:
            with patch("scripts.lib.base.DATASETS_DIR", Path(directory)):
                with patch("scripts.downloaders.fred_indicators._fred_series", return_value=pd.DataFrame()):
                    result = downloader.run()
            self.assertFalse(result.success)
            self.assertIn(downloader.series_id, result.error)
            self.assertFalse((Path(directory) / downloader.name).exists())


if __name__ == "__main__":
    unittest.main()
