import { useLocation } from 'react-router-dom';
import { useEffect } from 'react';
import './CheckoutPage.css';

export default function CheckoutPage() {
  const location = useLocation();
  const { form } = location.state || {};

  useEffect(() => {
    // Load PayPal script
    const script = document.createElement("script");
    script.src = "https://www.paypal.com/sdk/js?client-id=AfrFUk-G7LwFgECdt9uUxzQIzfaBtRIoCVcPQlh0miSkdGGMg2Ca1krotFGbqSShZ3Ti0MLYASd5kbRt&currency=USD";
    script.addEventListener("load", () => {
      window.paypal.Buttons({
        createOrder: (data, actions) => {
          return actions.order.create({
            purchase_units: [{
              amount: {
                value: form.estimatedCost,
              },
            }],
          });
        },
        onApprove: async (data, actions) => {
          const details = await actions.order.capture();
          alert("Payment Successful via PayPal!");
          console.log("PayPal payment details:", details);
        },
      }).render("#paypal-button-container");
    });
    document.body.appendChild(script);
  }, [form]);

  const handleMpesaPay = async () => {
    try {
      const response = await fetch("http://localhost:5000/mpesa/stkpush", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          phone: "254712345678", // test number
          amount: form.estimatedCost,
        }),
      });
      if (!response.ok) {
        const error = await response.json();
        alert(error.message || "Failed to initiate M-Pesa payment");
        return;
      }
      const result = await response.json();
      alert(result.message || "M-Pesa initiated");
    } catch (err) {
      console.error("Error initiating M-Pesa payment:", err);
      alert("Failed to initiate M-Pesa payment. Please try again later." + err.message);
    }
  };
  return (
    <div className="checkout">
      <h2>Checkout</h2>
      <div className='parcel-details'>
        <p><strong>Sender:</strong> {form.sender}</p>
        <p><strong>Recipient:</strong> {form.recipient}</p>
        <p><strong>From:</strong> {form.pickup}</p>
        <p><strong>To:</strong> {form.dropoff}</p>
        <p><strong>Weight:</strong> {form.weight} kg</p>
        <p><strong>Estimated Cost:</strong> KES {form.estimatedCost}</p>
      </div>
      <div className='payment-container'>
      <h3>Choose Payment Method</h3>

        <div id="paypal-button-container"></div>

        <button onClick={handleMpesaPay} style={{ marginTop: "20px" }}>
          Pay with M-Pesa
        </button>
      </div>
    </div>
  );
}
