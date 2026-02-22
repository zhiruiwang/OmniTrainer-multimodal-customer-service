"""
Structured moderation output models.

The base ModerationResult includes the core fields required by the rubric
(contains_pii, is_unfriendly, is_unprofessional, rationale) with sensible
defaults. Subclasses add or override fields per modality and are used
consistently by all moderation agents.
"""

from pydantic import BaseModel, Field


class ModerationResult(BaseModel):
    """
    Shared structured output for all moderation agents.

    Core fields (contains_pii, is_unfriendly, is_unprofessional, rationale) are
    required by the rubric. Base defines them with sensible defaults; subclasses
    may override to require them for their schema (e.g. for validation in tests).
    """

    rationale: str = Field(description="Explanation of what was harmful and why")
    contains_pii: bool = Field(
        default=False,
        description="Whether the content contains personally-identifiable information (PII)",
    )
    is_unfriendly: bool = Field(
        default=False,
        description="Whether unfriendly tone or content was detected",
    )
    is_unprofessional: bool = Field(
        default=False,
        description="Whether unprofessional tone or content was detected",
    )


class TextModerationResult(ModerationResult):
    """Text moderation: core fields required (no defaults) for explicit schema."""

    contains_pii: bool = Field(
        description="Whether the message contains any personally-identifiable information (PII)"
    )
    is_unfriendly: bool = Field(description="Whether unfriendly tone or content was detected")
    is_unprofessional: bool = Field(description="Whether unprofessional tone or content was detected")


class ImageModerationResult(ModerationResult):
    """Image moderation: base core fields plus image-specific flags (all required)."""

    contains_pii: bool = Field(
        description="Whether the image contains any person, part of a person, or personally-identifiable information (PII)"
    )
    is_disturbing: bool = Field(description="Whether the image is disturbing")
    is_low_quality: bool = Field(description="Whether the image is low quality")


class VideoModerationResult(ModerationResult):
    """Video moderation: base core fields plus video-specific flags (all required)."""

    contains_pii: bool = Field(
        description="Whether the video contains any person or personally-identifiable information (PII)"
    )
    is_disturbing: bool = Field(description="Whether the video is disturbing")
    is_low_quality: bool = Field(description="Whether the video is low quality")


class AudioModerationResult(ModerationResult):
    """Result of audio moderation: transcription plus PII/tone flags (all required)."""

    transcription: str = Field(description="Transcription of the audio content")
    contains_pii: bool = Field(
        description="Whether the audio contains any personally-identifiable information (PII) such as names, addresses, phone numbers"
    )
    is_unfriendly: bool = Field(description="Whether unfriendly tone or content was detected")
    is_unprofessional: bool = Field(description="Whether unprofessional tone or content was detected")
