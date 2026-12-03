from sqlalchemy import create_engine

engine = create_engine("postgresql+psycopg2://postgres:H7weder5@localhost:5432/prototipo_0", echo=True)