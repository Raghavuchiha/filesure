const validateBtn = document.getElementById("validateBtn");
const identifiersInput = document.getElementById("identifiers");
const resultsSection = document.getElementById("resultsSection");
const resultsList = document.getElementById("resultsList");
const message = document.getElementById("message");

const detailLabels = {
    entity_type: "Entity type",
    listing_status: "Listing status",
    industry_code: "Industry code",
    state: "State",
    incorporation_year: "Incorporation year",
    company_type: "Company type",
    registration_number: "Registration number"
};

const companyLabels = {
    CompanyName: "Company name",
    CompanyStatus: "Company status",
    CompanyCategory: "Company category",
    CompanySubCategory: "Company sub-category",
    CompanyClass: "Company class",
    CompanyROCcode: "Registrar of Companies",
    AuthorizedCapital: "Authorized capital",
    PaidupCapital: "Paid-up capital",
    CompanyRegistrationdate_date: "Registration date",
    Registered_Office_Address: "Registered office",
    Listingstatus: "Listing status",
    CompanyStateCode: "Company state",
    CompanyIndustrialClassification: "Industry classification",
    nic_code: "NIC code"
};

function createElement(tag, className, text) {
    const element = document.createElement(tag);
    if (className) element.className = className;
    if (text !== undefined && text !== null) element.textContent = text;
    return element;
}

function appendDataGrid(parent, data, labels) {
    const grid = createElement("div", "detail-grid");
    Object.entries(data).forEach(([key, value]) => {
        if (value === null || value === undefined || value === "") return;
        const item = createElement("div", "detail-item");
        item.appendChild(createElement("span", "", labels[key] || key));
        item.appendChild(createElement("strong", "", String(value)));
        grid.appendChild(item);
    });
    if (grid.children.length) parent.appendChild(grid);
}

function displayResults(data) {
    document.getElementById("totalCount").textContent = data.total;
    document.getElementById("validCount").textContent = data.valid;
    document.getElementById("invalidCount").textContent = data.invalid;
    resultsList.replaceChildren();

    data.results.forEach(result => {
        const card = createElement("article", "result-card");
        const top = createElement("div", "result-top");
        top.appendChild(createElement("span", "identifier", result.original_input));
        top.appendChild(createElement(
            "span",
            `status ${result.is_valid ? "valid" : "invalid"}`,
            result.is_valid ? "Valid format" : "Invalid"
        ));
        card.appendChild(top);

        card.appendChild(createElement(
            "p",
            "result-type",
            `Identifier type: ${result.identifier_type}`
        ));

        if (result.normalized_input !== result.original_input) {
            card.appendChild(createElement(
                "p", "result-type", `Normalized: ${result.normalized_input}`
            ));
        }

        if (result.details) appendDataGrid(card, result.details, detailLabels);

        if (result.errors && result.errors.length) {
            const errorBox = createElement("div", "error-list");
            errorBox.appendChild(createElement("strong", "", "Validation errors"));
            const list = document.createElement("ul");
            result.errors.forEach(error => list.appendChild(createElement("li", "", error)));
            errorBox.appendChild(list);
            card.appendChild(errorBox);
        }

        if (result.identifier_type === "CIN" && result.is_valid) {
            if (result.company_data) {
                const companyBox = createElement("section", "company-box");
                companyBox.appendChild(createElement("h3", "", "Company record (data.gov.in)"));
                appendDataGrid(companyBox, result.company_data, companyLabels);
                card.appendChild(companyBox);
            } else {
                const note = result.company_lookup_status === "unavailable"
                    ? "Company lookup is temporarily unavailable."
                    : "No matching company record was returned by the dataset.";
                card.appendChild(createElement("p", "lookup-note", note));
            }
        }

        resultsList.appendChild(card);
    });

    resultsSection.classList.remove("hidden");
}

validateBtn.addEventListener("click", async () => {
    const identifiers = identifiersInput.value.split(/\r?\n/)
        .filter(identifier => identifier.trim() !== "");

    message.textContent = "";

    if (identifiers.length === 0) {
        resultsSection.classList.add("hidden");
        message.textContent = "Please enter at least one identifier.";
        return;
    }

    if (identifiers.length > 500) {
        resultsSection.classList.add("hidden");
        message.textContent = "Maximum 500 identifiers allowed per request.";
        return;
    }

    validateBtn.disabled = true;
    document.getElementById("buttonText").textContent = "Validating...";
    document.getElementById("loader").classList.remove("hidden");

    try {
        const response = await fetch("/api/validate", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ identifiers })
        });
        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.detail || "Validation request failed.");
        }

        displayResults(data);
    } catch (error) {
        resultsSection.classList.add("hidden");
        message.textContent = error.message || "Unable to connect to the server.";
    } finally {
        validateBtn.disabled = false;
        document.getElementById("buttonText").textContent = "Validate Identifiers";
        document.getElementById("loader").classList.add("hidden");
    }
});
