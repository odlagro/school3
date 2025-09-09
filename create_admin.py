import re
from getpass import getpass
from app import create_app
from models import db, User, VALID_ROLES

app = create_app()

def input_role():
    print("Selecione o tipo para o primeiro usuário (admin):")
    for i, r in enumerate(VALID_ROLES, start=1):
        print(f"{i}) {r}")
    while True:
        try:
            idx = int(input("Opção: ").strip())
            if 1 <= idx <= len(VALID_ROLES):
                return VALID_ROLES[idx-1]
        except:
            pass
        print("Opção inválida.")

with app.app_context():
    email = input("E-mail do primeiro usuário (Diretoria recomendado): ").strip().lower()
    role = input_role()

    while True:
        pwd = getpass("Senha (exatos 6 dígitos): ").strip()
        if re.fullmatch(r"\d{6}", pwd):
            break
        print("A senha deve ter exatamente 6 dígitos numéricos.")

    if User.query.filter_by(email=email).first():
        print("Já existe um usuário com este e-mail.")
    else:
        u = User(email=email, role=role)
        u.set_password(pwd)
        db.session.add(u)
        db.session.commit()
        print(f"Usuário {email} criado com sucesso.")
