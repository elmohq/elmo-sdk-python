from __future__ import annotations

from functools import cached_property
from typing import TYPE_CHECKING
from uuid import UUID

from .._internal.core.missing import MISSING
from .._internal.core.page import async_pages, pages
from .._internal.core.params import (
    extend_body,
    group_params,
    keyword_options,
    merge_params,
    rename_options,
    validate_field,
)
from .._internal.core.response import (
    async_send,
    async_with_response,
    send,
    with_response,
)
from .._internal.core.types import OperationDescriptor, PaginationDescriptor
from ..client import async_client, client
from .shared.auth import API_KEY_REQUIREMENTS
from .shared.request_options import AsyncRequestOptions, RequestOptions

if TYPE_CHECKING:
    from typing_extensions import Unpack

    from .._internal.core.client import AsyncClient, Client
    from .._internal.core.missing import Missing
    from .._internal.core.page import AsyncPage, Page
    from .._internal.core.types import SequenceNotStr
    from ..types.prompts import (
        CreatePromptResponse,
        DeletePromptResponse,
        GetPromptResponse,
        Prompt,
        UpdatePromptResponse,
    )
    from .runs import AsyncRuns, AsyncRunsWithResponse, Runs, RunsWithResponse
    from .snapshots import (
        AsyncSnapshot,
        AsyncSnapshotWithResponse,
        Snapshot,
        SnapshotWithResponse,
    )

LIST_PROMPTS_DESCRIPTOR = OperationDescriptor(
    address="/prompts",
    auth=API_KEY_REQUIREMENTS,
    interaction="unary",
    method="get",
    pagination=PaginationDescriptor(
        style="page",
        items="data",
        limit_param="limit",
        pages="pagination.totalPages",
        param="page",
        size="pagination.limit",
        total="pagination.total",
    ),
)


CREATE_PROMPT_DESCRIPTOR = OperationDescriptor(
    address="/prompts",
    auth=API_KEY_REQUIREMENTS,
    interaction="unary",
    media_type="application/json",
    method="post",
)


DELETE_PROMPT_DESCRIPTOR = OperationDescriptor(
    address="/prompts/{promptId}",
    auth=API_KEY_REQUIREMENTS,
    interaction="unary",
    method="delete",
)


GET_PROMPT_DESCRIPTOR = OperationDescriptor(
    address="/prompts/{promptId}",
    auth=API_KEY_REQUIREMENTS,
    interaction="unary",
    method="get",
)


UPDATE_PROMPT_DESCRIPTOR = OperationDescriptor(
    address="/prompts/{promptId}",
    auth=API_KEY_REQUIREMENTS,
    interaction="unary",
    media_type="application/json",
    method="patch",
)


class Prompts:
    """Manage brand prompts"""

    def __init__(self, client: Client = client) -> None:
        self.client = client
        """The client every call made through this object is sent with."""

    def list(
        self,
        *,
        brand_id: str | Missing = MISSING,
        page: int | Missing = MISSING,
        limit: int | Missing = MISSING,
        enabled: bool | Missing = MISSING,
        tags: str | Missing = MISSING,
        parent_id: UUID | Missing = MISSING,
        countries: str | Missing = MISSING,
        languages: str | Missing = MISSING,
        q: str | Missing = MISSING,
        **options: Unpack[RequestOptions],
    ) -> Page[Prompt]:
        """List all prompts

        Retrieve a paginated list of all prompts across all brands

        Args:
            brand_id: Filter prompts by brand ID
            page: Page number, 1-based. A value outside the range returns a 400. Defaults to `1`.
            limit: Items per page. A value outside the range returns a 400. Defaults to `20`.
            enabled: Only prompts with this tracking state.
            tags: Comma-separated tags. A prompt matches only if it carries all of them.
            parent_id: Only the variants of this prompt.
            countries: Comma-separated ISO 3166-1 alpha-2 country codes, e.g. `US,DE`. A prompt matches if it is asked from any of them. A code outside the supported list is a `400`.
            languages: Comma-separated ISO 639-1 language codes, e.g. `en,de`. A prompt matches if it is written in any of them. A code outside the supported list is a `400`.
            q: Case-insensitive substring match on prompt text.
            **options: What one call may set for itself, overriding the client it goes through.
        """

        from ..types.prompts import Prompt

        call_options = group_params(
            [
                {"in": "query", "key": "brand_id", "map": "brandId"},
                {"in": "query", "key": "page"},
                {"in": "query", "key": "limit"},
                {"in": "query", "key": "enabled"},
                {"in": "query", "key": "tags"},
                {"in": "query", "key": "parent_id", "map": "parentId"},
                {"in": "query", "key": "countries"},
                {"in": "query", "key": "languages"},
                {"in": "query", "key": "q"},
            ],
            brand_id=brand_id,
            page=page,
            limit=limit,
            enabled=enabled,
            tags=tags,
            parent_id=parent_id,
            countries=countries,
            languages=languages,
            q=q,
        )
        call_options = merge_params(
            call_options, rename_options(keyword_options(options, RequestOptions))
        )
        return pages(
            self.client, LIST_PROMPTS_DESCRIPTOR, call_options, Prompt.model_validate
        )

    def create(
        self,
        *,
        brand_id: str,
        value: str,
        tags: SequenceNotStr[str] | Missing = MISSING,
        parent_id: UUID | Missing = MISSING,
        country: str | None | Missing = MISSING,
        language: str | None | Missing = MISSING,
        **options: Unpack[RequestOptions],
    ) -> CreatePromptResponse:
        """Create a new prompt

        Create a new prompt for a brand. This will automatically schedule the prompt for
        execution.

        Args:
            brand_id: Brand identifier this prompt belongs to
            value: The prompt text
            tags: User-defined tags for categorizing this prompt
            parent_id: The id of an existing prompt in the same brand, to add this prompt as a variant of it. Naming a variant adds this one beside it, under the same parent.
            country: Country to ask the prompt from. ISO 3166-1 alpha-2 country, from the supported list in the countries and languages guide. Omit or send null to follow the brand. Each model uses it where its provider accepts a country.
            language: Language the prompt is written in. ISO 639-1 language, from the supported list in the countries and languages guide. Omitted, it is detected from the text when that is clearly not the brand's language; send null to follow the brand regardless. The text is sent as written; it is not translated.
            **options: What one call may set for itself, overriding the client it goes through.
        """

        from ..types.prompts import CreatePromptRequest, CreatePromptResponse

        call_options = group_params(
            [
                {"in": "body", "key": "brand_id", "map": "brandId"},
                {"in": "body", "key": "value"},
                {"in": "body", "key": "tags"},
                {"in": "body", "key": "parent_id", "map": "parentId"},
                {"in": "body", "key": "country"},
                {"in": "body", "key": "language"},
            ],
            brand_id=validate_field(CreatePromptRequest, "brandId", brand_id),
            value=validate_field(CreatePromptRequest, "value", value),
            tags=tags,
            parent_id=parent_id,
            country=country,
            language=language,
        )
        call_options = extend_body(
            merge_params(
                call_options, rename_options(keyword_options(options, RequestOptions))
            ),
        )
        return send(
            self.client,
            CREATE_PROMPT_DESCRIPTOR,
            call_options,
            CreatePromptResponse.model_validate,
        )

    def delete(
        self, prompt_id: UUID, **options: Unpack[RequestOptions]
    ) -> DeletePromptResponse:
        """Delete a prompt

        Permanently delete a prompt and cancel all related scheduled jobs. This will
        also cascade delete all associated prompt runs.

        Requires an instance admin key; organization keys receive `403`. The dashboard
        has no delete either — stop tracking a prompt with `prompts.update()` and
        `enabled: false`, which keeps its history and frees the plan slot.

        Args:
            prompt_id: The ID of the prompt to delete
            **options: What one call may set for itself, overriding the client it goes through.
        """

        from ..types.prompts import DeletePromptResponse

        call_options = group_params(
            [{"in": "path", "key": "prompt_id", "map": "promptId"}], prompt_id=prompt_id
        )
        call_options = merge_params(
            call_options, rename_options(keyword_options(options, RequestOptions))
        )
        return send(
            self.client,
            DELETE_PROMPT_DESCRIPTOR,
            call_options,
            DeletePromptResponse.model_validate,
        )

    def get(
        self, prompt_id: UUID, **options: Unpack[RequestOptions]
    ) -> GetPromptResponse:
        """Get a prompt

        Retrieve a specific prompt by ID

        Args:
            prompt_id: The ID of the prompt
            **options: What one call may set for itself, overriding the client it goes through.
        """

        from ..types.prompts import GetPromptResponse

        call_options = group_params(
            [{"in": "path", "key": "prompt_id", "map": "promptId"}], prompt_id=prompt_id
        )
        call_options = merge_params(
            call_options, rename_options(keyword_options(options, RequestOptions))
        )
        return send(
            self.client,
            GET_PROMPT_DESCRIPTOR,
            call_options,
            GetPromptResponse.model_validate,
        )

    def update(
        self,
        prompt_id: UUID,
        *,
        value: str | Missing = MISSING,
        enabled: bool | Missing = MISSING,
        tags: SequenceNotStr[str] | Missing = MISSING,
        premium_models: SequenceNotStr[str] | Missing = MISSING,
        parent_id: UUID | None | Missing = MISSING,
        country: str | None | Missing = MISSING,
        language: str | None | Missing = MISSING,
        **options: Unpack[RequestOptions],
    ) -> UpdatePromptResponse:
        """Update a prompt

        Update a prompt's properties. Only provided fields will be updated. Toggling
        `enabled` schedules or unschedules the recurring run job.

        Args:
            prompt_id: The ID of the prompt to update
            value: The prompt text
            enabled: Whether the prompt is enabled
            tags: User-defined tags for categorizing this prompt
            premium_models: Replaces the prompt's grounded models. Checked against the organization's premium pool.
            parent_id: Makes the prompt a variant of another prompt in the same brand, taking its own variants with it. Naming one of its own variants swaps the two. Null makes a variant stand on its own.
            country: Country to ask the prompt from. ISO 3166-1 alpha-2 country, from the supported list in the countries and languages guide. Null follows the brand.
            language: Language the prompt is written in. ISO 639-1 language, from the supported list in the countries and languages guide. Null follows the brand. Changing `value` never changes it. The text is not translated.
            **options: What one call may set for itself, overriding the client it goes through.
        """

        from ..types.prompts import UpdatePromptRequest, UpdatePromptResponse

        call_options = group_params(
            [
                {"in": "path", "key": "prompt_id", "map": "promptId"},
                {"in": "body", "key": "value"},
                {"in": "body", "key": "enabled"},
                {"in": "body", "key": "tags"},
                {"in": "body", "key": "premium_models", "map": "premiumModels"},
                {"in": "body", "key": "parent_id", "map": "parentId"},
                {"in": "body", "key": "country"},
                {"in": "body", "key": "language"},
            ],
            prompt_id=prompt_id,
            value=validate_field(UpdatePromptRequest, "value", value),
            enabled=enabled,
            tags=tags,
            premium_models=premium_models,
            parent_id=parent_id,
            country=country,
            language=language,
        )
        call_options = extend_body(
            merge_params(
                call_options, rename_options(keyword_options(options, RequestOptions))
            ),
        )
        return send(
            self.client,
            UPDATE_PROMPT_DESCRIPTOR,
            call_options,
            UpdatePromptResponse.model_validate,
        )

    @cached_property
    def runs(self) -> Runs:
        """Individual model answers behind the aggregates"""

        from .runs import Runs

        return Runs(self.client)

    @cached_property
    def snapshot(self) -> Snapshot:
        """Aggregated analytics snapshots for prompts"""

        from .snapshots import Snapshot

        return Snapshot(self.client)

    @cached_property
    def with_response(self) -> PromptsWithResponse:
        """The same calls, answering with the reply as well as what it decoded."""

        return PromptsWithResponse(self)


class PromptsWithResponse:
    """The same calls, answering with the reply as well as what it decoded."""

    def __init__(self, prompts: Prompts) -> None:
        self._client = prompts.client
        self.create = with_response(prompts.create)
        self.delete = with_response(prompts.delete)
        self.get = with_response(prompts.get)
        self.update = with_response(prompts.update)

    @cached_property
    def runs(self) -> RunsWithResponse:
        from .runs import Runs, RunsWithResponse

        return RunsWithResponse(Runs(self._client))

    @cached_property
    def snapshot(self) -> SnapshotWithResponse:
        from .snapshots import Snapshot, SnapshotWithResponse

        return SnapshotWithResponse(Snapshot(self._client))


class AsyncPrompts:
    """Manage brand prompts"""

    def __init__(self, client: AsyncClient = async_client) -> None:
        self.client = client
        """The client every call made through this object is sent with."""

    async def list(
        self,
        *,
        brand_id: str | Missing = MISSING,
        page: int | Missing = MISSING,
        limit: int | Missing = MISSING,
        enabled: bool | Missing = MISSING,
        tags: str | Missing = MISSING,
        parent_id: UUID | Missing = MISSING,
        countries: str | Missing = MISSING,
        languages: str | Missing = MISSING,
        q: str | Missing = MISSING,
        **options: Unpack[AsyncRequestOptions],
    ) -> AsyncPage[Prompt]:
        """List all prompts

        Retrieve a paginated list of all prompts across all brands

        Args:
            brand_id: Filter prompts by brand ID
            page: Page number, 1-based. A value outside the range returns a 400. Defaults to `1`.
            limit: Items per page. A value outside the range returns a 400. Defaults to `20`.
            enabled: Only prompts with this tracking state.
            tags: Comma-separated tags. A prompt matches only if it carries all of them.
            parent_id: Only the variants of this prompt.
            countries: Comma-separated ISO 3166-1 alpha-2 country codes, e.g. `US,DE`. A prompt matches if it is asked from any of them. A code outside the supported list is a `400`.
            languages: Comma-separated ISO 639-1 language codes, e.g. `en,de`. A prompt matches if it is written in any of them. A code outside the supported list is a `400`.
            q: Case-insensitive substring match on prompt text.
            **options: What one call may set for itself, overriding the client it goes through.
        """

        from ..types.prompts import Prompt

        call_options = group_params(
            [
                {"in": "query", "key": "brand_id", "map": "brandId"},
                {"in": "query", "key": "page"},
                {"in": "query", "key": "limit"},
                {"in": "query", "key": "enabled"},
                {"in": "query", "key": "tags"},
                {"in": "query", "key": "parent_id", "map": "parentId"},
                {"in": "query", "key": "countries"},
                {"in": "query", "key": "languages"},
                {"in": "query", "key": "q"},
            ],
            brand_id=brand_id,
            page=page,
            limit=limit,
            enabled=enabled,
            tags=tags,
            parent_id=parent_id,
            countries=countries,
            languages=languages,
            q=q,
        )
        call_options = merge_params(
            call_options, rename_options(keyword_options(options, AsyncRequestOptions))
        )
        return await async_pages(
            self.client, LIST_PROMPTS_DESCRIPTOR, call_options, Prompt.model_validate
        )

    async def create(
        self,
        *,
        brand_id: str,
        value: str,
        tags: SequenceNotStr[str] | Missing = MISSING,
        parent_id: UUID | Missing = MISSING,
        country: str | None | Missing = MISSING,
        language: str | None | Missing = MISSING,
        **options: Unpack[AsyncRequestOptions],
    ) -> CreatePromptResponse:
        """Create a new prompt

        Create a new prompt for a brand. This will automatically schedule the prompt for
        execution.

        Args:
            brand_id: Brand identifier this prompt belongs to
            value: The prompt text
            tags: User-defined tags for categorizing this prompt
            parent_id: The id of an existing prompt in the same brand, to add this prompt as a variant of it. Naming a variant adds this one beside it, under the same parent.
            country: Country to ask the prompt from. ISO 3166-1 alpha-2 country, from the supported list in the countries and languages guide. Omit or send null to follow the brand. Each model uses it where its provider accepts a country.
            language: Language the prompt is written in. ISO 639-1 language, from the supported list in the countries and languages guide. Omitted, it is detected from the text when that is clearly not the brand's language; send null to follow the brand regardless. The text is sent as written; it is not translated.
            **options: What one call may set for itself, overriding the client it goes through.
        """

        from ..types.prompts import CreatePromptRequest, CreatePromptResponse

        call_options = group_params(
            [
                {"in": "body", "key": "brand_id", "map": "brandId"},
                {"in": "body", "key": "value"},
                {"in": "body", "key": "tags"},
                {"in": "body", "key": "parent_id", "map": "parentId"},
                {"in": "body", "key": "country"},
                {"in": "body", "key": "language"},
            ],
            brand_id=validate_field(CreatePromptRequest, "brandId", brand_id),
            value=validate_field(CreatePromptRequest, "value", value),
            tags=tags,
            parent_id=parent_id,
            country=country,
            language=language,
        )
        call_options = extend_body(
            merge_params(
                call_options,
                rename_options(keyword_options(options, AsyncRequestOptions)),
            ),
        )
        return await async_send(
            self.client,
            CREATE_PROMPT_DESCRIPTOR,
            call_options,
            CreatePromptResponse.model_validate,
        )

    async def delete(
        self, prompt_id: UUID, **options: Unpack[AsyncRequestOptions]
    ) -> DeletePromptResponse:
        """Delete a prompt

        Permanently delete a prompt and cancel all related scheduled jobs. This will
        also cascade delete all associated prompt runs.

        Requires an instance admin key; organization keys receive `403`. The dashboard
        has no delete either — stop tracking a prompt with `prompts.update()` and
        `enabled: false`, which keeps its history and frees the plan slot.

        Args:
            prompt_id: The ID of the prompt to delete
            **options: What one call may set for itself, overriding the client it goes through.
        """

        from ..types.prompts import DeletePromptResponse

        call_options = group_params(
            [{"in": "path", "key": "prompt_id", "map": "promptId"}], prompt_id=prompt_id
        )
        call_options = merge_params(
            call_options, rename_options(keyword_options(options, AsyncRequestOptions))
        )
        return await async_send(
            self.client,
            DELETE_PROMPT_DESCRIPTOR,
            call_options,
            DeletePromptResponse.model_validate,
        )

    async def get(
        self, prompt_id: UUID, **options: Unpack[AsyncRequestOptions]
    ) -> GetPromptResponse:
        """Get a prompt

        Retrieve a specific prompt by ID

        Args:
            prompt_id: The ID of the prompt
            **options: What one call may set for itself, overriding the client it goes through.
        """

        from ..types.prompts import GetPromptResponse

        call_options = group_params(
            [{"in": "path", "key": "prompt_id", "map": "promptId"}], prompt_id=prompt_id
        )
        call_options = merge_params(
            call_options, rename_options(keyword_options(options, AsyncRequestOptions))
        )
        return await async_send(
            self.client,
            GET_PROMPT_DESCRIPTOR,
            call_options,
            GetPromptResponse.model_validate,
        )

    async def update(
        self,
        prompt_id: UUID,
        *,
        value: str | Missing = MISSING,
        enabled: bool | Missing = MISSING,
        tags: SequenceNotStr[str] | Missing = MISSING,
        premium_models: SequenceNotStr[str] | Missing = MISSING,
        parent_id: UUID | None | Missing = MISSING,
        country: str | None | Missing = MISSING,
        language: str | None | Missing = MISSING,
        **options: Unpack[AsyncRequestOptions],
    ) -> UpdatePromptResponse:
        """Update a prompt

        Update a prompt's properties. Only provided fields will be updated. Toggling
        `enabled` schedules or unschedules the recurring run job.

        Args:
            prompt_id: The ID of the prompt to update
            value: The prompt text
            enabled: Whether the prompt is enabled
            tags: User-defined tags for categorizing this prompt
            premium_models: Replaces the prompt's grounded models. Checked against the organization's premium pool.
            parent_id: Makes the prompt a variant of another prompt in the same brand, taking its own variants with it. Naming one of its own variants swaps the two. Null makes a variant stand on its own.
            country: Country to ask the prompt from. ISO 3166-1 alpha-2 country, from the supported list in the countries and languages guide. Null follows the brand.
            language: Language the prompt is written in. ISO 639-1 language, from the supported list in the countries and languages guide. Null follows the brand. Changing `value` never changes it. The text is not translated.
            **options: What one call may set for itself, overriding the client it goes through.
        """

        from ..types.prompts import UpdatePromptRequest, UpdatePromptResponse

        call_options = group_params(
            [
                {"in": "path", "key": "prompt_id", "map": "promptId"},
                {"in": "body", "key": "value"},
                {"in": "body", "key": "enabled"},
                {"in": "body", "key": "tags"},
                {"in": "body", "key": "premium_models", "map": "premiumModels"},
                {"in": "body", "key": "parent_id", "map": "parentId"},
                {"in": "body", "key": "country"},
                {"in": "body", "key": "language"},
            ],
            prompt_id=prompt_id,
            value=validate_field(UpdatePromptRequest, "value", value),
            enabled=enabled,
            tags=tags,
            premium_models=premium_models,
            parent_id=parent_id,
            country=country,
            language=language,
        )
        call_options = extend_body(
            merge_params(
                call_options,
                rename_options(keyword_options(options, AsyncRequestOptions)),
            ),
        )
        return await async_send(
            self.client,
            UPDATE_PROMPT_DESCRIPTOR,
            call_options,
            UpdatePromptResponse.model_validate,
        )

    @cached_property
    def runs(self) -> AsyncRuns:
        """Individual model answers behind the aggregates"""

        from .runs import AsyncRuns

        return AsyncRuns(self.client)

    @cached_property
    def snapshot(self) -> AsyncSnapshot:
        """Aggregated analytics snapshots for prompts"""

        from .snapshots import AsyncSnapshot

        return AsyncSnapshot(self.client)

    @cached_property
    def with_response(self) -> AsyncPromptsWithResponse:
        """The same calls, answering with the reply as well as what it decoded."""

        return AsyncPromptsWithResponse(self)


class AsyncPromptsWithResponse:
    """The same calls, answering with the reply as well as what it decoded."""

    def __init__(self, prompts: AsyncPrompts) -> None:
        self._client = prompts.client
        self.create = async_with_response(prompts.create)
        self.delete = async_with_response(prompts.delete)
        self.get = async_with_response(prompts.get)
        self.update = async_with_response(prompts.update)

    @cached_property
    def runs(self) -> AsyncRunsWithResponse:
        from .runs import AsyncRuns, AsyncRunsWithResponse

        return AsyncRunsWithResponse(AsyncRuns(self._client))

    @cached_property
    def snapshot(self) -> AsyncSnapshotWithResponse:
        from .snapshots import AsyncSnapshot, AsyncSnapshotWithResponse

        return AsyncSnapshotWithResponse(AsyncSnapshot(self._client))
