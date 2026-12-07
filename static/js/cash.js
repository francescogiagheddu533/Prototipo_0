function updateStatus(orderId, newState) {
    // Inviamo la richiesta POST in background a Flask
    fetch(`/changeOrderState/${orderId}/${newState}`, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        }
    })
    .then(response => response.json())
    .then(data => {
        if (data.status === 'success') {
            // Se Flask risponde "success", cambiamo il testo del bottone all'istante
            document.getElementById(`${orderId}`).innerText = data.newState;
            document.getElementById(`${orderId}`).classList.remove("btn-warning")
            document.getElementById(`${orderId}`).classList.add("btn-success")
        } else {
            alert("Errore durante l'aggiornamento dello stato");
        }
    })
    .catch(error => console.error('Errore:', error));
    } 
