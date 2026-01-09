import { defineStore } from 'pinia';
import type { Memo } from '@/types';

export const useMemoStore = defineStore('memo', {
  state: () => ({
    memos: [] as Memo[]
  }),
  actions: {
    async fetchMemos(type: 'all' | 'todo' | 'note' = 'all', status: 'all' | 'pending' | 'completed' = 'all') {
      try {
        const query = new URLSearchParams({ type, status }).toString();
        const response = await fetch(`/api/memos?${query}`);
        const data = await response.json();
        this.memos = data;
      } catch (e) {
        console.error('Failed to fetch memos', e);
      }
    },

    async addMemo(content: string, is_todo: boolean = false) {
      try {
        const response = await fetch('/api/memos', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ content, is_todo })
        });
        const newMemo = await response.json();
        this.memos.unshift(newMemo);
      } catch (e) {
        console.error('Failed to add memo', e);
      }
    },

    async toggleTodo(id: number, is_completed: boolean) {
      try {
        const response = await fetch(`/api/memos/${id}`, {
          method: 'PATCH',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ is_completed })
        });
        const updatedMemo = await response.json();
        const index = this.memos.findIndex(m => m.id === id);
        if (index > -1) {
          this.memos[index] = updatedMemo;
        }
      } catch (e) {
        console.error('Failed to update memo', e);
      }
    },

    async deleteMemo(id: number) {
      try {
        await fetch(`/api/memos/${id}`, { method: 'DELETE' });
        this.memos = this.memos.filter(m => m.id !== id);
      } catch (e) {
        console.error('Failed to delete memo', e);
      }
    }
  }
});

