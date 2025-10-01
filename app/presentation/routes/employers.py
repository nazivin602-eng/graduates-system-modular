from flask import Blueprint

def create_employers_blueprint(employer_service):
    bp = Blueprint('employers', __name__)
    
    @bp.route("/employers")
    def show_employers():
        employers = employer_service.get_all_employers()
        
        html = "<h2>🏢 Список работодателей</h2>"
        if employers:
            html += "<ul>"
            for e in employers:
                html += f"<li><strong>{e.name}</strong> - {e.industry or 'не указана'}</li>"
            html += "</ul>"
        else:
            html += "<p>Нет работодателей в базе</p>"
        
        html += "<p><a href='/'>🏠 На главную</a></p>"
        return html
    
    return bp