from app.database import engine, Base
from app.models import User, Task
from app.auth import get_password_hash
from sqlalchemy.orm import Session


def init_db():
    print("正在初始化数据库...")
    Base.metadata.create_all(bind=engine)
    print("数据库表创建成功！")
    
    db = Session(bind=engine)
    
    admin_user = db.query(User).filter(User.username == "admin").first()
    if not admin_user:
        admin_user = User(
            username="admin",
            email="admin@example.com",
            hashed_password=get_password_hash("admin123")
        )
        db.add(admin_user)
        db.commit()
        db.refresh(admin_user)
        print("创建测试用户: admin / admin123")
    
    test_task = db.query(Task).filter(Task.title == "测试任务").first()
    if not test_task:
        test_task = Task(
            title="测试任务",
            description="这是一个测试任务",
            owner_id=admin_user.id
        )
        db.add(test_task)
        db.commit()
        print("创建测试任务: 测试任务")
    
    db.close()
    print("数据库初始化完成！")


if __name__ == "__main__":
    init_db()
