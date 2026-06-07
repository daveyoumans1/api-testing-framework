from dataclasses import dataclass
from typing import Optional


@dataclass
class User:
    id: int
    email: str
    first_name: str
    last_name: str
    avatar: str

    @classmethod
    def from_dict(cls, data: dict) -> "User":
        return cls(
            id=data["id"],
            email=data["email"],
            first_name=data["first_name"],
            last_name=data["last_name"],
            avatar=data["avatar"],
        )


@dataclass
class UserList:
    page: int
    per_page: int
    total: int
    total_pages: int
    users: list[User]

    @classmethod
    def from_dict(cls, data: dict) -> "UserList":
        return cls(
            page=data["page"],
            per_page=data["per_page"],
            total=data["total"],
            total_pages=data["total_pages"],
            users=[User.from_dict(u) for u in data["data"]],
        )
