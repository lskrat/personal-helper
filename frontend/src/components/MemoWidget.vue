<script setup lang="ts">
import { ref } from 'vue';
import { useMemoStore } from '@/stores/memoStore';
import { PenLine, CheckSquare, Send } from 'lucide-vue-next';

const memoStore = useMemoStore();
const content = ref('');
const isTodo = ref(false);

const submit = async () => {
  if (!content.value.trim()) return;
  await memoStore.addMemo(content.value, isTodo.value);
  content.value = '';
  isTodo.value = false;
};
</script>

<template>
  <div class="bg-white rounded-2xl p-6 shadow-sm border border-stone-100">
    <div class="flex items-center justify-between mb-4">
      <h3 class="font-bold text-stone-800 flex items-center gap-2">
        <PenLine v-if="!isTodo" class="w-5 h-5 text-stone-500" />
        <CheckSquare v-else class="w-5 h-5 text-blue-500" />
        {{ isTodo ? '新建待办' : '随手记' }}
      </h3>
      <button 
        @click="isTodo = !isTodo"
        class="text-xs px-3 py-1.5 rounded-full transition-colors"
        :class="isTodo ? 'bg-blue-50 text-blue-600' : 'bg-stone-100 text-stone-600'"
      >
        切换为{{ isTodo ? '笔记' : '待办' }}
      </button>
    </div>

    <div class="relative">
      <textarea
        v-model="content"
        @keydown.enter.meta="submit"
        rows="3"
        class="w-full bg-stone-50 rounded-xl p-4 text-stone-700 placeholder-stone-400 focus:outline-none focus:ring-2 focus:ring-stone-200 resize-none"
        :placeholder="isTodo ? '添加一个新的待办任务...' : '此刻的想法...'"
      ></textarea>
      
      <div class="flex justify-end mt-2">
        <button 
          @click="submit"
          :disabled="!content.trim()"
          class="flex items-center gap-2 px-4 py-2 rounded-lg text-sm font-medium transition-all"
          :class="content.trim() 
            ? 'bg-stone-800 text-white shadow-md hover:bg-stone-700' 
            : 'bg-stone-200 text-stone-400 cursor-not-allowed'"
        >
          <Send class="w-4 h-4" />
          发送
        </button>
      </div>
    </div>
  </div>
</template>

