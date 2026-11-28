
(() => {
    const el = (id) => document.getElementById(id);

    let activeBoardingPass = null;

    async function requestAPI(url, method = "GET", data = null) {
        const options = { method };

        if (data !== null) {
            options.headers = {
                "Content-Type": "application/json"
            };

            options.body = JSON.stringify(data);
        }

        const response = await fetch(url, options);
        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.error || "Request failed.");
        }

        return result;
    }

    function showStatus(id, message, success = true) {
        const element = el(id);

        element.textContent = message;

        element.className = success
            ? "operation-success"
            : "operation-error";
    }

    // Simulation Clock

    async function loadClock() {
        const result = await requestAPI(
            "/api/simulation/time"
        );

        el("simulation-section").hidden = !result.enabled;

        if (!result.enabled) return;

        el("simulation-time").value =
            new Date(result.current_time)
                .toISOString()
                .slice(0, 19);

        showStatus(
            "clock-status",
            `${result.simulated ? "Simulated" : "Real"} UTC time: ` +
            result.current_time
        );
    }

    el("simulation-form").addEventListener(
        "submit",
        async (event) => {
            event.preventDefault();

            try {
                await requestAPI(
                    "/api/simulation/time",
                    "POST",
                    {
                        time: el("simulation-time").value + "Z"
                    }
                );

                await loadClock();

            } catch (error) {
                showStatus(
                    "clock-status", error.message, false
                );
            }
        }
    );

    el("reset-clock").addEventListener("click", async () => {
        try {
            await requestAPI(
                "/api/simulation/time", "DELETE"
            );

            await loadClock();

        } catch (error) {
            showStatus(
                "clock-status", error.message, false
            );
        }
    });

    // Digital Boarding Pass

    function createField(label, value) {
        const field = document.createElement("div");
        field.className = "pass-field";

        const title = document.createElement("small");
        title.textContent = label;

        const content = document.createElement("strong");
        content.textContent = value;

        field.append(title, content);

        return field;
    }

    function renderBoardingPass(pass) {
        activeBoardingPass = pass;

        const container = el("boarding-pass-details");
        container.replaceChildren();

        const route = document.createElement("div");
        route.className = "boarding-pass-route";

        route.textContent =
            `${pass.origin} → ${pass.destination}`;

        const passenger = document.createElement("h3");

        passenger.textContent =
            `${pass.first_name} ${pass.last_name}`.toUpperCase();

        const grid = document.createElement("div");
        grid.className = "boarding-pass-grid";

        const fields = [
            ["Flight", pass.flight_number],
            ["Seat", pass.seat_number],
            ["Booking ID", pass.booking_id],
            ["Departure (UTC)", pass.departure_time],
            ["Status", pass.status.replaceAll("_", " ")]
        ];

        fields.forEach(([label, value]) => {
            grid.appendChild(createField(label, value));
        });

        const token = document.createElement("div");
        token.className = "pass-token";
        token.textContent = pass.boarding_token;

        container.append(route, passenger, grid, token);

        el("boarding-pass-section").hidden = false;

        el("boarding-flight-id").value = pass.flight_id;
        el("boarding-token").value = pass.boarding_token;
    }

    async function retrieveBoardingPass(bookingId) {
        const pass = await requestAPI(
            `/api/bookings/${bookingId}/boarding-pass`
        );

        renderBoardingPass(pass);
    }

    function clearBoardingPass() {
        activeBoardingPass = null;
        el("boarding-pass-section").hidden = true;
        el("boarding-pass-details").replaceChildren();
        el("boarding-flight-id").value = "";
        el("boarding-token").value = "";
    }

    // Online Check-in

    el("checkin-form").addEventListener(
        "submit",
        async (event) => {
            event.preventDefault();

            const bookingId = Number(
                el("checkin-booking-id").value
            );

            clearBoardingPass();

            try {
                await requestAPI(
                    "/api/checkins",
                    "POST",
                    { booking_id: bookingId }
                );

                await retrieveBoardingPass(bookingId);

                showStatus(
                    "checkin-message",
                    "Check-in completed successfully."
                );

            } catch (error) {
                showStatus(
                    "checkin-message", error.message, false
                );
            }
        }
    );

    el("retrieve-pass").addEventListener(
        "click",
        async () => {
            const bookingId = Number(
                el("checkin-booking-id").value
            );

            clearBoardingPass();

            try {
                await retrieveBoardingPass(bookingId);

                showStatus(
                    "checkin-message",
                    "Boarding pass retrieved."
                );

            } catch (error) {
                showStatus(
                    "checkin-message", error.message, false
                );
            }
        }
    );

    // Gate Agent

    el("boarding-form").addEventListener(
        "submit",
        async (event) => {
            event.preventDefault();

            const flightId = Number(
                el("boarding-flight-id").value
            );

            const token = el("boarding-token").value.trim();

            try {
                const result = await requestAPI(
                    "/api/boarding",
                    "POST",
                    {
                        flight_id: flightId,
                        boarding_token: token
                    }
                );

                showStatus(
                    "boarding-message",
                    `Passenger boarded successfully. ` +
                    `Flight: ${result.flight_number}, ` +
                    `Seat: ${result.seat_number}`
                );

                if (
                    activeBoardingPass &&
                    activeBoardingPass.booking_id === result.booking_id
                ) {
                    renderBoardingPass({
                        ...activeBoardingPass,
                        status: result.status,
                        boarded_at: result.boarded_at
                    });
                }

            } catch (error) {
                showStatus(
                    "boarding-message", error.message, false
                );
            }
        }
    );

    loadClock().catch(console.error);
})();
