"""
Builders package for declarative course compilation and regression testing.
"""

import json
import os
from typing import Optional, Union

from builders.base import BaseBuilder
from builders.workbook import WorkbookBuilder
from builders.repertoire import RepertoireBuilder
from builders.game_collection import GameCollectionBuilder
from builders.schema import DiagramEntry, load_and_standardize_diagrams

__all__ = [
    "BaseBuilder",
    "WorkbookBuilder",
    "RepertoireBuilder",
    "GameCollectionBuilder",
    "DiagramEntry",
    "load_and_standardize_diagrams",
    "get_builder",
]


def get_builder(
    course_id: str,
    chapter_num: Union[int, str],
    repo_root: Optional[str] = None,
    grayscale: bool = False,
    part_num: Optional[int] = None,
) -> BaseBuilder:
    """
    Factory function returning the appropriate Builder archetype based on course type in courses.json.
    """
    root = repo_root or os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
    courses_file = os.path.join(root, "courses.json")

    with open(courses_file, "r", encoding="utf-8") as f:
        catalog = json.load(f).get("courses", {})

    if course_id not in catalog:
        raise KeyError(f"Course '{course_id}' not found in courses.json. Available: {list(catalog.keys())}")

    course_type = catalog[course_id].get("type", "fundamentals")

    if course_type == "fundamentals":
        return WorkbookBuilder(course_id=course_id, chapter_num=chapter_num, repo_root=root, grayscale=grayscale, part_num=part_num)
    elif course_type == "opening_repertoire":
        return RepertoireBuilder(course_id=course_id, chapter_num=chapter_num, repo_root=root, grayscale=grayscale, part_num=part_num)
    elif course_type == "game_collection":
        return GameCollectionBuilder(course_id=course_id, chapter_num=chapter_num, repo_root=root, grayscale=grayscale, part_num=part_num)
    else:
        # Default fallback
        return WorkbookBuilder(course_id=course_id, chapter_num=chapter_num, repo_root=root, grayscale=grayscale, part_num=part_num)
