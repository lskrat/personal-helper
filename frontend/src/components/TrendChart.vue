<script setup lang="ts">
import { ref, onMounted, watch, onUnmounted } from 'vue';
import * as echarts from 'echarts';

const props = defineProps<{
  data: number[];
  labels: string[];
  color?: string;
}>();

const chartRef = ref<HTMLElement | null>(null);
let chartInstance: echarts.ECharts | null = null;

const initChart = () => {
  if (!chartRef.value) return;
  chartInstance = echarts.init(chartRef.value);
  updateChart();
};

const updateChart = () => {
  if (!chartInstance) return;
  
  chartInstance.setOption({
    grid: { top: 10, right: 0, bottom: 0, left: 0 },
    xAxis: {
      type: 'category',
      data: props.labels,
      show: false
    },
    yAxis: {
      type: 'value',
      show: false,
      min: (value: { min: number }) => Math.floor(value.min * 0.95) // Dynamic min
    },
    series: [
      {
        data: props.data,
        type: 'line',
        smooth: true,
        showSymbol: false,
        lineStyle: {
          color: props.color || '#AEC6CF',
          width: 3
        },
        areaStyle: {
          color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [
            { offset: 0, color: props.color || '#AEC6CF' },
            { offset: 1, color: 'rgba(255, 255, 255, 0)' }
          ]),
          opacity: 0.3
        }
      }
    ]
  });
};

onMounted(() => {
  initChart();
  window.addEventListener('resize', handleResize);
});

onUnmounted(() => {
  window.removeEventListener('resize', handleResize);
  chartInstance?.dispose();
});

const handleResize = () => chartInstance?.resize();

watch(() => props.data, updateChart, { deep: true });
</script>

<template>
  <div ref="chartRef" class="w-full h-24"></div>
</template>

