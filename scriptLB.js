window.onload = function() {
    fetch("https://jadenvandenberg.github.io/host/data.json")
    .then((res) => {
        if (!res.ok) {
            throw new Error
                (`HTTP error! Status: ${res.status}`);
        }
        return res.json();
    })
    .then((data) =>
        editHTML(data)
    )
    .catch((error) =>
        console.error("Unable to fetch data:", error)
    );
}

function editHTML(data) {
    const listOverview = document.getElementById('bossLB');
    listOverview.innerHTML = "";

    data = Object.entries(data)
    data.sort(function (a, b) {
        return a[1].vpg > b[1].vpg;
    });

    for (let i = 0; i < data.length; i++) {
        const li = document.createElement('div');
        li.classList.add("todo-item");
        let listName = data[i][0];
        let listVal = data[i][1].vpg.toFixed(2)
        li.innerHTML = `<div class='left'>${listName}</div><div class='right'>${listVal}</div>`;
        listOverview.appendChild(li);
    }
}