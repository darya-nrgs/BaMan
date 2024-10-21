from rest_framework import viewsets, permissions
from rest_framework.response import Response
from rest_framework.decorators import action
from django.core.mail import send_mail
from .models import Store, User
from .serializers import store_serializer , storeUpdate_serializers

class StoreViewSet(viewsets.ModelViewSet):
    queryset = Store.objects.all()
    serializer_class = StoreSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly] # Allow unauthenticated users to view stores

    def get_serializer_class(self):
        if self.action == 'update':
            return storeUpdate_serializers
        else:
            return super().get_serializer_class() # #parent method (super())

    @action(detail=False, methods=['post'])
    def register(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        # Create a new User for the store
        user = Users.objects.create_user(
            username=request.data.get('username'), 
            email=request.data.get('email'),
            password=request.data.get('password')
        )

        # Associate the store with the new user
        serializer.save(user=user)

        return Response(serializer.data, status=201)

    @action(detail=True, methods=['put'])
    def update_details(self, request, pk=None):
       """
       Updates store details (excluding user).
       """
       store = self.get_object()

       # Check if user is associated with the store 
       if store.user and request.user != store.user:
           return Response({'error': 'You are not authorized to update this store.'}, status=403)

       serializer = self.get_serializer(store, data=request.data, partial=True)
       serializer.is_valid(raise_exception=True)
       serializer.save()

       return Response(serializer.data)

    @action(detail=True, methods=['post'])
    def make_payment(self, request, pk=None):
        """
        Handles payment processing for the store. 
        """
        store = self.get_object()

        # Check if user is associated with the store
        if store.user and request.user != store.user:
            return Response({'error': 'You are not authorized to make payments for this store.'}, status=403)

        # Integrate with a payment gateway (Stripe, PayPal, etc.)
        # Example: Stripe integration (you'll need to install and configure Stripe)
        import stripe
        stripe.api_key = 'sk_test_YOUR_STRIPE_SECRET_KEY' # Replace with your Stripe secret key

        try:
            payment_intent = stripe.PaymentIntent.create(
                amount=request.data.get('amount'),
                currency='usd', # Or the desired currency
                # ... additional options like customer ID, payment methods, etc.
            )

            # Save payment information in your database
            # ...

            return Response({'client_secret': payment_intent.client_secret}, status=200)
        except stripe.error.CardError as e:
            # Handle card errors (e.g., invalid card, insufficient funds)
            return Response({'error': str(e)}, status=400)
        except Exception as e:
            # Handle other exceptions
            return Response({'error': str(e)}, status=500)

    # You can add more actions as needed, like:
    # - Retrieve store statistics (post counts, views, etc.)
    # - View payment history
    # - Update payment methods

# ... your serializers.py ...

    