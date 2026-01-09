import { defineStore } from 'pinia';
import type { RecordItem, RecordType, HealthRecord, FinanceRecord } from '@/types';

export const useRecordStore = defineStore('record', {
  state: () => ({
    records: [] as RecordItem[]
  }),
  actions: {
    async fetchRecords(type: RecordType) {
      try {
        const response = await fetch(`/api/records/history?type=${type}&limit=30`);
        const data = await response.json();
        // Backend returns records sorted by timestamp ASC for chart
        // Merge or replace
        this.records = this.records.filter(r => r.type !== type).concat(data);
      } catch (e) {
        console.error('Failed to fetch records', e);
      }
    },

    async fetchLatest(type: RecordType) {
       try {
        const response = await fetch(`/api/records/latest?type=${type}`);
        if (!response.ok) return; // 404 or empty
        const data = await response.json();
        if (data) {
           const existingIndex = this.records.findIndex(r => r.id === data.id);
           if (existingIndex > -1) {
             this.records[existingIndex] = data;
           } else {
             this.records.push(data);
           }
        }
      } catch (e) {
        console.error('Failed to fetch latest record', e);
      }
    },

    async addRecord(recordInput: Omit<RecordItem, 'id' | 'timestamp' | 'diff' | 'percent'>) {
       try {
        const response = await fetch('/api/records', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(recordInput)
        });
        const newRecord = await response.json();
        this.records.push(newRecord);
       } catch (e) {
         console.error('Failed to add record', e);
       }
    },
    
    getLatestRecord(type: RecordType): RecordItem | undefined {
      // Find locally (assuming we fetched latest)
      return this.records
        .filter(r => r.type === type)
        .sort((a, b) => b.timestamp - a.timestamp)[0];
    },
    
    getHistory(type: RecordType): RecordItem[] {
      return this.records
        .filter(r => r.type === type)
        .sort((a, b) => a.timestamp - b.timestamp); // Ascending for charts
    }
  }
});
