import { Orderline } from "@point_of_sale/app/components/orderline/orderline";
import { ControlButtons } from "@point_of_sale/app/screens/product_screen/control_buttons/control_buttons";
import { patch } from "@web/core/utils/patch";

patch(Orderline.prototype, {
    clearCartItem() {
        // console.log("Clear 1 Line")
        console.log(this.line.order_id)
        // this.line.order_id.removeOrderline(this.line)
    },
});

patch(ControlButtons.prototype, {
    clearALlItems() {
        console.log("Clear All")
        console.log(this.currentOrder.getOrderlines())
    },
});