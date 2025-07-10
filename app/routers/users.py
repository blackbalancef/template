from fastapi import APIRouter

router = APIRouter()


@router.get('/user/me')
def get_current_user():
    return {
        'id': 1,
        'username': 'testuser',
        'email': 'testuser@example.com',
        'full_name': 'Test User',
        'is_active': True,
    }
