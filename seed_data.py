from app import create_app
from models import Category, Product, User, db

app = create_app()

with app.app_context():
    db.create_all()

    # Create admin if not exists
    if not User.query.filter_by(username="admin").first():
        admin = User(username="admin")
        admin.set_password("admin123")  # change later
        db.session.add(admin)

    # Seed categories and products if empty
    if not Category.query.first():
        c1 = Category(name="Stationery", description="Paper, pens, markers")
        c2 = Category(name="Electronics", description="Cables, drives, batteries")

        db.session.add_all([c1, c2])
        db.session.commit()

        p1 = Product(
            sku="PEN-001",
            name="Ballpoint Pen",
            description="Blue ink pen",
            category_id=c1.id,
            quantity=100,
            cost_price=2.0,
            selling_price=5.0,
        )

        p2 = Product(
            sku="NTB-01",
            name="Notebook A5",
            description="100-page notebook",
            category_id=c1.id,
            quantity=50,
            cost_price=10.0,
            selling_price=25.0,
        )

        p3 = Product(
            sku="USB-16",
            name="USB Drive 16GB",
            description="USB 3.0",
            category_id=c2.id,
            quantity=30,
            cost_price=150.0,
            selling_price=300.0,
        )

        db.session.add_all([p1, p2, p3])
        db.session.commit()

    print("Seeded initial data (admin: admin/admin123).")
