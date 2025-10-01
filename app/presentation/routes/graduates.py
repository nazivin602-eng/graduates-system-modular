from flask import Blueprint, request, redirect

def create_graduates_blueprint(db, graduate_service):
    bp = Blueprint('graduates', __name__)
    
    @bp.route("/graduates")
    def show_graduates():
        graduates = graduate_service.get_all_graduates()
        
        html = "<h2>👥 Список выпускников</h2>"
        if graduates:
            html += "<ul>"
            for g in graduates:
                html += f"<li><strong>{g.get_full_name()}</strong> - {g.email or 'нет email'}</li>"
            html += "</ul>"
        else:
            html += "<p>Нет выпускников в базе</p>"
        
        html += "<p><a href='/add-graduate'>➕ Добавить выпускника</a></p>"
        html += "<p><a href='/'>🏠 На главную</a></p>"
        return html
    
    @bp.route("/add-graduate", methods=["GET", "POST"])
    def add_graduate():
        if request.method == "POST":
            last_name = request.form.get("last_name", "").strip()
            first_name = request.form.get("first_name", "").strip()
            email = request.form.get("email", "").strip()
            
            if not last_name or not first_name:
                return "❌ Ошибка: Фамилия и имя обязательны", 400
            
            try:
                graduate_service.create_graduate({
                    "last_name": last_name,
                    "first_name": first_name,
                    "email": email
                })
                return redirect("/graduates")
            except Exception as e:
                return f"❌ Ошибка: {str(e)}", 500
        
        return """
        <!DOCTYPE html>
        <html>
        <head><title>Добавить выпускника</title></head>
        <body>
            <h2>➕ Добавить выпускника</h2>
            <form method="POST">
                <p>Фамилия: <input type="text" name="last_name" required></p>
                <p>Имя: <input type="text" name="first_name" required></p>
                <p>Email: <input type="email" name="email"></p>
                <button type="submit">💾 Сохранить</button>
            </form>
            <p><a href="/graduates">📋 К списку</a></p>
        </body>
        </html>
        """
    
    return bp