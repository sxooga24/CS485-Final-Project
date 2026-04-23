import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';
import { PaymentRequest } from 'paymentrequest';

@Injectable({ providedIn: 'root' })
export class PaymentService {
  private baseUrl = 'http://localhost:8000/api/payments';

  constructor(private http: HttpClient) {}

  charge(request: PaymentRequest): Observable<any> {
    return this.http.post(`${this.baseUrl}/charge`, request);
  }
}
