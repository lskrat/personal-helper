<script setup lang="ts">
import { ref, computed, watch } from 'vue';
import { X } from 'lucide-vue-next';
import { useRecordStore } from '@/stores/recordStore';
import type { RecordType } from '@/types';

const props = defineProps<{
  isOpen: boolean;
}>();

const emit = defineEmits<{
  (e: 'close'): void;
}>();

const store = useRecordStore();
const activeType = ref<RecordType>('WEIGHT');

// Form data
const weightVal = ref<number | ''>('');
const assets = ref<number | ''>('');
const marketVal = ref<number | ''>('');

// BP Data - 3 measurements
const bpReadings = ref([
  { sys: '' as number | '', dia: '' as number | '' },
  { sys: '' as number | '', dia: '' as number | '' },
  { sys: '' as number | '', dia: '' as number | '' }
]);

const todayDate = new Date().toLocaleDateString('zh-CN', { year: 'numeric', month: 'long', day: 'numeric' });

const computedBp = computed(() => {
  const validReadings = bpReadings.value.filter(r => r.sys && r.dia);
  if (validReadings.length === 0) return { sys: 0, dia: 0 };
  
  const totalSys = validReadings.reduce((acc, r) => acc + Number(r.sys), 0);
  const totalDia = validReadings.reduce((acc, r) => acc + Number(r.dia), 0);
  
  return {
    sys: Math.round(totalSys / validReadings.length),
    dia: Math.round(totalDia / validReadings.length)
  };
});

// Watch for type change or modal open to prefill data
watch([() => props.isOpen, activeType], async ([isOpen, type]) => {
  if (isOpen) {
    // Only prefill if fields are empty to avoid overwriting user input
    const latest = store.getLatestRecord(type);
    if (latest) {
      if (type === 'WEIGHT' && weightVal.value === '') {
        weightVal.value = latest.value1;
      } else if (type === 'FINANCE' && assets.value === '') {
        assets.value = latest.value1;
        marketVal.value = latest.value2 || '';
      }
      // For BP we don't prefill as it varies too much and needs 3 readings
    }
  }
});

const save = () => {
  if (activeType.value === 'WEIGHT' && weightVal.value) {
    store.addRecord({
      type: 'WEIGHT',
      date: new Date().toISOString().split('T')[0],
      value1: Number(weightVal.value)
    } as any);
  } else if ((activeType.value === 'BP_AM' || activeType.value === 'BP_PM')) {
    const { sys, dia } = computedBp.value;
    if (sys && dia) {
      store.addRecord({
        type: activeType.value,
        date: new Date().toISOString().split('T')[0],
        value1: sys,
        value2: dia
      } as any);
    }
  } else if (activeType.value === 'FINANCE' && assets.value) {
    store.addRecord({
      type: 'FINANCE',
      date: new Date().toISOString().split('T')[0],
      value1: Number(assets.value),
      value2: marketVal.value ? Number(marketVal.value) : 0
    } as any);
  }
  
  // Reset and close
  weightVal.value = '';
  assets.value = '';
  marketVal.value = '';
  bpReadings.value = [
    { sys: '', dia: '' },
    { sys: '', dia: '' },
    { sys: '', dia: '' }
  ];
  emit('close');
};
</script>

<template>
  <div v-if="isOpen" class="fixed inset-0 z-50 flex items-end sm:items-center justify-center bg-black/50 backdrop-blur-sm transition-opacity">
    <div class="bg-white w-full max-w-md rounded-t-card sm:rounded-card p-6 shadow-2xl transform transition-transform duration-300 max-h-[90vh] overflow-y-auto">
      <div class="flex justify-between items-center mb-6">
        <div>
           <h2 class="text-xl font-bold text-gray-800">新增记录</h2>
           <p class="text-xs text-gray-400 mt-1">{{ todayDate }}</p>
        </div>
        <button @click="$emit('close')" class="p-2 text-gray-400 hover:text-gray-600">
          <X class="w-6 h-6" />
        </button>
      </div>

      <!-- Type Selector -->
      <div class="flex space-x-2 mb-6 overflow-x-auto pb-2 scrollbar-hide">
        <button 
          v-for="type in ['WEIGHT', 'BP_AM', 'BP_PM', 'FINANCE'] as RecordType[]" 
          :key="type"
          @click="activeType = type"
          :class="activeType === type ? 'bg-brand-pink text-white shadow-md' : 'bg-gray-100 text-gray-500'"
          class="px-4 py-2 rounded-full text-sm font-medium whitespace-nowrap transition-colors flex-shrink-0"
        >
          {{ type === 'FINANCE' ? '财务' : type === 'WEIGHT' ? '体重' : type === 'BP_AM' ? '早血压' : '晚血压' }}
        </button>
      </div>

      <!-- Forms -->
      <div v-if="activeType === 'WEIGHT'" class="space-y-4">
        <div>
          <label class="block text-sm font-medium text-gray-700 mb-1">体重 (斤)</label>
          <input v-model="weightVal" type="number" step="0.1" class="w-full p-3 rounded-xl border border-gray-200 focus:border-brand-pink focus:ring-1 focus:ring-brand-pink outline-none transition-all" placeholder="0.0" />
        </div>
      </div>

      <div v-else-if="activeType.includes('BP')" class="space-y-4">
        <p class="text-xs text-gray-500 mb-2">请输入三次测量值，系统将自动计算平均值。</p>
        <div v-for="(reading, index) in bpReadings" :key="index" class="grid grid-cols-2 gap-4">
          <div>
            <label v-if="index === 0" class="block text-sm font-medium text-gray-700 mb-1">收缩压 (高压)</label>
            <input v-model="reading.sys" type="number" class="w-full p-3 rounded-xl border border-gray-200 outline-none" :placeholder="`第 ${index + 1} 次`" />
          </div>
          <div>
            <label v-if="index === 0" class="block text-sm font-medium text-gray-700 mb-1">舒张压 (低压)</label>
            <input v-model="reading.dia" type="number" class="w-full p-3 rounded-xl border border-gray-200 outline-none" :placeholder="`第 ${index + 1} 次`" />
          </div>
        </div>
        
        <div class="bg-brand-cream p-3 rounded-xl mt-2 flex justify-between items-center text-sm">
           <span class="text-gray-500">平均值:</span>
           <span class="font-bold text-gray-800">
             {{ computedBp.sys || '--' }} / {{ computedBp.dia || '--' }}
           </span>
        </div>
      </div>

      <div v-else-if="activeType === 'FINANCE'" class="space-y-4">
        <div>
          <label class="block text-sm font-medium text-gray-700 mb-1">总资产</label>
          <input v-model="assets" type="number" class="w-full p-3 rounded-xl border border-gray-200 outline-none" placeholder="0.00" />
        </div>
        <div>
          <label class="block text-sm font-medium text-gray-700 mb-1">持仓市值 (选填)</label>
          <input v-model="marketVal" type="number" class="w-full p-3 rounded-xl border border-gray-200 outline-none" placeholder="0.00" />
        </div>
      </div>

      <button @click="save" class="w-full mt-8 bg-brand-pink text-white font-bold py-3 rounded-xl shadow-lg hover:bg-opacity-90 transition-all">
        保存记录
      </button>
    </div>
  </div>
</template>

<style scoped>
.scrollbar-hide::-webkit-scrollbar {
    display: none;
}
.scrollbar-hide {
    -ms-overflow-style: none;
    scrollbar-width: none;
}
</style>
