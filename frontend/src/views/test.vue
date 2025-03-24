<template>
    <div>
    <button @click="startSimulatedStream">Start Simulated Stream</button>
    <button @click="stopSimulatedStream">Stop Simulated Stream</button>
    <div v-for="data in streamingData" :key="data" style="display:inline">{{ data }}</div>
</div>
</template>
  
<script setup lang="ts">
  import { ref, onBeforeUnmount } from 'vue';
  
  const streamingData = ref<string[]>([]);
  let simulationInterval : number | null = null;
  let simulatedDataCounter = 0;
  
  const startSimulatedStream = () => {
    stopSimulatedStream(); // Stop previous simulation if running
    streamingData.value = []; // Clear previous data
    simulatedDataCounter = 0;
  
    simulationInterval = setInterval(() => {
      const simulatedData = `Simulated Data ${simulatedDataCounter}`;
      streamingData.value.push(simulatedData);
      simulatedDataCounter++;
    }, 1000); // Simulate data every 1 second
  };
  
  const stopSimulatedStream = () => {
    if (simulationInterval) {
      clearInterval(simulationInterval);
      simulationInterval = null;
    }
  };
  
  onBeforeUnmount(() => {
    stopSimulatedStream(); // Stop the simulation when the component is unmounted
  });
  </script>