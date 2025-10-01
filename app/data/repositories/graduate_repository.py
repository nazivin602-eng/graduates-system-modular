from app.business.models.graduate import GraduateModel

class GraduateRepository:
    def __init__(self, db):
        self.db = db
    
    def find_all(self):
        return GraduateModel.query.all()
    
    def find_by_id(self, id):
        return GraduateModel.query.get(id)
    
    def save(self, graduate):
        self.db.session.add(graduate)
        self.db.session.commit()
        return graduate