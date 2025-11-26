
async function loadLogs() {
    const response = await fetch('/classify');
    const data = await response.json();
    populateTable(data);
}

async function applyFilter() {
    const category = document.getElementById('categoryFilter').value;
    const response = await fetch(`/filter?category=${category}`);
    const data = await response.json();
    populateTable(data);
}

function populateTable(data) {
    const table = document.getElementById('logTable');
    table.innerHTML = '';
    data.forEach(row => {
        const tr = document.createElement('tr');
        tr.innerHTML = `<td>${new Date().toLocaleDateString()}</td><td>${row.log_message}</td><td>${row.category}</td><td>${row.solution}</td>`;
        table.appendChild(tr);
    });
}

window.onload = loadLogs;
