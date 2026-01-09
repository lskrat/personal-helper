<template>
  <div class="bg-white rounded-card shadow-sm p-5 mb-4 border border-gray-50">
    <div class="flex justify-between items-center mb-3">
      <h3 class="font-bold text-lg text-gray-700">
        <slot name="title"></slot>
      </h3>
      <slot name="action"></slot>
    </div>
    <div>
      <slot></slot>
    </div>
  </div>
</template>

