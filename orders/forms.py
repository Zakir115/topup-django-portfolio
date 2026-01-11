from django import forms


class CheckoutForm(forms.Form):
    target = forms.CharField(
        label="Tujuan",
        max_length=64,
        widget=forms.TextInput(
            attrs={
                "class": "form-control",
                "placeholder": "Contoh: UserID/Server atau nomor HP",
            }
        ),
        help_text="Masukkan tujuan top up sesuai produk (ID game / nomor HP).",
    )

    confirm = forms.BooleanField(
        label="Saya sudah mengisi data dengan benar",
        required=True,
        widget=forms.CheckboxInput(attrs={"class": "form-check-input"}),
    )


class OrderCheckForm(forms.Form):
    code = forms.UUIDField(
        label="Kode Pesanan",
        widget=forms.TextInput(
            attrs={
                "class": "form-control",
                "placeholder": "Contoh: 8f3a0c2e-....",
            }
        ),
    )
    email = forms.EmailField(
        label="Email",
        widget=forms.EmailInput(
            attrs={
                "class": "form-control",
                "placeholder": "Email yang dipakai saat order dibuat",
            }
        ),
    )