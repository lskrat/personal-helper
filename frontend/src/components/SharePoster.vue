<script setup lang="ts">
import { computed, onMounted } from 'vue';
import { useRecordStore } from '@/stores/recordStore';
import TrendChart from './TrendChart.vue';

const props = defineProps<{
  customQuote?: string;
}>();

const store = useRecordStore();
// Use getter with default empty object to prevent null access errors
const latestFinance = computed(() => store.getLatestRecord('FINANCE'));
const latestWeight = computed(() => store.getLatestRecord('WEIGHT'));
const latestBpAm = computed(() => store.getLatestRecord('BP_AM'));
const latestBpPm = computed(() => store.getLatestRecord('BP_PM'));

// For chart, we need history
const weightHistory = computed(() => store.getHistory('WEIGHT').slice(-7)); // Last 7 records
const weightData = computed(() => weightHistory.value.map(r => (r as any).value1));
const weightLabels = computed(() => weightHistory.value.map(r => r.date.slice(5))); // MM-DD

const formatCurrency = (val: number) => new Intl.NumberFormat('zh-CN', { style: 'currency', currency: 'CNY' }).format(val);
const formatDate = () => new Date().toLocaleDateString('zh-CN', { year: 'numeric', month: 'long', day: 'numeric' });

const quote = computed(() => props.customQuote || "保持热爱，奔赴山海"); 

onMounted(async () => {
    // Ensure we have data when poster is mounted
    // Use await to ensure data is fetched before render if possible, 
    // though computed props will react automatically.
    await Promise.all([
        store.fetchRecords('WEIGHT'),
        store.fetchRecords('FINANCE'),
        store.fetchLatest('FINANCE'),
        store.fetchLatest('WEIGHT'),
        store.fetchLatest('BP_AM'),
        store.fetchLatest('BP_PM')
    ]);
});
</script>

<template>
  <!-- Removing overflow-hidden to debug/allow content to show if container is short -->
  <div class="bg-brand-cream relative flex flex-col p-6 font-sans w-full h-full justify-between"> 
      <!-- Header -->
      <div class="mb-4">
          <h1 class="text-3xl font-bold text-gray-800 tracking-tight">每日战报</h1>
          <p class="text-gray-500 mt-1 font-medium">{{ formatDate() }}</p>
      </div>

      <!-- Wealth -->
      <div class="bg-white rounded-card p-6 shadow-sm mb-4 border border-gray-50">
          <h2 class="text-lg font-bold text-gray-700 mb-2 flex items-center">
              <span class="w-1.5 h-4 bg-brand-pink rounded-full mr-2"></span> 💰 财富
          </h2>
          <div v-if="latestFinance">
             <div class="text-3xl font-bold text-gray-800 font-mono tracking-tight">{{ formatCurrency(latestFinance.value1) }}</div>
             <div class="flex items-center mt-2">
                 <span :class="latestFinance.diff >= 0 ? 'text-brand-pink' : 'text-brand-green'" class="font-bold text-lg mr-2">
                     {{ latestFinance.diff >= 0 ? '📈 +' : '📉' }}{{ latestFinance.percent?.toFixed(2) }}%
                 </span>
                 <span class="text-gray-400 text-sm">较昨日</span>
             </div>
          </div>
          <div v-else class="text-gray-300 italic">暂无数据</div>
      </div>

      <!-- Health -->
      <div class="bg-white rounded-card p-6 shadow-sm flex-1 border border-gray-50 flex flex-col">
          <h2 class="text-lg font-bold text-gray-700 mb-4 flex items-center">
              <span class="w-1.5 h-4 bg-brand-blue rounded-full mr-2"></span> ❤️ 健康
          </h2>
          
          <!-- Weight -->
          <div v-if="latestWeight" class="mb-6">
              <div class="flex justify-between items-end mb-2">
                  <span class="text-4xl font-bold text-gray-800 tracking-tight">⚖️ {{ latestWeight.value1 }} <span class="text-sm text-gray-400">斤</span></span>
                  <span v-if="latestWeight.diff !== 0" :class="latestWeight.diff > 0 ? 'text-brand-pink' : 'text-brand-blue'" class="font-bold">
                     {{ latestWeight.diff > 0 ? '⬆️ +' : '⬇️' }}{{ latestWeight.diff.toFixed(1) }}
                  </span>
              </div>
              <!-- Chart -->
              <div v-if="weightData.length > 1" class="h-20 -mx-2 mt-2">
                  <TrendChart :data="weightData" :labels="weightLabels" color="#AEC6CF" />
              </div>
          </div>
          <div v-else class="text-gray-300 italic mb-4 text-sm">暂无体重数据</div>

          <!-- BP -->
          <div class="mt-auto pt-3 border-t border-gray-100">
               <h3 class="text-sm font-bold text-gray-500 mb-3 uppercase tracking-wider flex items-center">
                  🩺 血压监测
               </h3>
               <div class="grid grid-cols-2 gap-4">
                   <!-- AM -->
                   <div class="bg-gray-50 rounded-xl p-3">
                      <span class="text-xs text-gray-400 block mb-1">☀️ 早间 (AM)</span>
                      <div v-if="latestBpAm" class="flex items-end">
                          <span class="text-lg font-bold text-gray-800">{{ latestBpAm.value1 }}/{{ latestBpAm.value2 }}</span>
                          <span class="text-[10px] text-gray-400 ml-1 mb-1">mmHg</span>
                      </div>
                      <div v-else class="text-xs text-gray-300 italic">暂无</div>
                   </div>
                   <!-- PM -->
                   <div class="bg-gray-50 rounded-xl p-3">
                      <span class="text-xs text-gray-400 block mb-1">🌙 晚间 (PM)</span>
                      <div v-if="latestBpPm" class="flex items-end">
                          <span class="text-lg font-bold text-gray-800">{{ latestBpPm.value1 }}/{{ latestBpPm.value2 }}</span>
                          <span class="text-[10px] text-gray-400 ml-1 mb-1">mmHg</span>
                      </div>
                      <div v-else class="text-xs text-gray-300 italic">暂无</div>
                   </div>
               </div>
          </div>
      </div>

      <!-- Footer -->
      <div class="mt-6 text-center">
          <p class="text-gray-500 italic text-sm mb-3 font-serif">"{{ quote }}"</p>
          <div class="flex items-center justify-center text-gray-300 font-bold text-[10px] tracking-[0.2em] uppercase">
              Mindful Life Hub
          </div>
      </div>
  </div>
</template>
