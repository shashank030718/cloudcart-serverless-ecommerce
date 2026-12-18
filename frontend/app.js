
// ==========================================
// 1. PRODUCT CATALOG
// ==========================================

const products = [
    {
        id: "PROD701",
        name: "Wireless Mouse",
        price: 799,
        image: "https://images.unsplash.com/photo-1527814050087-3793815479db?auto=format&fit=crop&w=800&q=85"
    },
    {
        id: "PROD702",
        name: "Mechanical Keyboard",
        price: 1999,
        image: "https://images.unsplash.com/photo-1587829741301-dc798b83add3?auto=format&fit=crop&w=800&q=85"
    },
    {
        id: "PROD703",
        name: "USB-C Hub",
        price: 1299,
        image: "https://images.unsplash.com/photo-1625842268584-8f3296236761?auto=format&fit=crop&w=800&q=85"
    }
];


// ==========================================
// 2. HTML ELEMENT REFERENCES
// ==========================================

const productList = document.getElementById("productList");
const productSelect = document.getElementById("productSelect");
const orderForm = document.getElementById("orderForm");
const customerName = document.getElementById("customerName");
const customerEmail = document.getElementById("customerEmail");
const quantity = document.getElementById("quantity");
const totalAmount = document.getElementById("totalAmount");
const result = document.getElementById("result");
const submitButton = document.getElementById("submitButton");


// ==========================================
// 3. API GATEWAY ENDPOINT
// ==========================================

const API_URL =
    "https://kdu2upz3h1.execute-api.ap-south-1.amazonaws.com/orders";


// ==========================================
// 4. DISPLAY PRODUCTS
// ==========================================

function displayProducts() {

    products.forEach(function(product) {

        const card = document.createElement("div");

        card.className = "product-card";

        card.innerHTML = `
            <div class="product-image">
                <img
                    src="${product.image}"
                    alt="${product.name}"
                    loading="lazy"
                >
            </div>

            <h3>${product.name}</h3>

            <p class="product-price">
                ₹${product.price.toLocaleString("en-IN")}
            </p>

            <button type="button"
                onclick="selectProduct('${product.id}')">
                Select Product
            </button>
        `;

        productList.appendChild(card);


        // Add product to dropdown

        const option = document.createElement("option");

        option.value = product.id;

        option.textContent =
            `${product.name} - ₹${product.price.toLocaleString("en-IN")}`;

        productSelect.appendChild(option);

    });

}


// ==========================================
// 5. SELECT PRODUCT
// ==========================================

function selectProduct(productId) {

    productSelect.value = productId;

    calculateTotal();

    result.textContent = "";

    result.className = "result";

}


// ==========================================
// 6. CALCULATE TOTAL AMOUNT
// ==========================================

function calculateTotal() {

    const selectedProduct = products.find(
        product => product.id === productSelect.value
    );

    const qty = Number(quantity.value);

    if (
        !selectedProduct ||
        !Number.isInteger(qty) ||
        qty < 1 ||
        qty > 100
    ) {

        totalAmount.textContent = "₹0.00";

        return;

    }

    const total = selectedProduct.price * qty;

    totalAmount.textContent =
        `₹${total.toLocaleString("en-IN", {
            minimumFractionDigits: 2,
            maximumFractionDigits: 2
        })}`;

}


// ==========================================
// 7. LISTEN FOR CHANGES
// ==========================================

productSelect.addEventListener("change", calculateTotal);

quantity.addEventListener("input", calculateTotal);


// ==========================================
// 8. SUBMIT ORDER
// ==========================================

orderForm.addEventListener("submit", async function(event) {

    event.preventDefault();

    const selectedProduct = products.find(
        product => product.id === productSelect.value
    );

    if (!selectedProduct) {

        showMessage("Please select a product.", "error");

        return;

    }

    const name = customerName.value.trim();

    const email = customerEmail.value.trim();

    const qty = Number(quantity.value);


    // Validate customer name

    if (name.length < 2 || name.length > 100) {

        showMessage("Please enter a valid customer name.", "error");

        return;

    }


    // Validate email

    if (!customerEmail.checkValidity() || email.length > 254) {

        showMessage("Please enter a valid email address.", "error");

        return;

    }


    // Validate quantity

    if (!Number.isInteger(qty) || qty < 1 || qty > 100) {

        showMessage("Quantity must be between 1 and 100.", "error");

        return;

    }


    // Prepare order

    const order = {

        customer_name: name,

        email: email,

        product_id: selectedProduct.id,

        quantity: qty

    };


    // Disable button

    submitButton.disabled = true;

    submitButton.textContent = "Processing...";

    showMessage("Submitting your order...", "success");


    try {

        const response = await fetch(API_URL, {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify(order)

        });


        const data = await response.json();


        if (!response.ok) {

            throw new Error(
                data.error || data.message ||
                `Request failed: ${response.status}`
            );

        }


        // Display successful order

        const acceptedOrder = data.order;

        showMessage(

            `Order accepted successfully!

Order ID: ${acceptedOrder.order_id}

Customer: ${acceptedOrder.customer_name}

Product: ${acceptedOrder.product_name}

Quantity: ${acceptedOrder.quantity}

Total: ₹${Number(acceptedOrder.total_amount).toLocaleString("en-IN")}

Status: ${acceptedOrder.status}

Your order is being processed.`,

            "success"

        );


        orderForm.reset();

        calculateTotal();


    } catch (error) {

        console.error("Order error:", error);

        showMessage(
            error.message || "Unable to submit your order.",
            "error"
        );

    } finally {

        submitButton.disabled = false;

        submitButton.textContent = "Place Order";

    }

});


// ==========================================
// 9. DISPLAY MESSAGES
// ==========================================

function showMessage(message, type) {

    result.textContent = message;

    result.className = `result ${type}`;

}


// ==========================================
// 10. INITIALIZE STORE
// ==========================================

displayProducts();

calculateTotal();
