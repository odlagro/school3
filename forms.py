from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField, SelectField
from wtforms.validators import DataRequired, Email, Length, Regexp
from models import VALID_ROLES

class LoginForm(FlaskForm):
    email = StringField("E-mail", validators=[DataRequired(), Email()])
    password = PasswordField("Senha (6 dígitos)", validators=[
        DataRequired(),
        Length(min=6, max=6, message="A senha deve ter exatamente 6 dígitos."),
        Regexp(r"^\d{6}$", message="A senha deve conter exatamente 6 dígitos numéricos.")
    ])
    submit = SubmitField("Entrar")

class UserForm(FlaskForm):
    role = SelectField("Tipo", choices=[(r, r) for r in VALID_ROLES], validators=[DataRequired()])
    email = StringField("E-mail", validators=[DataRequired(), Email()])
    # No cadastro, exigir; na edição, deixaremos opcional (validamos na view)
    password = PasswordField("Senha (6 dígitos)", validators=[
        Length(min=0, max=6, message="A senha deve ter até 6 dígitos.")
    ])
    submit = SubmitField("Salvar")
