import json

from pydantic import BaseModel, field_validator


class MessageResponse(BaseModel):
    message: str

class ErrorResponse(BaseModel):
    detail: str

class UserPokemonResponse(BaseModel):
    name: str
    height: float
    weight: float
    types: list[str]
    level: int

    @field_validator("types", mode="before")
    @classmethod
    def normalize_types(cls, value):
        # Converte registros antigos que possam estar salvos como texto
        if isinstance(value, str):
            try:
                tipo = json.loads(value)
            except json.JSONDecodeError:
                tipo = value

            if isinstance(tipo, list):
                return tipo

            return [item.strip() for item in tipo.split(",") if item.strip()]

        return value


class UserPokemonDetailResponse(UserPokemonResponse):
    message: str


class UserPokemonListResponse(BaseModel):
    data: list[UserPokemonResponse]
    message: str


class PokeAPIResult(BaseModel):
    name: str
    url: str


class PokeAPIData(BaseModel):
    count: int
    next: str | None
    previous: str | None
    results: list[PokeAPIResult]


class PaginationResponse(BaseModel):
    total: int
    limit: int
    offset: int
    next: str
    previous: str | None
    message: str | None = None


class PokeAPIListResponse(BaseModel):
    data: PokeAPIData
    pagination: PaginationResponse


class PokemonSprites(BaseModel):
    front_default: str | None
    back_default: str | None


class PokeAPIDetailResponse(BaseModel):
    name: str
    id: int
    height: float
    weight: float
    types: list[str]
    level: int
    sprites: PokemonSprites
    message: str