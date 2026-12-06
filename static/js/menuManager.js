      let productId;
      let productName;
      let productPrice;
      let productAvaible;
      let productId_;
      // creazione di un event listener per i pulsanti modifica per passare i dati del prodotto al form
      document.querySelectorAll(".btn-modify").forEach(btn => {
            btn.addEventListener("click", () => {
                productId = btn.dataset.id;
                productName = btn.dataset.name;
                productPrice = btn.dataset.price;
                productAvaible = btn.dataset.avaible;
                document.getElementById("id_Product").innerText = productId;
                document.getElementById("name_Product").innerText = productName;
                document.getElementById("price_Product").innerText = productPrice;
                document.getElementById("avaible_Product").innerText = productAvaible;
            });
        });

      document.querySelectorAll(".btn-delate").forEach(btn => {
            btn.addEventListener("click", () => {
                productId = btn.dataset.id;
                fetch(`/delateProduct/${productId}`, {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json'
                    }
                    })
                    .then(response => response.json())
                    .then(data => {
                        if (data.status === 'success') {
                            alert("Prodotto eliminato")
                        } else {
                            alert(data.message);
                        }
                    })
                    });
            });

      function saveProductChanges() {
        const radioAvaible = document.querySelector("input[name='avaibleRadio']:checked");
        const avaible = radioAvaible.value;
        const name = document.getElementById("name").value;
        const price = parseFloat(document.getElementById("price").value);
        const id = productId;

        if (name.trim().length < 1) {
          document.getElementById("errorText").innerHTML = "<div class='alert alert-danger' role='alert'> Nuovo nome mancante</div>";
          return;
        }

        else if (price < 0.1 || isNaN(price)) {
          document.getElementById("errorText").innerHTML = "<div class='alert alert-danger' role='alert'> Inserire un prezzo valido</div>";
          return;
        }

        else{
          document.getElementById("errorText").innerHTML = "<div class='alert alert-success' role='alert'> Salvatagio modifiche in corso</div>";
          fetch(`/saveProductChanges/${id}/${name}/${price}/${avaible}`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            }
          })
          .then(response => response.json())
          .then(data => {
              if (data.status === 'success') {
                  document.getElementById("errorText").innerHTML = "<div class='alert alert-success' role='alert'> Modifiche salvate </div>";
              } else {
                  alert(data.message);
              }
          })
          .catch(error => console.error('Errore:', error));
          } 
        }
      function newProduct() {
        const radioAvaible = document.querySelector("input[name='new_avaibleRadio']:checked");
        const avaible = radioAvaible.value;
        const name = document.getElementById("new_name").value;
        const price = parseFloat(document.getElementById("new_price").value);
        const id = productId;

        if (name.trim().length < 1) {
          document.getElementById("newerrorText").innerHTML = "<div class='alert alert-danger' role='alert'> Nuovo nome mancante</div>";
          return;
        }

        else if (price < 0.1 || isNaN(price)) {
          document.getElementById("newerrorText").innerHTML = "<div class='alert alert-danger' role='alert'> Inserire un prezzo valido</div>";
          return;
        }

        else{
          document.getElementById("newerrorText").innerHTML = "<div class='alert alert-success' role='alert'> Salvatagio modifiche in corso</div>";
          fetch(`/newProduct/${name}/${price}/${avaible}`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            }
          })
          .then(response => response.json())
          .then(data => {
              if (data.status === 'success') {
                  document.getElementById("newerrorText").innerHTML = "<div class='alert alert-success' role='alert'> Modifiche salvate </div>";
              } else {
                  alert(data.message);
              }
          })
          .catch(error => console.error('Errore:', error));
        } 
      }