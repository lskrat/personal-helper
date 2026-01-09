<script setup lang="ts">
import { onMounted, computed } from 'vue';
import { useMemoStore } from '@/stores/memoStore';
import { CheckSquare, Trash2, Calendar } from 'lucide-vue-next';

const memoStore = useMemoStore();

onMounted(() => {
  memoStore.fetchMemos('todo');
});

// Sort: Pending first (by created_desc), then Completed (by updated_desc)
const sortedTodos = computed(() => {
  const todos = [...memoStore.memos].filter(m => m.is_todo);
  const pending = todos.filter(m => !m.is_completed).sort((a, b) => b.created_at - a.created_at);
  const completed = todos.filter(m => m.is_completed).sort((a, b) => b.updated_at - a.updated_at);
  return [...pending, ...completed];
});

const formatDate = (timestamp: number) => {
  return new Date(timestamp).toLocaleDateString('zh-CN', {
    month: 'short',
    day: 'numeric',
    hour: '2-digit',
    minute: '2-digit'
  });
};

const toggle = async (id: number, currentStatus: boolean) => {
  await memoStore.toggleTodo(id, !currentStatus);
};

const remove = async (id: number) => {
  if (confirm('确定删除这条待办吗？')) {
    await memoStore.deleteMemo(id);
  }
};
</script>

<template>
  <div class="space-y-6">
    <div class="flex items-center justify-between">
      <h2 class="text-2xl font-bold text-stone-800">待办事项</h2>
      <div class="text-sm text-stone-500">
        {{ sortedTodos.filter(t => !t.is_completed).length }} 个待处理
      </div>
    </div>

    <div class="space-y-3">
      <div 
        v-for="todo in sortedTodos" 
        :key="todo.id"
        class="group flex items-start gap-3 bg-white p-4 rounded-xl border transition-all duration-200"
        :class="todo.is_completed ? 'border-transparent bg-stone-50 opacity-60' : 'border-stone-100 shadow-sm hover:shadow-md'"
      >
        <button 
          @click="toggle(todo.id, todo.is_completed)"
          class="mt-1 flex-shrink-0 text-stone-400 hover:text-blue-500 transition-colors"
          :class="{ 'text-blue-500': todo.is_completed }"
        >
          <CheckSquare class="w-5 h-5" :class="{ 'fill-blue-50': todo.is_completed }" />
        </button>

        <div class="flex-grow min-w-0">
          <p 
            class="text-stone-800 leading-relaxed break-words"
            :class="{ 'line-through text-stone-400': todo.is_completed }"
          >
            {{ todo.content }}
          </p>
          <div class="flex items-center gap-2 mt-2 text-xs text-stone-400">
            <Calendar class="w-3 h-3" />
            <span>{{ formatDate(todo.created_at) }}</span>
          </div>
        </div>

        <button 
          @click="remove(todo.id)"
          class="opacity-0 group-hover:opacity-100 p-2 text-stone-400 hover:text-red-500 hover:bg-red-50 rounded-lg transition-all"
        >
          <Trash2 class="w-4 h-4" />
        </button>
      </div>

      <div v-if="sortedTodos.length === 0" class="text-center py-12 text-stone-400">
        <div class="mb-2">🎉</div>
        暂无待办事项
      </div>
    </div>
  </div>
</template>
