from app.business.models.graduate import GraduateModel

class GraduateService:
    def __init__(self, db):
        self.db = db
    
    def create_graduate(self, data):
        graduate = GraduateModel(
            last_name=data["last_name"],
            first_name=data["first_name"],
            middle_name=data.get("middle_name"),
            email=data.get("email"),
            phone=data.get("phone"),
            address=data.get("address")
        )
        self.db.session.add(graduate)
        self.db.session.commit()
        return graduate
    
    def get_all_graduates(self):
        return GraduateModel.query.all()
    
    def search_graduates(self, search_term):
        return GraduateModel.query.filter(
            (GraduateModel.last_name.ilike(f"%{search_term}%")) |
            (GraduateModel.first_name.ilike(f"%{search_term}%")) |
            (GraduateModel.email.ilike(f"%{search_term}%"))
        ).all()
    
    def get_statistics(self):
        total = GraduateModel.query.count()
        return {"total": total, "message": f"Всего выпускников: {total}"}