document.addEventListener("DOMContentLoaded", () => {
    const quoteText = document.getElementById("quote-text");
    const newQuoteBtn = document.getElementById("new-quote-btn");
    const spinner = document.getElementById("spinner");

    newQuoteBtn.addEventListener("click", async () => {
        spinner.classList.remove("d-none");
        quoteText.classList.add("d-none");

        try {
            const res = await fetch("/api/quote");
            const data = await res.json();

            quoteText.innerHTML = `<p class="mb-0">${data.quote}</p>`;
        } catch (err) {
            quoteText.innerHTML = `<p class="text-danger">Failed to load quote. Try again.</p>`;
        } finally {
            spinner.classList.add("d-none");
            quoteText.classList.remove("d-none");
        }
    });
});
