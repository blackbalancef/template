from sqlalchemy.ext.asyncio import AsyncSession

from app.models.base import User


async def test_create_user(db_session_for_test: AsyncSession):
    user = User(
        email='test@test.com',
        password='test',
    )
    db_session_for_test.add(user)
    await db_session_for_test.commit()

    await db_session_for_test.refresh(user)
    assert user.id is not None
    assert user.email == 'test@test.com'
    assert user.password == 'test'
    assert user.created_at is not None
    assert user.updated_at is not None
    assert abs((user.created_at - user.updated_at).total_seconds()) < 1


async def test_update_user(db_session_for_test: AsyncSession):
    user = User(
        email='test@test.com',
        password='test',
    )
    db_session_for_test.add(user)
    await db_session_for_test.commit()
    old_updated_at = user.updated_at

    user.email = 'test2@test.com'
    await db_session_for_test.commit()
    await db_session_for_test.refresh(user)

    assert user.email == 'test2@test.com'
    assert user.password == 'test'
    assert user.created_at is not None
    assert user.updated_at is not None
    assert abs((user.created_at - user.updated_at).total_seconds()) < 1
    assert user.updated_at > old_updated_at
