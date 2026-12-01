from decimal import Decimal

from flask_wtf import FlaskForm
from wtforms import (
    SelectField,
    SelectChoice,
    DecimalField,
    TextAreaField,
    SubmitField,
)
from wtforms.validators import (
    DataRequired,
    InputRequired,
    Optional,
    Length,
    ValidationError,
)


class ListingForm(FlaskForm):
    book_id = SelectField(
        "Book",
        coerce=int,
        validators=[InputRequired()],
    )

    listing_type = SelectField(
        "Listing Type",
        choices=[
            SelectChoice("for_sale", "For Sale"),
            SelectChoice("for_exchange", "For Exchange"),
            SelectChoice("sale_or_exchange", "Sale or Exchange"),
        ],
        validators=[DataRequired()],
    )

    condition = SelectField(
        "Book Condition",
        choices=[
            SelectChoice("new", "New"),
            SelectChoice("like_new", "Like New"),
            SelectChoice("good", "Good"),
            SelectChoice("acceptable", "Acceptable"),
            SelectChoice("poor", "Poor"),
        ],
        validators=[DataRequired()],
    )

    price = DecimalField(
        "Price",
        places=2,
        validators=[Optional()],
    )

    description = TextAreaField(
        "Description",
        validators=[Optional(), Length(max=2000)],
    )

    submit = SubmitField("Save Listing")

    def validate_price(self, field):
        value = field.data

        if value is None:
            return

        if not value.is_finite():
            raise ValidationError(
                "Enter a valid finite price."
            )

        if not Decimal("0.01") <= value <= Decimal("99999999.99"):
            raise ValidationError(
                "Enter a valid positive price."
            )

        if value != value.quantize(Decimal("0.01")):
            raise ValidationError(
                "Price must have at most two decimal places."
            )

    def validate(self, extra_validators=None):
        is_valid = super().validate(
            extra_validators=extra_validators
        )

        if self.listing_type.data in (
            "for_sale",
            "sale_or_exchange",
        ):
            if self.price.data is None:
                self.price.errors.append(
                    "Price is required for sale listings."
                )
                is_valid = False

        elif self.listing_type.data == "for_exchange":
            if self.price.data is not None:
                self.price.errors.append(
                    "Exchange listings must not have a price."
                )
                is_valid = False

        return is_valid