# core/payment_views.py

import razorpay
from django.conf import settings
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import status

from .models import Order, OrderItem, Product


class CreateOrderView(APIView):
    """
    POST /api/create-order/

    Expected JSON body:
    {
      "amount": 499.00,          # total in rupees
      "items": [
        {"id": 1, "quantity": 2},
        {"id": 5, "quantity": 1}
      ]
    }

    Requires Authorization: Bearer <access>.
    """

    permission_classes = [IsAuthenticated]

    def post(self, request):
        amount = request.data.get("amount")
        items = request.data.get("items", [])

        if not amount or not items:
            return Response(
                {"detail": "Amount and items are required."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        try:
            amount_paise = int(float(amount) * 100)
        except (TypeError, ValueError):
            return Response(
                {"detail": "Invalid amount."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        # Create Razorpay client
        client = razorpay.Client(
            auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET)
        )

        # Create Razorpay order
        try:
            rp_order = client.order.create(
                {
                    "amount": amount_paise,
                    "currency": "INR",
                    "payment_capture": 1,
                }
            )
        except Exception as e:
            return Response(
                {"detail": "Error creating Razorpay order.", "error": str(e)},
                status=status.HTTP_502_BAD_GATEWAY,
            )

        # Create local Order record with status 'purchased'
        order_obj = Order.objects.create(
            user=request.user,
            total_amount=amount,
            status="purchased",
            razorpay_order_id=rp_order["id"],
        )

        # Create OrderItems
        for item in items:
            try:
                product = Product.objects.get(id=item["id"])
                qty = int(item.get("quantity", 1))
            except (Product.DoesNotExist, KeyError, ValueError):
                continue

            if qty <= 0:
                continue

            OrderItem.objects.create(
                order=order_obj,
                product=product,
                quantity=qty,
                price=product.price,
            )

        # Response for React checkout.js
        return Response(
            {
                "order_id": rp_order["id"],
                "amount": amount_paise,
                "currency": "INR",
                "key": settings.RAZORPAY_KEY_ID,
            },
            status=status.HTTP_201_CREATED,
        )
