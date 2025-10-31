// Analytics Events
// Analytics event definitions

export const analyticsEvents = {
  USER_SIGNED_UP: 'User Signed Up',
  USER_LOGGED_IN: 'User Logged In',
  USER_LOGGED_OUT: 'User Logged Out',
  PRODUCT_VIEWED: 'Product Viewed',
  PRODUCT_ADDED_TO_CART: 'Product Added to Cart',
  CHECKOUT_STARTED: 'Checkout Started',
  ORDER_COMPLETED: 'Order Completed'
};

export const trackEvent = (event: string, properties?: any) => {
  console.log('Track Event:', event, properties);
};

export default analyticsEvents;
