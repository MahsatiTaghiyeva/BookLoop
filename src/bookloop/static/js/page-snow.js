(() => {
    function startSnow() {
        const old = document.getElementById("page-snow-layer");
        if (old) old.remove();

        const layer = document.createElement("div");
        layer.id = "page-snow-layer";

        Object.assign(layer.style, {
            position: "fixed",
            inset: "0",
            pointerEvents: "none",
            overflow: "hidden",
            zIndex: "99999"
        });

        document.body.appendChild(layer);

        const count = window.innerWidth < 768 ? 42 : 76;

        for (let i = 0; i < count; i++) {
            const flake = document.createElement("span");

            flake.textContent = "❄";

            Object.assign(flake.style, {
                position: "absolute",
                top: "-35px",
                left: Math.random() * 100 + "%",
                fontSize: (12 + Math.random() * 20) + "px",
                color: "white",
                textShadow: "0 0 5px #8ac7ef, 0 0 10px #ffffff",
                opacity: "0",
                pointerEvents: "none"
            });

            layer.appendChild(flake);

            flake.animate([
                {
                    transform: "translate(0, -20px) rotate(0deg)",
                    opacity: 0
                },
                {
                    opacity: 1,
                    offset: 0.1
                },
                {
                    transform: `translate(${Math.random() * 120 - 60}px, ${window.innerHeight + 50}px) rotate(360deg)`,
                    opacity: 0.4
                }
            ], {
                duration: 1500 + Math.random() * 1500,
                delay: Math.random() * 700,
                easing: "linear",
                fill: "forwards"
            });
        }

        setTimeout(() => layer.remove(), 4500);
    }

    if (document.readyState === "loading") {
        document.addEventListener("DOMContentLoaded", startSnow);
    } else {
        startSnow();
    }

    window.addEventListener("pageshow", event => {
        if (event.persisted) startSnow();
    });
})();
