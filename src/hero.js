
(function () {

    const svg = document.getElementById("ecomEcosystem");

    if (!svg || svg.dataset.initialized) return;

    svg.dataset.initialized = "true";

    const namespace = "http://www.w3.org/2000/svg";

    const connections =
        svg.querySelector("#ecomConnections");

    const nodes =
        svg.querySelector("#ecomServiceNodes");

    const centerX = 280;
    const centerY = 280;
    const radius = 180;

    /* SERVICE ICONS */

    const services = [

        {
            label: "Development",
            icon: `
                M-15 -12 H15 V9 H-15 Z
                M-8 15 H8
                M0 9 V15
                M-5 -7 L-11 -2 L-5 3
                M5 -7 L11 -2 L5 3
            `
        },

        {
            label: "Creative & AI",
            icon: `
                M-14 -12 H14 V12 H-14 Z
                M-14 7 L-5 -2 L2 5
                L8 -2 L14 4
                M3 -6
                A3 3 0 1 0 9 -6
                A3 3 0 1 0 3 -6
            `
        },

        {
            label: "Marketing",
            icon: `
                M-15 -5 H2
                L14 -13 V13
                L2 5 H-15 Z
                M-9 5 L-5 15 H2 L-1 5
            `
        },

        {
            label: "Analytics",
            icon: `
                M-15 14 V-14
                M-15 14 H15
                M-8 8 V1
                M0 8 V-5
                M8 8 V-12
                M-9 -5 L0 -10 L8 -15
            `
        },

        {
            label: "SEO",
            icon: `
                M-4 -15
                A11 11 0 1 0 -4 7
                A11 11 0 1 0 -4 -15
                M4 4 L14 14
                M-10 0 L-6 -4 L-3 -1 L2 -7
                M-1 -7 H2 V-4
            `
        },

        {
            label: "Operations",
            icon: `
                M0 -16
                L16 -8 V8
                L0 16 L-16 8 V-8 Z
                M-16 -8 L0 0 L16 -8
                M0 0 V16
            `
        }

    ];

    /* SVG ELEMENT GENERATOR */

    function createSVG(tag, attributes, parent) {

        const element =
            document.createElementNS(namespace, tag);

        Object.entries(attributes).forEach(
            ([key, value]) => {
                element.setAttribute(key, value);
            }
        );

        if (parent) {
            parent.appendChild(element);
        }

        return element;
    }

    /* GENERATE SERVICE ECOSYSTEM */

    services.forEach((service, index) => {

        const angle =
            -Math.PI / 2 +
            index * (2 * Math.PI / services.length);

        const x =
            centerX + radius * Math.cos(angle);

        const y =
            centerY + radius * Math.sin(angle);

        /* CONNECTING LINE */

        createSVG("line", {
            x1: centerX,
            y1: centerY,
            x2: x,
            y2: y,
            class: "ecom-connection"
        }, connections);

        /* ANIMATED DATA PARTICLES */

        for (let p = 0; p < 2; p++) {

            const particle = createSVG("circle", {
                r: p === 0 ? 3.5 : 2.5,
                fill: p === 0 ? "#93c5fd" : "#38bdf8",
                class: "ecom-particle",
                opacity: 0 /* hidden until its motion starts, so it never sits at the SVG's top-left corner */
            }, connections);

            createSVG("set", {
                attributeName: "opacity",
                to: 1,
                begin: `${index * 0.35 + p * 1.5}s`
            }, particle);

            const motionPath = p === 0
                ? `M${x} ${y} L${centerX} ${centerY}`
                : `M${centerX} ${centerY} L${x} ${y}`;

            createSVG("animateMotion", {
                path: motionPath,
                dur: "3s",
                begin: `${index * 0.35 + p * 1.5}s`,
                repeatCount: "indefinite"
            }, particle);

        }

        /* SERVICE POSITION */

        const positionGroup = createSVG("g", {
            transform: `translate(${x} ${y})`
        }, nodes);

        /* FLOATING SERVICE CARD */

        const floatingGroup = createSVG("g", {
            class: "ecom-node",
            style: `animation-delay: -${index * 0.5}s`
        }, positionGroup);

        /* CARD BACKGROUND */

        createSVG("rect", {
            x: -38,
            y: -38,
            width: 76,
            height: 76,
            rx: 19,
            class: "ecom-node-card"
        }, floatingGroup);

        /* SERVICE ICON */

        createSVG("path", {
            d: service.icon,
            class: "ecom-node-icon"
        }, floatingGroup);

        /* SERVICE LABEL */

        const label = createSVG("text", {
            x: 0,
            y: 57,
            class: "ecom-node-label"
        }, floatingGroup);

        label.textContent = service.label;

    });

    /* REDUCED MOTION SUPPORT */

    const motionPreference = window.matchMedia(
        "(prefers-reduced-motion: reduce)"
    );

    function updateMotionPreference() {

        if (motionPreference.matches) {
            if (svg.pauseAnimations) {
                svg.pauseAnimations();
            }
        } else {
            if (svg.unpauseAnimations) {
                svg.unpauseAnimations();
            }
        }

    }

    updateMotionPreference();

    if (motionPreference.addEventListener) {
        motionPreference.addEventListener(
            "change",
            updateMotionPreference
        );
    }

})();
