from app import create_app, db
from app.models import User

app = create_app()

with app.app_context():
    # Supprimer les anciens utilisateurs (facultatif mais utile pour être sûr)
    db.session.query(User).delete()

    # Ajouter un utilisateur propre
    user = User(email='admin@example.com', password='123456')
    db.session.add(user)
    db.session.commit()

    print("✅ Utilisateur admin@example.com créé avec mot de passe 123456.")
    print("ℹ️ Vous pouvez maintenant vous connecter avec ces identifiants.")