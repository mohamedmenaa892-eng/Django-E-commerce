// CRUD CART (AJAX)
document.addEventListener('click',function(e){
    let btn = e.target.closest('[data-action]')
    if (!btn) return;
    let action = btn.dataset.action
    let id = btn.dataset.id
    let url = btn.dataset.url
    
    no_reload(url,function(data){
        if (action === 'add-to-cart'){
            document.getElementById('cart-count').innerText = data.cart_count;
        }
        
        if (action === 'decrease' || action === 'increase'){
            document.getElementById(`qnt-${id}`).innerText = data.cartitem_quantity;
            document.getElementById(`cartitem_price-${id}`).innerText = data.cartitem_price;
            document.getElementById(`cart_price`).innerText = data.cart_price;
        }
        
        if (action === 'remove'){
            document.getElementById(`row-${id}`).remove();
            document.getElementById(`cart_price`).innerText = data.cart_price;
        }
    });
});


// FUNCTION ( FETCH => RESPONSE => VIEW => RESPONSE => FETCH)
function no_reload(url,data_){
    fetch(url, {
        method : "POST",
        headers : {
            "X-CSRFToken" : getCookie("csrftoken")
        }
    })
    .then(response => response.json())
    .then(data => {
        if (data_){
            data_(data)
        }
    });
}




// GET COOKIE ///
function getCookie(name) {
    let cookieValue = null;
    if (document.cookie && document.cookie !== "") {
        let cookies = document.cookie.split(";");
        for (let i = 0; i < cookies.length; i++) {
            let cookie = cookies[i].trim();
            if (cookie.startsWith(name + "=")) {
                cookieValue = cookie.substring(name.length + 1);
                break;
            }
        }
    }
    return cookieValue;
}
