<script setup lang="ts">
import { Home, PieChart, Share2, Plus } from 'lucide-vue-next';
import { useRouter, useRoute } from 'vue-router';
import { ref } from 'vue';
import EntryModal from './EntryModal.vue';

const router = useRouter();
const route = useRoute();
const isModalOpen = ref(false);

const isActive = (path: string) => route.path === path;
</script>

<template>
  <div class="min-h-screen bg-brand-cream text-gray-800 font-sans">
    <main class="p-4 pb-24 max-w-md mx-auto min-h-screen relative">
      <router-view v-slot="{ Component }">
        <transition name="fade" mode="out-in">
          <component :is="Component" />
        </transition>
      </router-view>
    </main>

    <!-- Bottom Navigation -->
    <nav class="fixed bottom-0 left-0 right-0 bg-white/90 backdrop-blur-md border-t border-gray-100 px-8 py-3 flex justify-between items-center max-w-md mx-auto shadow-[0_-4px_6px_-1px_rgba(0,0,0,0.05)] rounded-t-card z-40">
      <button @click="router.push('/')" :class="isActive('/') ? 'text-brand-pink' : 'text-gray-300'" class="flex flex-col items-center transition-colors">
        <Home class="w-6 h-6" />
        <span class="text-[10px] font-bold mt-1">首页</span>
      </button>
      
      <button @click="router.push('/stats')" :class="isActive('/stats') ? 'text-brand-pink' : 'text-gray-300'" class="flex flex-col items-center transition-colors">
        <PieChart class="w-6 h-6" />
        <span class="text-[10px] font-bold mt-1">统计</span>
      </button>

      <button @click="router.push('/share')" :class="isActive('/share') ? 'text-brand-pink' : 'text-gray-300'" class="flex flex-col items-center transition-colors">
        <Share2 class="w-6 h-6" />
        <span class="text-[10px] font-bold mt-1">分享</span>
      </button>
    </nav>
    
    <!-- Floating Action Button -->
    <div class="fixed bottom-20 left-0 right-0 max-w-md mx-auto pointer-events-none flex justify-end px-6 z-30">
      <button @click="isModalOpen = true" class="pointer-events-auto bg-brand-pink text-white p-4 rounded-full shadow-xl hover:shadow-2xl hover:scale-110 transition-transform">
          <Plus class="w-8 h-8" />
      </button>
    </div>

    <EntryModal :isOpen="isModalOpen" @close="isModalOpen = false" />
  </div>
</template>

<style scoped>
.fade-enter-active,
.fade-leave-active {
  transition: opacity 0.2s ease;
}

.fade-enter-from,
.fade-leave-to {
  opacity: 0;
}
</style>
