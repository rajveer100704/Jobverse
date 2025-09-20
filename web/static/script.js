const ws = new WebSocket('ws://127.0.0.1:8000/ws');

ws.onmessage = function(event) {
    const jobs = JSON.parse(event.data);
    const tbody = document.querySelector('tbody');
    tbody.innerHTML = '';
    jobs.forEach(job => {
        tbody.innerHTML += <tr>
            <td></td>
            <td></td>
            <td></td>
            <td></td>
            <td></td>
        </tr>;
    });
};
