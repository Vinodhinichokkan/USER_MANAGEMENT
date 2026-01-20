from app.modules.user_modules import User 
from app.utils.user_utils import hash_password 
def create_user(db, user): 
    new_user = User( 
        name=user.name, 
        email=user.email,
        password=hash_password(user.password) 
    )
    db.add(new_user) 
    db.commit() 
    db.refresh(new_user) 
    return new_user