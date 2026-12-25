"""add user_id to tasks

Revision ID: bb339c89fde9
Revises: 6f4db3992b4c
Create Date: 2026-12-25 15:36:01.551875

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'bb339c89fde9'
down_revision: Union[str, Sequence[str], None] = '6f4db3992b4c'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

def upgrade() -> None:
    op.add_column(
        'tasks',
        sa.Column('user_id', sa.Integer(), nullable=True)
    )

    op.create_foreign_key(
        'fk_tasks_user_id_users',
        'tasks',
        'users',
        ['user_id'],
        ['id'],
        ondelete='CASCADE'
    )


def downgrade() -> None:
    op.drop_constraint(
        'fk_tasks_user_id_users',
        'tasks',
        type_='foreignkey'
    )

    op.drop_column('tasks', 'user_id')