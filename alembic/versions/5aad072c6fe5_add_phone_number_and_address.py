from alembic import op
import sqlalchemy as sa

# revision identifiers
revision = 'your_new_revision_id_here'
down_revision = 'dd20edbb3281'  # previous migration id
branch_labels = None
depends_on = None

def upgrade():
    op.add_column('users', sa.Column('phone_number', sa.String, nullable=True))
    op.add_column('users', sa.Column('address', sa.String, nullable=True))

def downgrade():
    op.drop_column('users', 'phone_number')
    op.drop_column('users', 'address')
