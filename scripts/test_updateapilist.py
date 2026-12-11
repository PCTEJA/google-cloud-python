# Copyright 2026 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#      http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(__file__))

from updateapilist import CloudClient


def _metadata(**overrides):
    metadata = {
        "repo": "googleapis/google-cloud-python",
        "release_level": "stable",
        "distribution_name": "google-cloud-bigquery",
    }
    metadata.update(overrides)
    return metadata


class TestCloudClientTitle(unittest.TestCase):
    def test_name_pretty_is_used_when_present(self):
        client = CloudClient(
            _metadata(
                distribution_name="google-cloud-storage",
                name_pretty="Cloud Storage",
            )
        )
        self.assertEqual(client.title, "Storage")

    def test_title_falls_back_to_distribution_name(self):
        client = CloudClient(_metadata())
        self.assertEqual(client.title, "Bigquery")

    def test_title_fallback_strips_google_prefix(self):
        client = CloudClient(_metadata(distribution_name="google-api-core"))
        self.assertEqual(client.title, "Api Core")

    def test_title_fallback_without_google_prefix(self):
        client = CloudClient(_metadata(distribution_name="gapic-generator"))
        self.assertEqual(client.title, "Gapic Generator")


if __name__ == "__main__":
    unittest.main()
