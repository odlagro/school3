from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from models import db, User, VALID_ROLES
from forms import UserForm
from functools import wraps
import re

users_bp = Blueprint("users_bp", __name__, url_prefix="/usuarios")

def roles_required(roles):
    def decorator(fn):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            if not current_user.is_authenticated:
                flash("Faça login para continuar.", "warning")
                return redirect(url_for("auth_bp.login"))
            if current_user.role not in roles:
                flash("Acesso negado. Permissão insuficiente.", "danger")
                return redirect(url_for("home"))
            return fn(*args, **kwargs)
        return wrapper
    return decorator

@users_bp.route("/", methods=["GET"])
@login_required
@roles_required(["Diretoria"])
def list_users():
    users = User.query.order_by(User.created_at.desc()).all()
    return render_template("users_list.html", users=users)

@users_bp.route("/novo", methods=["GET", "POST"])
@login_required
@roles_required(["Diretoria"])
def create_user():
    form = UserForm()
    if form.validate_on_submit():
        email = form.email.data.lower().strip()
        role = form.role.data
        password = form.password.data or ""

        if role not in VALID_ROLES:
            flash("Tipo de usuário inválido.", "danger")
            return render_template("user_form.html", form=form, mode="create")

        if not re.fullmatch(r"\d{6}", password):
            flash("A senha deve ter exatamente 6 dígitos numéricos.", "danger")
            return render_template("user_form.html", form=form, mode="create")

        if User.query.filter_by(email=email).first():
            flash("Já existe um usuário com este e-mail.", "danger")
            return render_template("user_form.html", form=form, mode="create")

        user = User(role=role, email=email)
        user.set_password(password)
        db.session.add(user)
        db.session.commit()
        flash("Usuário criado com sucesso!", "success")
        return redirect(url_for("users_bp.list_users"))

    return render_template("user_form.html", form=form, mode="create")

@users_bp.route("/<int:user_id>/editar", methods=["GET", "POST"])
@login_required
@roles_required(["Diretoria"])
def edit_user(user_id):
    user = User.query.get_or_404(user_id)
    form = UserForm(obj=user)

    if form.validate_on_submit():
        email = form.email.data.lower().strip()
        role = form.role.data
        password = form.password.data or ""

        if role not in VALID_ROLES:
            flash("Tipo de usuário inválido.", "danger")
            return render_template("user_form.html", form=form, mode="edit")

        # Checar e-mail duplicado
        existing = User.query.filter_by(email=email).first()
        if existing and existing.id != user.id:
            flash("Já existe um usuário com este e-mail.", "danger")
            return render_template("user_form.html", form=form, mode="edit")

        user.email = email
        user.role = role

        if password:
            if not re.fullmatch(r"\d{6}", password):
                flash("A senha deve ter exatamente 6 dígitos numéricos.", "danger")
                return render_template("user_form.html", form=form, mode="edit")
            user.set_password(password)

        db.session.commit()
        flash("Usuário atualizado com sucesso!", "success")
        return redirect(url_for("users_bp.list_users"))

    return render_template("user_form.html", form=form, mode="edit")

@users_bp.route("/<int:user_id>/excluir", methods=["POST"])
@login_required
@roles_required(["Diretoria"])
def delete_user(user_id):
    user = User.query.get_or_404(user_id)
    db.session.delete(user)
    db.session.commit()
    flash("Usuário excluído com sucesso!", "success")
    return redirect(url_for("users_bp.list_users"))
