from app.database import init_db
from app.models import Base
from sqlalchemy import inspect, create_engine
import os

def test_database_tables():
    db_path = './alfa_tasks.db'
    # Solo inicializa la base de datos y verifica las tablas, sin borrar el archivo
    init_db()
    engine = create_engine(f'sqlite:///{db_path}')
    inspector = inspect(engine)
    tables = inspector.get_table_names()
    assert 'tasks' in tables
    assert 'projects' in tables
