from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SubmitField
from wtforms.validators import DataRequired, Length, Optional, URL


class ProfileForm(FlaskForm):
    """Form for editing user profile information."""

    name = StringField(
        "Full Name",
        validators=[
            DataRequired(message="Name is required."),
            Length(min=2, max=100),
        ],
    )

    bio = TextAreaField(
        "About Me",
        validators=[
            Optional(),
            Length(max=255),
        ],
    )

    city = StringField(
        "City",
        validators=[
            Optional(),
            Length(max=100),
        ],
    )

    profile_image = StringField(
        "Profile Image URL",
        validators=[
            Optional(),
            URL(message="Please enter a valid URL."),
            Length(max=255),
        ],
    )

    submit = SubmitField("Save Changes")
