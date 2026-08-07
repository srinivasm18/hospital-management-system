from fastapi import Depends, HTTPException, status
from app.api.dependencies import get_current_user

def require_roles(*allowed_roles):
    def role_checker(current_user=Depends(get_current_user)):
        user_role = (
            current_user.role.value
            if hasattr(current_user.role, "value")
            else current_user.role
        )

        allowed = [
            role.value if hasattr(role, "value") else role
            for role in allowed_roles
        ]

        if user_role not in allowed:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="You don't have permission to perform this action.",
            )

        return current_user

    return role_checker