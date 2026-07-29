from enum import IntEnum

from fastapi import Depends, Header, HTTPException


class RoleLevel(IntEnum):
    analyst = 1
    admin = 2


def get_role_level(role: str) -> RoleLevel:
    try:
        return RoleLevel[role]
    except KeyError as exc:
        raise HTTPException(status_code=403, detail="Invalid role") from exc


def role_required(min_role: RoleLevel):
    def checker(x_role: str = Header(default="analyst", alias="X-Role")) -> str:
        level = get_role_level(x_role)
        if level < min_role:
            raise HTTPException(status_code=403, detail="Insufficient role")
        return x_role

    return Depends(checker)
