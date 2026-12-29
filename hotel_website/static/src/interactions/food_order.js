import {Interaction} from "@web/public/interaction";
import {registry} from "@web/core/registry";
import {rpc} from "@web/core/network/rpc";
import {renderToElement} from "@web/core/utils/render";


export class HotelFoodOrderInteraction extends Interaction {
    static selector = ".food_order_page";
    dynamicContent = {
        ".add-to-cart-btn": {
            "t-on-click": (ev) => this.addToCart(ev)
        },
        ".place-order-btn": {
            "t-on-click": (ev) => this.createOrder(ev)
        },
    };

    setup() {
        this.placeOrderBtn = document.querySelector('.place-order-btn')
    }

    // async willStart() {
    //     // Load saved todos from localStorage (or server)
    //     const saved = localStorage.getItem("todos");
    //     if (saved) {
    //         this.todos = JSON.parse(saved);
    //     }
    // }
    start() {
        this.addListener(this.el, "change", (ev) => {
            this.onQtyChange(ev)
        });

    }

    addToCart(ev) {
        const foodCard = ev.currentTarget.closest('.food-card')
        let food_name = foodCard.querySelector('.food-name').innerText
        let food_price = foodCard.querySelector('.food-price').innerText
        let food_id = foodCard.querySelector('#food_id').value
        let food_category = foodCard.querySelector('.food-category').innerText
        let food_category_id = foodCard.querySelector('.food-category').getAttribute('name')
        let food_path = foodCard.querySelector('.food-image')
        let food_qty = 1;
        let food_image = food_path.querySelector('img').src


        const cart_page = document.querySelector('.cart-page')

        let TEMPLATE = `<div class="card rounded-3 mb-4 cart-each-card" id="${food_id}">
                                <div class="card-body p-4">
                                    <div class="row d-flex justify-content-between align-items-center">
                                        <div class="col-md-2 col-lg-2 col-xl-2">
                                            <img
                                                    src=${food_image}
                                                    class="img-fluid rounded-3 cart-item-image"/>
                                        </div>
                                        <div class="col-md-3 col-lg-3 col-xl-3">
                                            <p class="lead fw-normal mb-2 cart-item-name">${food_name}</p>
                                            <p>
                                                <span class="text-muted cart-item-category">${food_category}</span>
                                            </p>
                                            <p hidden="true">
                                                <span class="text-muted cart-item-category-id">${food_category_id}</span>
                                            </p>
                                        
                                        </div>
                                         <div class="col-md-3 col-lg-3 col-xl-2 d-flex">
<!--                                            <button data-mdb-button-init data-mdb-ripple-init class="btn btn-link px-2"-->
<!--                                              onclick="this.parentNode.querySelector('input[type=number]').stepDown()">-->
<!--                                              <i class="fas fa-minus"></i>-->
<!--                                            -</button>-->
                            
                                            <input id="form1" min="0" name="quantity" value=${food_qty} type="number"
                                              class="form-control form-control-sm cart-item-qty" />
                                              
                                            <input value=${food_id} type="hidden"
                                              class="form-control form-control-sm cart-item-id" />
                            
<!--                                            <button data-mdb-button-init data-mdb-ripple-init class="btn btn-link px-2"-->
<!--                                              onclick="this.parentNode.querySelector('input[type=number]').stepUp()">-->
<!--                                              <i class="fas fa-plus"></i>-->
<!--                                            +</button>-->
                                          </div>
                                          
                                        <div class="col-md-3 col-lg-2 col-xl-2 offset-lg-1">
                                            <h5 hidden="true" class="mb-0 cart-item-std-price">${food_price}</h5>
                                            <b>
                                            $ <span class="mb-0 cart-item-price">${food_price}</span>
                                            </b>
                                        </div>
                                        
                                    </div>
                                </div>
                            </div>`;

        if (cart_page.children.length > 0) {
            for (let j = 0; j < cart_page.children.length; ++j) {
                let cart_item = cart_page.children[j];
                let existing_food_id = cart_item.querySelector('.cart-item-id').value
                if (existing_food_id == food_id) {
                    let update_food_qty = Number(cart_item.querySelector('.cart-item-qty').value) + 1
                    let update_food_price = (Number(cart_item.querySelector('.cart-item-std-price').innerText)) * update_food_qty
                    console.log(update_food_price)
                    cart_item.querySelector('.cart-item-qty').value = update_food_qty
                    cart_item.querySelector('.cart-item-price').innerText = update_food_price.toFixed(1)
                    TEMPLATE = ``
                }
            }
        }
        cart_page.insertAdjacentHTML("beforeend", TEMPLATE);
        this.placeOrderBtn.hidden = false;
    }

    onQtyChange(ev) {
        const cartitem = ev.target.closest('.cart-each-card')
        let food_qty = cartitem.querySelector('.cart-item-qty').value
        if (food_qty < 1) {
            food_qty = 1
            cartitem.querySelector('.cart-item-qty').value = 1
        }
        let std_price = cartitem.querySelector('.cart-item-std-price').innerText
        let total_price = (food_qty * std_price).toFixed(1)
        cartitem.querySelector('.cart-item-price').innerText = total_price
    }

    async createOrder(ev) {
        const cart_items = ev.currentTarget.closest('.food-cart')
        const cart_cart_page = (cart_items.querySelector('.cart-page'))
        const cart_items_list = []
        for (let index = 0; index < cart_cart_page.children.length; ++index) {
            let cart_item = cart_cart_page.children[index];
            cart_items_list.push({
                food_name: cart_item.querySelector('.cart-item-name').innerText,
                food_id: cart_item.querySelector('.cart-item-id').value,
                food_category_id: cart_item.querySelector('.cart-item-category-id').innerText,
                food_price: cart_item.querySelector('.cart-item-price').innerText,
                food_qty: cart_item.querySelector('.cart-item-qty').value,
            });
        }
        // this.output = rpc("/website/hotel/food/order/confirm", {
        //     data: cart_items_list,
        // })
        this.result = await this.waitFor(
            rpc("/website/hotel/food/order/confirm", {data: cart_items_list,})
        )
        window.location.href = '/website/hotel/food/order/success?values=this.result';
    }

    // destroy() {
    //     this.saveTodos();
    // }
}

registry.category("public.interactions").add("hotel_website.food_order", HotelFoodOrderInteraction);
