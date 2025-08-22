// Updated boss tracker script with sort modes and progress bars
let gamesInfo = {
    "ELDEN RING": 165,
    "ELDEN RING: Nightreign": 83,
    "The Binding of Isaac: Rebirth": 125,
    "The Binding of Isaac": 58,
    "Paper Mario": 57,
    "Hollow Knight": 54,
    "Cuphead": 41,
    "Pixel Gun 3D": 36,
    "Hollow Knight (Radiant)": 35,
    "Mario and Luigi: Bowser's Inside Story": 32,
    "Super Mario RPG": 32,
    "Undertale": 30,
    "Tails of Iron": 30,
    "Lone Fungus": 29,
    "Mario and Luigi: Superstar Saga": 28,
    "Paper Mario: The Thousand-Year Door": 28,
    "Tails of Iron 2: Whiskers of Winter": 27,
    "Kirby 64: The Crystal Shards": 25,
    "A Robot Named Fight": 23,
    "Luigi's Mansion": 23,
    "Kirby's Return to Dream Land": 22,
    "Metroid Prime 3: Corruption": 21,
    "Shovel Knight: Showdown": 20,
    "Super Mario Sunshine": 20,
    "Risk of Rain 2": 19,
    "Terraria": 19,
    "Titan Souls": 19,
    "Shovel Knight: Shovel of Hope": 19,
    "New Super Mario Bros DS": 19,
    "DELTARUNE ": 19,
    "GRIME": 17,
    "Haiku, the Robot": 17,
    "Metroid Prime 2: Echos": 17,
    "Voidwrought": 16,
    "Shadow of the Colossus": 16,
    "Kirby's Epic Yarn": 15,
    "Risk of Rain": 15,
    "Risk of Rain Returns": 15,
    "Metroid Prime": 15,
    "LEGO Indiana Jones": 14,
    "Metroid Fusion": 14,
    "Pokemon FireRed/LeafGreen": 13,
    "Iron Diamond": 13,
    "Blasphemous": 11,
    "Super Metroid": 11,
    "Unworthy": 10,
    "Super Mario 64": 10,
    "Super Mario World": 10,
    "Destinesia": 10,
    "DOOM 3: BFG Edition": 10,
    "Axiom Verge": 9,
    "Depths of Sanity": 8,
    "Thymesia": 8,
    "Donkey Kong Country Returns": 8,
    "Guacamelee! 2": 7,
    "Donkey Kong 64": 7,
    "Xeodrifter": 7,
    "Super Fancy Pants Adventure": 7,
    "Pac-Man World": 6,
    "Bloody Hell": 6,
    "Shovel Knight: Dig": 6,
    "Killing Floor 2": 5,
    "Unturned": 5,
    "Dan the Man": 5,
    "Super Meat Boy": 5,
    "Clunky Hero": 4,
    "Ori and the Blind Forest": 3,
    "SUPERHOT: Mind Control - Delete": 3,
    "Steamworld Dig 2": 3,
    "Fancy Pants Mobile": 3,
    "Minecraft": 3,
    "Bad Monday Simulator": 1,
    "Raft": 1
};

let options = {
    hideUnstarted: false,
    hideCompleted: true
};

let lists = JSON.parse(localStorage.getItem('lists')) || { "Default": [] };
let currentList = Object.keys(lists)[0];
let sortMode = 'remaining';

function saveLists() {
    localStorage.setItem('lists', JSON.stringify(lists));
}

function toggleSortMode() {
    const modes = ['remaining', 'percent', 'alpha'];
    const index = modes.indexOf(sortMode);
    sortMode = modes[(index + 1) % modes.length];
    renderLists();
    renderTodos();
    renderListOverview();
    renderStats();
}

function renderListOverview() {
    let sortedLists = Object.entries(lists).filter(([name]) => gamesInfo[name]);
    if (sortMode === 'remaining') {
        sortedLists.sort((a, b) => b[1].length - a[1].length);
    } else if (sortMode === 'percent') {
        sortedLists.sort((a, b) => a[1].length / gamesInfo[a[0]] - b[1].length / gamesInfo[b[0]]);
    } else {
        sortedLists.sort((a, b) => a[0].localeCompare(b[0]));
    }

    let total = sortedLists.reduce((sum, [name, todos]) => sum + todos.length, 0);
    const listOverview = document.getElementById('list-overview');
    listOverview.innerHTML = `<div class="todo-item"><div class="left">Game</div><div class="right" id="todo-title">Bosses Remaining (${total} total)</div></div>`;

    sortedLists.forEach(([listName, todos]) => {
        if (!(options.hideUnstarted && todos.length === 0) &&
            !(options.hideCompleted && todos.length === gamesInfo[listName])) {

            let percent = (100 - (todos.length * 100 / gamesInfo[listName])).toFixed(2);

            const li = document.createElement('div');
            li.classList.add("todo-item");
            li.style.display = 'flex';
            li.style.flexDirection = 'column';
            li.style.marginBottom = '8px';

            const label = document.createElement('div');
            label.style.display = 'flex';
            label.style.justifyContent = 'space-between';
            label.innerHTML = `<div>${listName}</div><div>${todos.length} (${percent}%)</div>`;

            const bar = document.createElement('div');
            bar.style.height = '8px';
            bar.style.background = '#ccc';
            bar.style.marginTop = '4px';
            bar.style.width = '100%';

            const fill = document.createElement('div');
            fill.style.height = '100%';
            fill.style.width = `${percent}%`;
            fill.style.background = '#4caf50';

            bar.appendChild(fill);
            li.appendChild(label);
            li.appendChild(bar);
            listOverview.appendChild(li);
        }
    });

    document.getElementById("todo-title").addEventListener("click", toggleSortMode);
}

function renderStats() {
    const statsContainer = document.getElementById('stats-panel');
    if (!statsContainer) return;

    let totalGames = Object.keys(lists).length;
    let totalBosses = 0;
    let totalCompleted = 0;

    for (let game in lists) {
        let completed = lists[game].length;
        let max = gamesInfo[game] || 0;
        totalBosses += max;
        totalCompleted += completed;
    }

    let percent = ((totalCompleted / totalBosses) * 100).toFixed(2);

    statsContainer.innerHTML = `<div style="margin-top:10px;padding:8px;border:1px solid #aaa;">
        <strong>Stats</strong><br>
        Games Tracked: ${totalGames}<br>
        Bosses Defeated: ${totalCompleted} / ${totalBosses} (${percent}%)<br>
        <button onclick="exportData()">Export Progress</button>
    </div>`;
}

function exportData() {
    const dataStr = JSON.stringify(lists, null, 2);
    const blob = new Blob([dataStr], { type: "application/json" });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = 'boss_tracker_backup.json';
    a.click();
    URL.revokeObjectURL(url);
}

function renderLists() {
    const listSelector = document.getElementById('list-selector');
    listSelector.innerHTML = '';
    const allLists = ["All", ...Object.keys(lists).sort((a, b) => a.localeCompare(b))];
    allLists.forEach(listName => {
        const option = document.createElement('option');
        option.value = listName;
        option.textContent = listName;
        if (listName === currentList) {
            option.selected = true;
        }
        listSelector.appendChild(option);
    });
}

function renderTodos(filter = '') {
    const todoList = document.getElementById('todo-list');
    todoList.innerHTML = '';
    let allTodos = [];

    if (currentList === "All") {
        for (let [game, tasks] of Object.entries(lists)) {
            tasks.forEach(task => allTodos.push({ task, game }));
        }
    } else {
        (lists[currentList] || []).forEach(task => allTodos.push({ task, game: currentList }));
    }

    allTodos.sort((a, b) => a.task.localeCompare(b.task));

    allTodos.forEach(({ task, game }) => {
        if (task.toLowerCase().includes(filter.toLowerCase())) {
            const li = document.createElement('li');
            li.className = 'todo-item';
            li.style.display = 'flex';
            li.style.justifyContent = 'space-between';
            li.style.alignItems = 'center';

            const span = document.createElement('span');
            span.textContent = task;
            span.style.flexGrow = '1';
            span.style.textAlign = 'left';
            li.appendChild(span);

            if (currentList === "All") {
                const gameSpan = document.createElement('span');
                gameSpan.textContent = game;
                gameSpan.style.fontSize = '0.9em';
                gameSpan.style.color = '#888';
                gameSpan.style.marginLeft = '1rem';
                gameSpan.style.whiteSpace = 'nowrap';
                li.appendChild(gameSpan);
            } else {
                const deleteButton = document.createElement('button');
                deleteButton.className = 'delete_button';
                deleteButton.textContent = 'Delete';
                deleteButton.style.marginLeft = '1rem';
                deleteButton.onclick = () => {
                    const confirmDelete = confirm(`Are you sure you want to delete "${task}"?`);
                    if (confirmDelete) {
                        lists[currentList] = lists[currentList].filter(t => t !== task);
                        saveLists();
                        renderTodos(filter);
                        renderListOverview();
                        renderStats();
                    }
                };
                li.appendChild(deleteButton);
            }
            todoList.appendChild(li);
        }
    });
}

window.onload = function () {
    const todoInput = document.getElementById('todo-input');
    const addTodoButton = document.getElementById('add-todo');
    const addListButton = document.getElementById('add-list');
    const deleteListButton = document.getElementById('delete-list');
    const searchInput = document.getElementById('search-input');
    const listSelector = document.getElementById('list-selector');

    addTodoButton.addEventListener('click', addTodo);
    todoInput.addEventListener('keypress', (event) => {
        if (event.key === 'Enter') addTodo();
    });

    function addTodo() {
        const newTodo = todoInput.value.trim();
        if (!newTodo) return;
        if (!lists[currentList].includes(newTodo)) {
            lists[currentList].push(newTodo);
            saveLists();
            renderTodos();
            renderListOverview();
            renderStats();
            todoInput.value = '';
        } else {
            alert('This task already exists in the current list.');
        }
    }

    addListButton.addEventListener('click', () => {
        const newListName = prompt('Enter a name for the new list:');
        if (newListName && !lists[newListName]) {
            lists[newListName] = [];
            currentList = newListName;
            saveLists();
            renderLists();
            renderTodos();
            renderListOverview();
            renderStats();
        } else if (lists[newListName]) {
            alert('A list with this name already exists.');
        }
    });

    deleteListButton.addEventListener('click', () => {
        if (currentList === "All") {
            alert('"All" is a virtual list and cannot be deleted.');
            return;
        }
        if (Object.keys(lists).length === 1) {
            alert('Cannot delete the only remaining list.');
            return;
        }
        if (confirm(`Are you sure you want to delete the list "${currentList}"?`)) {
            delete lists[currentList];
            currentList = Object.keys(lists)[0];
            saveLists();
            renderLists();
            renderTodos();
            renderListOverview();
            renderStats();
        }
    });

    listSelector.addEventListener('change', () => {
        currentList = listSelector.value;
        renderTodos();
        renderListOverview();
        renderStats();
    });

    searchInput.addEventListener('input', (event) => {
        renderTodos(event.target.value);
        renderListOverview();
        renderStats();
    });

    // Random Game Picker
    const randomGameButton = document.getElementById('random-game-picker');
    const randomGameResult = document.getElementById('random-game-result');

    randomGameButton.addEventListener('click', () => {
        const gameNames = Object.keys(lists).filter(name => name !== "All");
        if (gameNames.length === 0) {
            randomGameResult.textContent = "No games available to pick from.";
            return;
        }
        const randomIndex = Math.floor(Math.random() * gameNames.length);
        const randomGame = gameNames[randomIndex];
        randomGameResult.textContent = `Random game picked: ${randomGame}`;
    });


    renderLists();
    renderTodos();
    renderListOverview();
    renderStats();
};
