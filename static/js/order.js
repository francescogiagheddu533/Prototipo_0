let carrello = {}; // variablie carrello, tipo: oggetto
// implementazione di un EventListener per ogni bottone con classe btn-add, gestione unica di tutti i pulsanti
// per aumentare la quantità di un prodotto
document.querySelectorAll(".btn-add").forEach(btn => {
    btn.addEventListener("click", () => {
        let productId = btn.dataset.id;
        console.log(productId)
        if(carrello[productId])
        {
            carrello[productId].quantità++;
        }
        else
        {
            carrello[productId] = { quantità: 0 }
            carrello[productId].quantità++;
        }
        console.log(carrello)
    });
    
});

// implementazione di un EventListener per ogni bottone con classe btn-minus, gestione unica di tutti i pulsanti
// per ridurre la quantità di un prodotto
document.querySelectorAll(".btn-minus").forEach(btn =>{
    btn.addEventListener("click", () => {
        let productId = btn.dataset.id;

        if(carrello[productId]){
            carrello[productId].quantità--;
            if(carrello[productId].quantità < 1){
                delete carrello[productId];
            }
        }
        console.log(carrello)
    })
})

document.getElementById("confirm-order").addEventListener("click", () => {
    // trasformazione da oggetto a lista della variaile carrello
    let items = [];
    for(let id in carrello){
        items.push( {product_id: id, quantity: carrello[id].quantità} );
    }
    // invio tramite POST al backend

    const deliveryTimeInput = document.getElementById("time");
    const deliveryTime = deliveryTimeInput.value
    
    fetch("/order", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ items: items , deliveryTime: deliveryTime}) // invio lista in formato json
        })
    .then(response => response.json())
    .then(data => {
        if(data.error == 'itemsError'){
            alert(data.message)
        }
        else if (data.error == 'notTimeError'){
            alert(data.message)
        }
        else if (data.error == 'timeError'){
            alert(data.message)
        }
        else{
            carrello = {}; // svuoto il carrello dopo la conferma
        }
    });
});
