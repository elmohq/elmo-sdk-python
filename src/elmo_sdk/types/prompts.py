from __future__ import annotations

from datetime import datetime
from typing import Annotated, ClassVar
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class Prompt(BaseModel):
    model_config: ClassVar[ConfigDict] = ConfigDict(
        validate_by_name=True, use_attribute_docstrings=True, extra="allow"
    )
    brand_id: str = Field(
        ..., validation_alias="brandId", serialization_alias="brandId"
    )
    """Brand identifier this prompt belongs to"""
    country: str
    """The country the prompt is asked from: its own, or the brand's where it sets
    none."""
    created_at: datetime = Field(
        ..., validation_alias="createdAt", serialization_alias="createdAt"
    )
    """Timestamp when the prompt was created"""
    enabled: bool
    """Whether the prompt is currently enabled"""
    id: UUID
    """Unique identifier for the prompt"""
    language: str
    """The language the prompt is written in: its own, or the brand's where it sets
    none."""
    parent_id: UUID | None = Field(
        ..., validation_alias="parentId", serialization_alias="parentId"
    )
    """Set on a variant: the prompt whose question this one asks in other words. Each
    variant is tracked and billed as its own prompt. Null on a prompt that isn't a
    variant. Variants are one level deep, and when a parent is disabled or deleted its
    oldest enabled variant becomes the parent of the rest."""
    premium_models: list[str] = Field(
        ..., validation_alias="premiumModels", serialization_alias="premiumModels"
    )
    """Models this prompt is tracked on grounded. Each entry spends one premium
    pairing."""
    system_tags: list[str] = Field(
        ..., validation_alias="systemTags", serialization_alias="systemTags"
    )
    """Auto-computed system tags (e.g., 'branded', 'unbranded'). Read-only."""
    tags: list[str]
    """User-defined tags for categorizing this prompt"""
    updated_at: datetime = Field(
        ..., validation_alias="updatedAt", serialization_alias="updatedAt"
    )
    """Timestamp when the prompt was last updated"""
    value: str
    """The actual prompt text"""


class CreatePromptRequest(BaseModel):
    model_config: ClassVar[ConfigDict] = ConfigDict(
        validate_by_name=True, use_attribute_docstrings=True, extra="allow"
    )
    brand_id: str = Field(
        ..., min_length=1, validation_alias="brandId", serialization_alias="brandId"
    )
    """Brand identifier this prompt belongs to"""
    country: str | None = None
    """Country to ask the prompt from. ISO 3166-1 alpha-2 country, from the supported
    list in the countries and languages guide. Omit or send null to follow the brand.
    Each model uses it where its provider accepts a country."""
    language: str | None = None
    """Language the prompt is written in. ISO 639-1 language, from the supported list in
    the countries and languages guide. Omitted, it is detected from the text when that
    is clearly not the brand's language; send null to follow the brand regardless. The
    text is sent as written; it is not translated."""
    parent_id: UUID | None = Field(
        default=None, validation_alias="parentId", serialization_alias="parentId"
    )
    """The id of an existing prompt in the same brand, to add this prompt as a variant
    of it. Naming a variant adds this one beside it, under the same parent."""
    tags: list[str] | None = None
    """User-defined tags for categorizing this prompt"""
    value: Annotated[str, Field(min_length=1)]
    """The prompt text"""


class UpdatePromptRequest(BaseModel):
    model_config: ClassVar[ConfigDict] = ConfigDict(
        validate_by_name=True, use_attribute_docstrings=True, extra="allow"
    )
    country: str | None = None
    """Country to ask the prompt from. ISO 3166-1 alpha-2 country, from the supported
    list in the countries and languages guide. Null follows the brand."""
    enabled: bool | None = None
    """Whether the prompt is enabled"""
    language: str | None = None
    """Language the prompt is written in. ISO 639-1 language, from the supported list in
    the countries and languages guide. Null follows the brand. Changing `value` never
    changes it. The text is not translated."""
    parent_id: UUID | None = Field(
        default=None, validation_alias="parentId", serialization_alias="parentId"
    )
    """Makes the prompt a variant of another prompt in the same brand, taking its own
    variants with it. Naming one of its own variants swaps the two. Null makes a variant
    stand on its own."""
    premium_models: list[str] | None = Field(
        default=None,
        validation_alias="premiumModels",
        serialization_alias="premiumModels",
    )
    """Replaces the prompt's grounded models. Checked against the organization's premium
    pool."""
    tags: list[str] | None = None
    """User-defined tags for categorizing this prompt"""
    value: Annotated[str, Field(min_length=1)] | None = None
    """The prompt text"""


CreatePromptResponse = Prompt
"""Prompt created successfully"""


class DeletePromptResponse(BaseModel):
    """Prompt deleted (returns the deleted prompt)"""

    model_config: ClassVar[ConfigDict] = ConfigDict(
        validate_by_name=True, use_attribute_docstrings=True, extra="allow"
    )
    brand_id: str = Field(
        ..., validation_alias="brandId", serialization_alias="brandId"
    )
    """Brand identifier this prompt belongs to"""
    country: str
    """The country the prompt is asked from: its own, or the brand's where it sets
    none."""
    created_at: datetime = Field(
        ..., validation_alias="createdAt", serialization_alias="createdAt"
    )
    """Timestamp when the prompt was created"""
    deleted_runs_count: int = Field(
        ..., validation_alias="deletedRunsCount", serialization_alias="deletedRunsCount"
    )
    """Number of related prompt_runs rows deleted by the cascade."""
    enabled: bool
    """Whether the prompt is currently enabled"""
    id: UUID
    """Unique identifier for the prompt"""
    language: str
    """The language the prompt is written in: its own, or the brand's where it sets
    none."""
    parent_id: UUID | None = Field(
        ..., validation_alias="parentId", serialization_alias="parentId"
    )
    """Set on a variant: the prompt whose question this one asks in other words. Each
    variant is tracked and billed as its own prompt. Null on a prompt that isn't a
    variant. Variants are one level deep, and when a parent is disabled or deleted its
    oldest enabled variant becomes the parent of the rest."""
    premium_models: list[str] = Field(
        ..., validation_alias="premiumModels", serialization_alias="premiumModels"
    )
    """Models this prompt is tracked on grounded. Each entry spends one premium
    pairing."""
    system_tags: list[str] = Field(
        ..., validation_alias="systemTags", serialization_alias="systemTags"
    )
    """Auto-computed system tags (e.g., 'branded', 'unbranded'). Read-only."""
    tags: list[str]
    """User-defined tags for categorizing this prompt"""
    updated_at: datetime = Field(
        ..., validation_alias="updatedAt", serialization_alias="updatedAt"
    )
    """Timestamp when the prompt was last updated"""
    value: str
    """The actual prompt text"""


GetPromptResponse = Prompt
"""Prompt details"""


UpdatePromptResponse = Prompt
"""Prompt updated successfully"""
