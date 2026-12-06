import os

os.environ["DATABASE_URL"] = ""
os.environ["SECRET_KEY"] = ""
os.environ["CLOUDINARY_URL"] = ""
os.environ["ALLOWED_HOSTS"] = '["localhost", "127.0.0.1"]'
os.environ["CLIENT_ORIGIN"] = ""
# os.environ["DEV"] = "1"  # décommenter pour utiliser SQLite en local