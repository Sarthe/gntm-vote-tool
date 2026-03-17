import { Component } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { MatButtonModule } from '@angular/material/button';

@Component({
  selector: 'app-scraper-control',
  standalone: true,
  imports: [CommonModule, FormsModule, MatButtonModule],
  templateUrl: './scraper-control.html',
  styleUrl: './scraper-control.scss',
})
export class ScraperControl {
  nextRun: string = '';
  status: string = '';

  async triggerScraper() {
    // TODO: Call backend endpoint to trigger scraper
    // Placeholder: Simuliere Erfolg
    this.status = 'Scraper wurde ausgelöst.';
    setTimeout(() => (this.status = ''), 3000);
  }

  async setNextRun() {
    // TODO: Call backend endpoint to set next run time
    // Placeholder: Simuliere Erfolg
    this.status = 'Nächster Scrape-Zeitpunkt gespeichert.';
    setTimeout(() => (this.status = ''), 3000);
  }
}
