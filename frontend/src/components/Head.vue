<template>
    <div class="container">
        <span>
            AI 翻译官（已接入 DeepL 与 ChatGPT）
        </span>
        <div class="btn-group" id="window-btns">
        <n-button text @click="minimize">
            <n-icon>
                <ChevronDown />
            </n-icon>
        </n-button>
        <n-button text @click="toggleFullScreen">
            <n-icon>
                <Minimize v-if="fullscreen" />
                <Maximize v-else />
            </n-icon>
        </n-button>
        <n-button text @click="close">
            <n-icon>
                <X />
            </n-icon>
        </n-button>
        </div>
    </div>
</template>

<script setup lang="ts">
import { ChevronDown , X, Minimize, Maximize } from "@vicons/tabler";
import { ref } from "vue";

const fullscreen = ref(false);

const minimize = () => {
    window.pywebview.api.minimize();
}

const toggleFullScreen = () => {
    fullscreen.value = !fullscreen.value;
    window.pywebview.api.togglefullscreen();
}

const close = () => {
    window.pywebview.api.close();
}

</script>

<style scoped lang="scss">
.container {
    width: 95%;
    height: 100%;
    display: flex;
    justify-content: space-between;
    align-items: center;
    .btn-group {
        display: flex;
        gap: 1.2em;
        * {
            font-size: 1.2em;
        }
    }
}
</style>