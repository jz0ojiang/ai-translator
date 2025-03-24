<script setup lang="ts">
import { darkTheme as dark } from "naive-ui";
import { useConfigStore } from "./stores/configStore";
const store = useConfigStore();
import Main from "./views/Main.vue";

</script>

<template>
  <n-config-provider :theme="store.darkMode ? dark : null">
    <Main />
  </n-config-provider>
</template>
