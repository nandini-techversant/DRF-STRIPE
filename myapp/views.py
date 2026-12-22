from django.shortcuts import render
from rest_framework.views import APIView
from .serializers import StripePaymentSerializer
from rest_framework.response import Response

# Create your views here.


import stripe
stripe.api_key = os.getenv("STRIPE_SECRET_KEY")


class StripePaymentView(APIView):
    def post(self, request, format=None):
        serializer = StripePaymentSerializer(data=request.data)

        if serializer.is_valid():
            try:
                # Create Stripe Payment Intent (TEST MODE)
                payment_intent = stripe.PaymentIntent.create(
                    amount=1000,  # 10.00 in the smallest currency unit
                    currency="inr",
                    automatic_payment_methods={
                        "enabled": True
                    }
                )

                return Response({
                    "message": "Payment Intent created successfully",
                    "payment_intent_id": payment_intent.id,
                    "client_secret": payment_intent.client_secret,
                    "status": payment_intent.status,
                    "serializer_data": serializer.data
                }, status=status.HTTP_200_OK)

            except stripe.error.StripeError as e:
                return Response({
                    "error": str(e)
                }, status=status.HTTP_400_BAD_REQUEST)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)