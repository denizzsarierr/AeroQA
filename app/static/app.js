const $ = (id) => document.getElementById(id);

const state = {
    flight: null,
    passenger: null,
    seat: null,
    pricing: null
};


function money(value) {
    return `${(value / 100).toFixed(2)} PLN`;
}


function showMessage(message, type = "error") {
    const element = $("message");

    element.textContent = message;
    element.className = type;
    element.hidden = false;

    element.scrollIntoView({
        behavior: "smooth",
        block: "nearest"
    });
}


function clearMessage() {
    $("message").hidden = true;
}


async function api(url, data = null) {
    const options = data === null ? {} : {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify(data)
    };

    const response = await fetch(url, options);
    const result = await response.json();

    if (!response.ok) {
        throw new Error(result.error || "Request failed.");
    }

    return result;
}


function hideSections(...sections) {
    sections.forEach(id => {
        $(id).hidden = true;
    });
}


function invalidatePricing() {
    state.pricing = null;
    $("price-summary").replaceChildren();
    $("payment-section").hidden = true;
}


function resetBookingState() {
    state.flight = null;
    state.passenger = null;
    state.seat = null;

    invalidatePricing();

    hideSections(
        "passenger-section",
        "seat-section",
        "pricing-section",
        "confirmation-section"
    );
}


// Flight Search

$("search-form").addEventListener("submit", async event => {
    event.preventDefault();

    clearMessage();
    resetBookingState();

    $("flight-results").replaceChildren();

    const origin = $("origin").value;
    const destination = $("destination").value;

    const params = new URLSearchParams({
        origin,
        destination
    });

    try {
        const result = await api(`/api/flights?${params}`);

        if (result.count === 0) {
            showMessage("No matching flights found.");
            return;
        }

        result.flights.forEach(flight => {
            const card = document.createElement("div");
            card.className = "flight-card";

            const info = document.createElement("div");

            info.textContent =
                `${flight.flight_number} | ` +
                `${flight.origin} → ${flight.destination} | ` +
                `${flight.departure_time.replace("T", " ")} | ` +
                `${money(flight.base_price)}`;

            const button = document.createElement("button");

            button.textContent = "Select Flight";
            button.dataset.flightId = flight.id;

            button.addEventListener("click", () => {
                selectFlight(flight, card);
            });

            card.append(info, button);

            $("flight-results").appendChild(card);
        });

    } catch (error) {
        showMessage(error.message);
    }
});


function selectFlight(flight, card) {
    resetBookingState();
    clearMessage();

    state.flight = flight;

    document.querySelectorAll(".flight-card")
        .forEach(element => {
            element.classList.remove("selected");
        });

    card.classList.add("selected");

    $("passenger-section").hidden = false;
}


// Passenger Validation

$("passenger-form").addEventListener("submit", async event => {
    event.preventDefault();

    clearMessage();

    state.passenger = null;
    state.seat = null;

    invalidatePricing();
    hideSections("seat-section", "pricing-section");

    const passenger = {
        first_name: $("first-name").value,
        last_name: $("last-name").value,
        email: $("email").value,
        date_of_birth: $("date-of-birth").value
    };

    try {
        const result = await api(
            "/api/passengers/validate",
            passenger
        );

        state.passenger = result.passenger;

        await loadSeats();

    } catch (error) {
        showMessage(error.message);
    }
});


$("passenger-form").addEventListener("input", () => {
    state.passenger = null;
    state.seat = null;

    invalidatePricing();
    hideSections("seat-section", "pricing-section");
});


// Seat Selection

async function loadSeats() {
    const result = await api(
        `/api/flights/${state.flight.id}/seats`
    );

    const seatMap = $("seat-map");

    seatMap.replaceChildren();

    $("selected-seat").textContent = "No seat selected.";

    result.seats.forEach(seat => {
        const button = document.createElement("button");

        button.className = "seat";
        button.textContent = seat.seat_number;
        button.dataset.seatId = seat.id;

        if (seat.seat_price === 2500) {
            button.classList.add("premium");
        }

        button.disabled = !seat.available;

        button.addEventListener("click", async () => {
            await selectSeat(seat, button);
        });

        seatMap.appendChild(button);
    });

    $("seat-section").hidden = false;
}


async function selectSeat(seat, button) {
    clearMessage();

    state.seat = null;

    invalidatePricing();
    hideSections("pricing-section");

    document.querySelectorAll(".seat")
        .forEach(element => {
            element.classList.remove("selected");
        });

    $("selected-seat").textContent = "No seat selected.";

    try {
        const result = await api(
            "/api/seats/validate",
            {
                flight_id: state.flight.id,
                seat_id: seat.id
            }
        );

        state.seat = result.seat;

        button.classList.add("selected");

        $("selected-seat").textContent =
            `Selected seat: ${seat.seat_number} | ` +
            money(seat.seat_price);

        $("pricing-section").hidden = false;

    } catch (error) {
        showMessage(error.message);
    }
}


// Pricing

$("baggage-weight").addEventListener(
    "input",
    invalidatePricing
);


$("pricing-form").addEventListener("submit", async event => {
    event.preventDefault();

    clearMessage();
    invalidatePricing();

    const baggageWeight = Number(
        $("baggage-weight").value
    );

    try {
        const result = await api(
            "/api/pricing/calculate",
            {
                flight_id: state.flight.id,
                seat_id: state.seat.id,
                baggage_weight: baggageWeight
            }
        );

        state.pricing = result;

        renderPriceSummary(result);

        $("payment-section").hidden = false;

    } catch (error) {
        showMessage(error.message);
    }
});


function renderPriceSummary(pricing) {
    const summary = $("price-summary");

    summary.replaceChildren();

    const rows = [
        ["Flight Price", pricing.flight_price],
        ["Seat Price", pricing.seat_price],
        ["Baggage Price", pricing.baggage_price],
        ["Total Price", pricing.total_price]
    ];

    rows.forEach(([label, value], index) => {
        const row = document.createElement("div");
        row.className = "price-row";

        if (index === rows.length - 1) {
            row.classList.add("price-total");
        }

        const name = document.createElement("span");
        const price = document.createElement("span");

        name.textContent = label;
        price.textContent = money(value);

        row.append(name, price);
        summary.appendChild(row);
    });
}


// Booking & Payment

$("book-button").addEventListener("click", async () => {
    clearMessage();

    if (
        !state.flight ||
        !state.passenger ||
        !state.seat ||
        !state.pricing
    ) {
        showMessage("Complete all booking steps first.");
        return;
    }

    $("book-button").disabled = true;

    try {
        const booking = await api(
            "/api/bookings",
            {
                flight_id: state.flight.id,
                seat_id: state.seat.id,
                passenger: state.passenger,
                baggage_weight: state.pricing.baggage_weight,
                payment_result: $("payment-result").value
            }
        );

        renderConfirmation(booking);

        $("search-form").hidden = true;
        $("flight-results").replaceChildren();

        resetBookingState();

        $("confirmation-section").hidden = false;

        showMessage(
            "Booking completed successfully.",
            "success"
        );

    } catch (error) {
        showMessage(error.message);

    } finally {
        $("book-button").disabled = false;
    }
});


function renderConfirmation(booking) {
    const details = $("booking-details");

    details.replaceChildren();

    const fields = [
        ["Booking ID", booking.booking_id],
        ["Flight", state.flight.flight_number],
        ["Route",
            `${state.flight.origin} → ${state.flight.destination}`],
        ["Seat", state.seat.seat_number],
        ["Total Price", money(booking.total_price)],
        ["Status", booking.status]
    ];

    fields.forEach(([label, value]) => {
        const row = document.createElement("div");

        row.className = "price-row";

        const name = document.createElement("span");
        const content = document.createElement("span");

        name.textContent = label;
        content.textContent = value;

        row.append(name, content);
        details.appendChild(row);
    });
}


$("restart-button").addEventListener("click", () => {
    window.location.reload();
});
