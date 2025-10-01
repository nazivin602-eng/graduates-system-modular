from app.business.models.employer import EmployerModel

class EmployerService:
    def __init__(self, db):
        self.db = db
    
    def create_employer(self, data):
        employer = EmployerModel(
            name=data["name"],
            industry=data.get("industry"),
            contact_person=data.get("contact_person"),
            contact_phone=data.get("contact_phone"),
            email=data.get("email")
        )
        self.db.session.add(employer)
        self.db.session.commit()
        return employer
    
    def get_all_employers(self):
        return EmployerModel.query.all()
    
    def get_statistics(self):
        total = EmployerModel.query.count()
        return {"total": total, "message": f"Всего работодателей: {total}"}