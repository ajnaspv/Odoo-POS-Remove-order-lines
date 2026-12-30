from odoo import http, Command
from odoo.http  import request

class WebsiteHotelBookingForm(http.Controller):
    @http.route('/dynamic_select/options', type='jsonrpc', auth='public')
    def get_options(self, facility_id=None, room_type_id=None):
        """This function is used for reference purpose only. Not using for this project.
        Select Rooms by Facility ID and Room Type
        Filter rooms by Facility ID and Room Type
        Return matching rooms."""
        domain = [('state', '=', 'available')]
        if room_type_id:
            domain.append(('bed_type', '=', room_type_id))
        if facility_id:
            domain.append(('facilities_id', 'in', int(facility_id)))
        rooms = request.env['hotel.rooms'].sudo().search(domain)
        if not rooms:
            return []
        return [
            {'id': room['id'], 'label': room['room_number']}
            for room in rooms
        ]

    @http.route(['/website/hotelbooking/create'],  type='jsonrpc', auth='public', website=True)
    def create_booking(self, data):
        """Create accommodation booking
        Fetch data from user form and create booking."""
        facility_ids = data['facility_ids']
        facility_ids = list(map(int, facility_ids)) if facility_ids else []
        request.env['hotel.accommodation'].sudo().create({
            'guest_id': request.env.user.partner_id.id,
            'check_in_date': data['check_in_date'],
            'expected_days': data['expected_days'],
            'bed_type': data['bed_type'] if data['bed_type'] !="" else None,
            'facility_ids': facility_ids,
            'state': 'draft',
        })

    @http.route(
        ['/website/hotelbooking/success'], type='http',auth="public",website=True
    )
    def booking_success(self, **kw):
        """Booking success page.
        Return booking success page after form submission."""
        return request.render('hotel_website.hotel_success_form_template')

class HotelRooms(http.Controller):
    @http.route('/get_hotel_rooms',type='jsonrpc', auth='public', website=True)
    def get_hotel_rooms(self):
        """Get hotel rooms
        Fetch hotel rooms from backend
        return the room details."""
        result = request.env['hotel.rooms'].sudo().search_read(fields=['room_number', 'rent', 'image', 'id', 'facilities_id','bed_type'])
        for room in result:
            facility_ids = request.env['hotel.rooms.facilities'].sudo().browse(room['facilities_id'])
            room['facilities_ids_names'] = facility_ids.mapped('name')
        values = {
            'rooms': result,
           }
        return values

class HotelGalleryImages(http.Controller):
    @http.route('/get_carousel_images',type='jsonrpc', auth='public', website=True)
    def get_carousel_images(self):
        """Get carousel images
        Fetch carousel images from backend
        return the images."""
        result = request.env['hotel.gallery.images'].sudo().search_read(fields=['sequence', 'image']
        )
        values = {
            'images': result,
        }
        return values

class WebsiteFoodOrder(http.Controller):
    booking_id=''
    @http.route(['/my/website/hotel/food/order'], type='http', auth="public", website=True)
    def get_food_items(self, **kw):
        """Get food items
        get food items from backend
        return the food items."""
        result = request.env['hotel.foods'].sudo().search([])
        return request.render('hotel_website.hotel_website_food_order',{'values': result})

    @http.route(['/website/hotel/food/order/confirm'],type='jsonrpc',auth='public',website=True)
    def food_order(self, data):
        """Confirm food order
        Get food order items from user cart
        create the food order in backend."""
        accommodation_id = request.env['hotel.accommodation'].sudo().search([
            ('state', '=', 'check_in'),
            ('guest_id', '=', request.env.user.partner_id.id)
        ])
        # booking_reference = accommodation_id.booking_reference
        self.booking_id = ''
        food_ids =[]
        category_ids = []
        order_line_ids = []
        food_order = request.env['hotel.food.orders'].sudo().create({
            'accommodation_id': accommodation_id,
            'guest_name': request.env.user.partner_id.name,
        })
        self.booking_id = food_order.food_order_reference
        for food in data:
            food_ids.append(int(food['food_id']))
            category_ids.append(int(food['food_category_id']))
            order_line_ids.append({
                'food_item_id': int(food['food_id']),
                'food_qty': food['food_qty'],
                'order_id': food_order.id,
                'price': food['food_price'],
                'order_room_id': accommodation_id.room_id.id,
                'food_order_reference': food_order.food_order_reference,
                })
        food_order.write({
            'food_ids': food_ids,
            'order_line_ids': [Command.create(vals) for vals in order_line_ids],
            'category_ids': category_ids if category_ids else [],
        })
        result = request.env['hotel.food.order.lines'].sudo().search([
            ('food_order_reference', 'in', self.booking_id)
        ])
        return result

    @http.route(
        ['/website/hotel/food/order/success'],type='http',auth="public",website=True)
    def food_order_success(self, **kw):
        """Food order success page.
        Return food order success page after food order."""
        # return request.render('hotel_website.food_order_success_form_template')
        result = request.env['hotel.food.orders'].sudo().search([('food_order_reference','in',self.booking_id)])
        return request.render(
            'hotel_website.portal_food_orders_views',
            {'values': result}
        )

    @http.route(['/my/website/hotel/view/food/orders'],type='http',auth="public",website=True)
    def view_food_orders(self, **kw):
        """View Your food orders
        Fetch food orders from backend
        Return food orders"""
        guest_name = request.env.user.partner_id.name
        result = request.env['hotel.food.orders'].sudo().search([('guest_name','in',guest_name)])
        return request.render('hotel_website.portal_food_orders_views',{'values': result,'page_name': 'hotel_food_orders'})

    @http.route(['/my/website/hotel/view/food/order/lines'],type='http',auth="public",website=True)
    def view_food_order_lines(self,food_order, **kw):
        """View Your food order Lines
        Fetch food order lines from backend
        Return food order lines"""
        result = request.env['hotel.food.order.lines'].sudo().search([
            ('food_order_reference','in',food_order),
        ])
        return request.render(
            'hotel_website.portal_food_order_lines_views',
            {'values': result,
            'page_name': 'food_order_lines',
            'food_order_reference': food_order}
        )