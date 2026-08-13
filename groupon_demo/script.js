const deals = [
    {
        id: 1,
        title: "Spa day for two",
        description: "Relaxing spa treatment with massage, facial, and refreshments.",
        price: "$59",
        original: "$120",
        sold: 84,
    },
    {
        id: 2,
        title: "Dinner for four",
        description: "Enjoy a multi-course meal at a local restaurant.",
        price: "$39",
        original: "$90",
        sold: 120,
    },
    {
        id: 3,
        title: "Yoga and wellness class",
        description: "One-month unlimited yoga classes plus wellness goodies.",
        price: "$29",
        original: "$70",
        sold: 56,
    },
];

const dealsContainer = document.getElementById("deals");
const loadButton = document.getElementById("loadDeals");
const clearButton = document.getElementById("clearDeals");

function createDealCard(deal) {
    const card = document.createElement("div");
    card.className = "deal-card";

    const title = document.createElement("h2");
    title.textContent = deal.title;

    const description = document.createElement("p");
    description.textContent = deal.description;

    const price = document.createElement("p");
    price.className = "price";
    price.textContent = `${deal.price} (was ${deal.original})`;

    const sold = document.createElement("p");
    sold.textContent = `${deal.sold} bought`;

    const button = document.createElement("button");
    button.textContent = "View Deal";
    button.addEventListener("click", () => {
        window.alert(`Deal clicked: ${deal.title}`);
    });

    card.append(title, description, price, sold, button);
    return card;
}

function loadDeals() {
    dealsContainer.innerHTML = "";
    deals.forEach((deal) => {
        const card = createDealCard(deal);
        dealsContainer.appendChild(card);
    });
}

function clearDeals() {
    dealsContainer.innerHTML = "";
}

loadButton.addEventListener("click", loadDeals);
clearButton.addEventListener("click", clearDeals);
