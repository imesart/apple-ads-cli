#!/usr/bin/env python3
from __future__ import annotations

import importlib.util
import unittest
from pathlib import Path


SCRIPT_PATH = Path(__file__).with_name("generate_openapi.py")
SPEC = importlib.util.spec_from_file_location("generate_openapi", SCRIPT_PATH)
assert SPEC is not None
generate_openapi = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(generate_openapi)


def collection_doc(topic_sections: list[dict], references: dict[str, dict]) -> dict:
    return {
        "metadata": {"role": "collectionGroup"},
        "topicSections": topic_sections,
        "references": references,
    }


class ExtractTopicIdentifiersTests(unittest.TestCase):
    def test_follows_endpoint_titled_collection_sections(self) -> None:
        doc = collection_doc(
            [
                {
                    "title": "Campaign Endpoints",
                    "identifiers": [
                        "doc://com.apple.appleads/documentation/apple_ads/Create-a-Campaign"
                    ],
                }
            ],
            {
                "doc://com.apple.appleads/documentation/apple_ads/Create-a-Campaign": {
                    "title": "Create a Campaign"
                }
            },
        )

        self.assertEqual(
            generate_openapi.extract_topic_identifiers(doc),
            ["doc://com.apple.appleads/documentation/apple_ads/Create-a-Campaign"],
        )

    def test_follows_operation_sections_without_endpoint_in_title(self) -> None:
        doc = collection_doc(
            [
                {
                    "title": "Ad Rejections",
                    "identifiers": [
                        "doc://com.apple.appleads/documentation/apple_ads/Find-Ad-Creative-Rejection-Reasons",
                        "doc://com.apple.appleads/documentation/apple_ads/Gets-a-product-page-reason",
                        "doc://com.apple.appleads/documentation/apple_ads/Find-App-Assets",
                    ],
                },
                {
                    "title": "App Details",
                    "identifiers": [
                        "doc://com.apple.appleads/documentation/apple_ads/Get-App-Details",
                        "doc://com.apple.appleads/documentation/apple_ads/Get-Localized-App-Details",
                    ],
                },
            ],
            {
                "doc://com.apple.appleads/documentation/apple_ads/Find-Ad-Creative-Rejection-Reasons": {
                    "title": "Find Ad Creative Rejection Reasons"
                },
                "doc://com.apple.appleads/documentation/apple_ads/Gets-a-product-page-reason": {
                    "title": "Get Ad Creative Rejection Reasons"
                },
                "doc://com.apple.appleads/documentation/apple_ads/Find-App-Assets": {
                    "title": "Find App Assets"
                },
                "doc://com.apple.appleads/documentation/apple_ads/Get-App-Details": {
                    "title": "Get App Details"
                },
                "doc://com.apple.appleads/documentation/apple_ads/Get-Localized-App-Details": {
                    "title": "Get Localized App Details"
                },
            },
        )

        self.assertEqual(
            generate_openapi.extract_topic_identifiers(doc),
            [
                "doc://com.apple.appleads/documentation/apple_ads/Find-Ad-Creative-Rejection-Reasons",
                "doc://com.apple.appleads/documentation/apple_ads/Gets-a-product-page-reason",
                "doc://com.apple.appleads/documentation/apple_ads/Find-App-Assets",
                "doc://com.apple.appleads/documentation/apple_ads/Get-App-Details",
                "doc://com.apple.appleads/documentation/apple_ads/Get-Localized-App-Details",
            ],
        )

    def test_skips_non_endpoint_collection_sections(self) -> None:
        doc = collection_doc(
            [
                {
                    "title": "Campaign Request and Response Objects",
                    "identifiers": [
                        "doc://com.apple.appleads/documentation/apple_ads/Campaign",
                        "doc://com.apple.appleads/documentation/apple_ads/CampaignResponse",
                    ],
                },
                {
                    "title": "Data Types",
                    "identifiers": [
                        "doc://com.apple.appleads/documentation/apple_ads/CampaignStatus"
                    ],
                },
            ],
            {
                "doc://com.apple.appleads/documentation/apple_ads/Campaign": {
                    "title": "Campaign"
                },
                "doc://com.apple.appleads/documentation/apple_ads/CampaignResponse": {
                    "title": "CampaignResponse"
                },
                "doc://com.apple.appleads/documentation/apple_ads/CampaignStatus": {
                    "title": "CampaignStatus"
                },
            },
        )

        self.assertEqual(generate_openapi.extract_topic_identifiers(doc), [])


if __name__ == "__main__":
    unittest.main()
