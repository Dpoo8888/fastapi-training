from app.db.database import SessionLocal
from app.models.user import User

db = SessionLocal()

# Xóa tất cả user
db.query(User).delete()

# Hoặc xóa những email không hợp lệ
# db.query(User).filter(User.email == "string").delete()
# db.query(User).filter(User.email == "duongnguyen@gmail").delete()

db.commit()
db.close()

print("Done! DB reset xong.")
