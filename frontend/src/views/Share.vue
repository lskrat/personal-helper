<script setup lang="ts">
import { ref, computed } from 'vue';
import SharePoster from '@/components/SharePoster.vue';
import html2canvas from 'html2canvas';
import { useRecordStore } from '@/stores/recordStore';
import { Sparkles, CheckCircle2 } from 'lucide-vue-next';

const posterContainerRef = ref<HTMLElement | null>(null);
const generatedImage = ref<string | null>(null);
const isGenerating = ref(false);
const isAiLoading = ref(false);
const aiOptions = ref<string[]>([]);
const selectedQuote = ref<string>('');

const store = useRecordStore();

const generateAiSummary = async () => {
    isAiLoading.value = true;
    aiOptions.value = [];
    selectedQuote.value = '';
    
    // Prepare data
    const finance = store.getLatestRecord('FINANCE');
    const weight = store.getLatestRecord('WEIGHT');
    const bp_am = store.getLatestRecord('BP_AM');
    const bp_pm = store.getLatestRecord('BP_PM');

    try {
        const response = await fetch('/api/generate-summary', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ finance, weight, bp_am, bp_pm })
        });
        const data = await response.json();
        aiOptions.value = data.options || [];
        if (aiOptions.value.length > 0) {
            selectedQuote.value = aiOptions.value[0];
        }
    } catch (e) {
        console.error('AI generation failed', e);
        aiOptions.value = ["保持热爱，奔赴山海", "今天也是闪闪发光的一天", "生活明朗，万物可爱"];
        selectedQuote.value = aiOptions.value[0];
    } finally {
        isAiLoading.value = false;
    }
};

const generatePoster = async () => {
  if (!posterContainerRef.value) return;
  isGenerating.value = true;
  
  try {
    const canvas = await html2canvas(posterContainerRef.value, {
        scale: 2,
        useCORS: true,
        backgroundColor: '#FDFBF7',
        logging: false
    });
    
    generatedImage.value = canvas.toDataURL('image/png');
  } catch (e) {
    console.error('Poster generation failed', e);
  } finally {
    isGenerating.value = false;
  }
};

const download = () => {
    if (!generatedImage.value) return;
    const link = document.createElement('a');
    link.href = generatedImage.value;
    link.download = `Mindful_Life_${new Date().toISOString().split('T')[0]}.png`;
    link.click();
};
</script>

<template>
  <div class="p-4 flex flex-col items-center pb-24 min-h-screen">
    <h1 class="text-2xl font-bold text-gray-800 mb-6">分享数据</h1>
    
    <!-- AI Generator -->
    <div class="w-full max-w-[360px] mb-6">
        <button 
            @click="generateAiSummary" 
            :disabled="isAiLoading"
            class="w-full bg-gradient-to-r from-indigo-500 to-purple-500 text-white font-bold py-3 rounded-xl shadow-md flex items-center justify-center mb-4 transition-all hover:scale-[1.02] active:scale-95 disabled:opacity-70"
        >
            <Sparkles v-if="!isAiLoading" class="w-5 h-5 mr-2" />
            <span v-if="isAiLoading" class="animate-pulse">正在生成灵感...</span>
            <span v-else>生成今日 AI 总结</span>
        </button>

        <div v-if="aiOptions.length > 0" class="space-y-2 mb-6 animate-fade-in">
            <div 
                v-for="(opt, idx) in aiOptions" 
                :key="idx"
                @click="selectedQuote = opt"
                :class="selectedQuote === opt ? 'border-purple-500 bg-purple-50' : 'border-gray-100 bg-white'"
                class="p-3 rounded-lg border-2 cursor-pointer transition-all flex items-center justify-between group"
            >
                <span class="text-sm text-gray-700 font-medium">{{ opt }}</span>
                <CheckCircle2 v-if="selectedQuote === opt" class="w-5 h-5 text-purple-500" />
                <div v-else class="w-5 h-5 rounded-full border-2 border-gray-200 group-hover:border-purple-300"></div>
            </div>
        </div>
    </div>

    <!-- Preview / Generator Area -->
    <!-- Increased max-width and reduced bottom margin to give more space for the image -->
    <div class="w-full max-w-[360px] mb-6 relative shadow-2xl rounded-[20px] overflow-hidden border-4 border-white transform hover:scale-[1.01] transition-transform duration-500">
        <!-- The Component to Capture -->
        <!-- Adjusted ratio to 3:4 (better for Xiaohongshu/Instagram) -->
        <div class="aspect-[3/4] relative overflow-y-auto overflow-x-hidden">
            <div ref="posterContainerRef" class="min-h-full w-full bg-brand-cream">
                <SharePoster :custom-quote="selectedQuote" />
            </div>
        </div>
    </div>

    <button @click="generatePoster" class="bg-brand-pink text-white font-bold py-3.5 px-10 rounded-full shadow-lg hover:shadow-pink-300/50 hover:scale-105 active:scale-95 transition-all mb-3 disabled:opacity-50 disabled:cursor-not-allowed" :disabled="isGenerating">
        {{ isGenerating ? '生成中...' : '生成战报' }}
    </button>
    <p class="text-xs text-gray-400">上方为预览 • 点击按钮保存图片</p>
    
    <!-- Result Modal -->
    <div v-if="generatedImage" class="fixed inset-0 z-[60] bg-black/90 backdrop-blur-sm flex flex-col items-center justify-center p-6 animate-fade-in" @click="generatedImage = null">
        <div class="relative max-w-full max-h-[80vh] mb-6 rounded-2xl overflow-hidden shadow-2xl" @click.stop>
           <img :src="generatedImage" class="w-auto h-auto max-h-[70vh] object-contain" />
        </div>
        
        <div class="flex space-x-4" @click.stop>
            <button @click="download" class="bg-white text-gray-900 font-bold py-3 px-8 rounded-full shadow-lg hover:scale-105 transition-transform flex items-center">
                下载图片
            </button>
             <button @click="generatedImage = null" class="bg-gray-800 text-white font-bold py-3 px-6 rounded-full shadow-lg hover:bg-gray-700 transition-colors">
                关闭
            </button>
        </div>
        <p class="text-white/50 text-xs mt-6">长按图片可保存到手机相册</p>
    </div>
  </div>
</template>

<style scoped>
.animate-fade-in {
  animation: fadeIn 0.3s ease-out;
}
@keyframes fadeIn {
  from { opacity: 0; transform: translateY(-10px); }
  to { opacity: 1; transform: translateY(0); }
}
</style>
