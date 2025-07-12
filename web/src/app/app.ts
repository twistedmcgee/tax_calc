import { Component, inject, Injectable, OnInit, signal } from '@angular/core';
import { RouterOutlet } from '@angular/router';
import { FormsModule, NgForm } from '@angular/forms';
import { HttpClient } from '@angular/common/http';
import { CurrencyPipe } from '@angular/common';
import { NumberRestrictDirective } from './number-restrict-directive';

export class CalcResult {
  public invoice_amount: number = 0;
  public annual_expenses: number = 0;
  public taxable_income: number = 0;
  public tax_to_withhold: number = 0;
  public super_to_withhold: number = 0;
}

export class DefaultResult {
  public annual_expenses: number = 0;
  public tax_buffer: number = 0;
  public super_rate: number = 0;
}

@Injectable({ providedIn: 'root' })
@Component({
  selector: 'app-root',
  imports: [RouterOutlet, FormsModule, CurrencyPipe, NumberRestrictDirective],
  templateUrl: './app.html',
  styleUrl: './app.scss'
})
export class App implements OnInit {
  protected readonly title = signal('web');

  private http = inject(HttpClient)

  public calcResult: CalcResult | null = null
  public advancedSettings: DefaultResult | null = null
  public advanced: boolean = false

  ngOnInit(): void {
    var this_url = "/api/v1/default"
    this.http.get<DefaultResult>(this_url).subscribe(
      (rv: DefaultResult) => {
        this.advancedSettings = rv
      },
    )
  }

  toggleAdvanced(): void {
    this.advanced = !this.advanced
  }

  onSubmit(form: NgForm): void {
    console.log(form.value)
    var this_url = "/api/v1/calc"
    this.http.post<CalcResult>(this_url, form.value).subscribe(
      (rv: CalcResult) => {
        this.calcResult = rv
      },
    )
  }
}
