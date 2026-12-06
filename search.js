
async function searchPages(query) {
    const response = await fetch("./output/search-index.json");

    if (!response.ok) {
        throw new Error("Could not load search-index.json");
    }

    const pages = await response.json();

    query = query.trim().toLowerCase();

    if (!query) return [];

    return pages.filter(page =>
        page.title.toLowerCase().includes(query) ||
        page.content.toLowerCase().includes(query)
    );
}

document.addEventListener("DOMContentLoaded", () => {
    const input = document.getElementById("search");
    const results = document.getElementById("results");

    input.addEventListener("input", async () => {
        try {
            const matches = await searchPages(input.value);

            results.replaceChildren();

            for (const page of matches) {
                const link = document.createElement("a");
                link.href = page.url;
                link.textContent = page.title;

                const paragraph = document.createElement("p");
                paragraph.appendChild(link);
                results.appendChild(paragraph);
            }
        } catch (error) {
            console.error("Search error:", error);
            results.textContent = "Search failed. Check the browser console.";
        }
    });
});
