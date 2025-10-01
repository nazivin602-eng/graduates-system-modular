from app import db

class EmployerModel(db.Model):
    __tablename__ = "employers"
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(300), nullable=False)
    industry = db.Column(db.String(200))
    address = db.Column(db.String(300))
    website = db.Column(db.String(300))
    contact_person = db.Column(db.String(200))
    contact_phone = db.Column(db.String(100))
    email = db.Column(db.String(200))