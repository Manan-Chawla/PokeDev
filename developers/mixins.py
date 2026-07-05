from django.shortcuts import redirect


class TermsRequiredMixin:
    def dispatch(self, request, *args, **kwargs):
        if request.user.is_authenticated and not request.user.developer_profile.terms_accepted:
            return redirect("accounts:terms")
        return super().dispatch(request, *args, **kwargs)
