function save_data() {
    let name = document.getElementById("name").value;
    let lastName = document.getElementById("lastName").value;

    fetch('http://127.0.0.1:8000/students', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({
            first_name: name,
            last_name: lastName
        })
    })
    .then(response => {
        if (response.ok) {
            return response.json();
        }
        throw new Error('Ошибка сохранения');
    })
    .then(data => {
        alert('Студент сохранён с ID: ' + data.id);
        document.getElementById("name").value = '';
        document.getElementById("lastName").value = '';
    })
    .catch(error => {
        alert('Ошибка: ' + error.message);
    });
}

btn = document.getElementById("btn")

btn.addEventListener("click", save_data)