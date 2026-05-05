"""rosonatt

Revision ID: a95a201d464a
Revises: 
Create Date: 2026-04-30 19:46:47.299935

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'a95a201d464a'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # Cria a tabela no banco de dados
    op.create_table(
        'usuarios_rosonatt',
        sa.Column('id', sa.Integer(), primary_key=True),
        sa.Column('nome', sa.String(length=100), nullable=False)
    )


def downgrade() -> None:
    # Remove a tabela caso você precise desfazer a migration
    op.drop_table('usuarios_rosonatt')