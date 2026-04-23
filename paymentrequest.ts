import { UserDetails } from './userdetails';
import { PaymentFormModel } from './paymentform/paymentform';

export interface PaymentRequest {
  userDetails: UserDetails;
  paymentForm: PaymentFormModel;
}
