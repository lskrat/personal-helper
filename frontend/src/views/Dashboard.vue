<script setup lang="ts">
import { computed, onMounted } from 'vue';
import { useRecordStore } from '@/stores/recordStore';
import { useMemoStore } from '@/stores/memoStore';
import DashboardCard from '@/components/DashboardCard.vue';
import MemoWidget from '@/components/MemoWidget.vue';
import { ArrowUp, ArrowDown, CheckSquare, FileText, ChevronRight } from 'lucide-vue-next';
import { useRouter } from 'vue-router';

const router = useRouter();
const store = useRecordStore();
const memoStore = useMemoStore();

const latestFinance = computed(() => store.getLatestRecord('FINANCE') as any);
const latestWeight = computed(() => store.getLatestRecord('WEIGHT') as any);
const latestBpAm = computed(() => store.getLatestRecord('BP_AM') as any);
const latestBpPm = computed(() => store.getLatestRecord('BP_PM') as any);

// Top 5 recent memos
const recentMemos = computed(() => memoStore.memos.slice(0, 5));

const greeting = computed(() => {
  const hour = new Date().getHours();
  if (hour < 6) return '凌晨好';
  if (hour < 9) return '早上好';
  if (hour < 12) return '上午好';
  if (hour < 14) return '中午好';
  if (hour < 18) return '下午好';
  return '晚上好';
});

const formatCurrency = (val: number) => new Intl.NumberFormat('zh-CN', { style: 'currency', currency: 'CNY' }).format(val);

onMounted(() => {
    store.fetchLatest('FINANCE');
    store.fetchLatest('WEIGHT');
    store.fetchLatest('BP_AM');
    store.fetchLatest('BP_PM');
    memoStore.fetchMemos(); // Fetch all memos for the stream
});
</script>

<template>
  <div class="space-y-6">
    <!-- Header -->
    <header class="mt-4">
      <h1 class="text-3xl font-bold text-gray-800 tracking-tight">{{ greeting }}</h1>
      <p class="text-gray-400 mt-1 font-medium">{{ new Date().toLocaleDateString('zh-CN', { weekday: 'long', month: 'long', day: 'numeric' }) }}</p>
    </header>

    <!-- Memo Widget -->
    <MemoWidget />

    <!-- Finance Card -->
    <DashboardCard>
      <template #title>
        <span class="flex items-center">
            <span class="w-1.5 h-5 bg-brand-pink rounded-full mr-2"></span>
            总资产
        </span>
      </template>
      <template #action>
        <div v-if="latestFinance" :class="latestFinance.diff >= 0 ? 'bg-brand-pink/10 text-brand-pink' : 'bg-brand-green/10 text-brand-green'" class="px-3 py-1 rounded-full text-xs font-bold">
           {{ latestFinance.diff >= 0 ? '+' : '' }}{{ latestFinance.percent?.toFixed(2) }}%
        </div>
      </template>
      
      <div v-if="latestFinance" class="mt-2">
        <div class="text-3xl font-bold text-gray-800 tracking-tight font-mono">
          {{ formatCurrency(latestFinance.value1) }}
        </div>
        <div class="text-xs text-gray-400 mt-2 flex items-center font-medium">
           <span :class="latestFinance.diff >= 0 ? 'text-brand-pink' : 'text-brand-green'" class="font-bold mr-1">
             {{ latestFinance.diff >= 0 ? '+' : '' }}{{ formatCurrency(latestFinance.diff) }}
           </span>
           较昨日
        </div>
      </div>
      <div v-else class="text-gray-300 italic py-6 text-center text-sm">点击 + 添加财务记录</div>
    </DashboardCard>

    <!-- Health Card (Weight) -->
    <DashboardCard>
      <template #title>
        <span class="flex items-center">
            <span class="w-1.5 h-5 bg-brand-blue rounded-full mr-2"></span>
            体重
        </span>
      </template>
      
      <div v-if="latestWeight" class="flex justify-between items-end mt-2">
        <div>
           <span class="text-4xl font-bold text-gray-800 tracking-tight">{{ latestWeight.value1 }}</span>
           <span class="text-gray-400 ml-1 text-sm font-medium">斤</span>
        </div>

        <div v-if="latestWeight.diff !== 0" :class="latestWeight.diff > 0 ? 'text-brand-pink' : 'text-brand-blue'" class="flex items-center mb-1 bg-gray-50 px-2 py-1 rounded-lg border border-gray-100">
           <ArrowUp v-if="latestWeight.diff > 0" class="w-4 h-4 mr-1" />
           <ArrowDown v-else class="w-4 h-4 mr-1" />
           <span class="font-bold text-sm">{{ Math.abs(latestWeight.diff).toFixed(1) }}</span>
        </div>
      </div>
       <div v-else class="text-gray-300 italic py-6 text-center text-sm">点击 + 添加体重记录</div>
    </DashboardCard>
    
    <!-- Health Card (Blood Pressure) -->
    <DashboardCard>
      <template #title>
        <span class="flex items-center">
            <span class="w-1.5 h-5 bg-red-400 rounded-full mr-2"></span>
            血压
        </span>
      </template>
      
      <div class="grid grid-cols-2 gap-4 mt-2">
          <!-- AM -->
          <div class="bg-gray-50 rounded-xl p-3">
              <span class="text-xs text-gray-400 block mb-1">早间 (AM)</span>
              <div v-if="latestBpAm" class="flex items-end">
                  <span class="text-xl font-bold text-gray-800">{{ latestBpAm.value1 }}/{{ latestBpAm.value2 }}</span>
                  <span class="text-xs text-gray-400 ml-1 mb-1">mmHg</span>
              </div>
              <div v-else class="text-sm text-gray-300 italic">暂无</div>
          </div>
          
          <!-- PM -->
          <div class="bg-gray-50 rounded-xl p-3">
              <span class="text-xs text-gray-400 block mb-1">晚间 (PM)</span>
              <div v-if="latestBpPm" class="flex items-end">
                  <span class="text-xl font-bold text-gray-800">{{ latestBpPm.value1 }}/{{ latestBpPm.value2 }}</span>
                  <span class="text-xs text-gray-400 ml-1 mb-1">mmHg</span>
              </div>
              <div v-else class="text-sm text-gray-300 italic">暂无</div>
          </div>
      </div>
    </DashboardCard>

    <!-- Recent Memos/Todos Stream -->
    <div class="space-y-4">
      <div class="flex items-center justify-between px-1">
        <h2 class="text-lg font-bold text-stone-800">最新动态</h2>
        <button @click="router.push('/todo')" class="text-sm text-stone-400 hover:text-stone-600 flex items-center">
          查看全部 <ChevronRight class="w-4 h-4" />
        </button>
      </div>

      <div v-if="recentMemos.length > 0" class="space-y-3">
        <div v-for="memo in recentMemos" :key="memo.id" class="bg-white p-4 rounded-xl border border-stone-100 shadow-sm flex gap-3">
           <div class="mt-1 flex-shrink-0">
             <CheckSquare v-if="memo.is_todo" class="w-5 h-5 text-blue-500" />
             <FileText v-else class="w-5 h-5 text-stone-400" />
           </div>
           <div class="min-w-0">
             <p class="text-stone-800 text-sm leading-relaxed" :class="{'line-through text-stone-400': memo.is_completed}">{{ memo.content }}</p>
             <div class="text-xs text-stone-400 mt-1">{{ new Date(memo.created_at).toLocaleTimeString('zh-CN', {hour: '2-digit', minute:'2-digit'}) }}</div>
           </div>
        </div>
      </div>
      <div v-else class="text-center py-8 text-stone-400 text-sm bg-stone-50 rounded-xl">
        暂无记录
      </div>
    </div>
  </div>
</template>
