<script setup lang="ts">
import { computed, ref, watch } from "vue";
import { BrandTelegram } from "@vicons/tabler";
import MessageVue from "../components/Message.vue";
import AsideVue from "../components/Aside.vue";
import { useMessageStore } from "../stores/messageStore";
import Head from "../components/Head.vue";
const store = useMessageStore();

// 创建 ref 来引用 n-scrollbar 组件
const scrollbarRef = ref<HTMLElement | null>(null);

const contentStyleRef = ref("padding-bottom: 36vh;margin-top:64px;");

const setContentStyleRef = () => {
  // get inputbox height
  const inputBoxHeight = document.querySelector(".input-box")?.clientHeight;
  if (inputBoxHeight) {
    contentStyleRef.value = `padding-bottom: ${
      inputBoxHeight + 64
    }px;margin-top:64px;`;
  }
};

const activeDeepL = ref(true);
const activeGPT = ref(true);

const toggleDeepL = () => {
  activeDeepL.value = !activeDeepL.value;
};
const toggleGPT = () => {
  activeGPT.value = !activeGPT.value;
};

const inputValue = ref("");

const fromLanguages = [
  { value: "auto", label: "自动检测" },
  { value: "zh", label: "中文" },
  { value: "en", label: "英语" },
  { value: "ja", label: "日语" },
  { value: "ko", label: "韩语" },
  { value: "de", label: "德语" },
  { value: "fr", label: "法语" },
  { value: "ru", label: "俄语" },
  { value: "es", label: "西班牙语" },
  { value: "it", label: "意大利语" },
  { value: "pt", label: "葡萄牙语" },
  // 添加更多语言...
];

const toLanguages = [
  { value: "zh", label: "中文" },
  { value: "en", label: "英语" },
  { value: "ja", label: "日语" },
  { value: "ko", label: "韩语" },
  { value: "de", label: "德语" },
  { value: "fr", label: "法语" },
  { value: "ru", label: "俄语" },
  { value: "es", label: "西班牙语" },
  { value: "it", label: "意大利语" },
  { value: "pt", label: "葡萄牙语" },
  // 添加更多语言...
];

// 选择的语言
const selectedFromLanguage = ref("auto");
const selectedToLanguage = ref("zh");

// 计算属性，用于筛选已选择 fromLanguage 后的 toLanguages
const filteredToLanguages = computed(() => {
  return toLanguages.filter(
    (language) => language.value !== selectedFromLanguage.value
  );
});

// 监听 selectedFromLanguage 的变化，重新筛选 toLanguages
watch(selectedFromLanguage, () => {
  if (selectedToLanguage.value === selectedFromLanguage.value) {
    let tolang = toLanguages.filter(
      (language) => language.value !== selectedFromLanguage.value
    );
    selectedToLanguage.value = tolang[0].value;
  }
});

const sendMessage = () => {
  if (inputValue.value == "") return;
  submitMessage(inputValue.value, "user");
  inputValue.value = "";
};

const submitMessage = (message: string, type: string) => {
  console.log(message, selectedFromLanguage.value, selectedToLanguage.value)
  store.addMessage({
    text: message,
    type: type,
  });
  window.pywebview.api.translate(
    message, 
    selectedFromLanguage.value, 
    selectedToLanguage.value,
    activeDeepL.value,
    activeGPT.value
    ).then((r:any) => {
    store.addMessage({
      text: r,
      type: "bot",
    });
  })
};

const handleKeyPress = (e: KeyboardEvent) => {
  if (e.ctrlKey && e.key === "Enter") {
    sendMessage();
  }
};

watch(store.messageList,
  () => {
    const updatedScrollbarInstance = scrollbarRef.value;
  if (updatedScrollbarInstance) {
    setTimeout(() => {
      // 滚动到最底下
      updatedScrollbarInstance.scrollBy({
        top: document.querySelector(".message-box-content")?.clientHeight,
      });
    }, 100);
  }
  }
);
</script>

<template>
  <div style="height: 100vh; position: relative">
    <n-layout position="absolute" has-sider>
      <n-layout-sider bordered collapse-mode="width" class="aside">
        <AsideVue />
      </n-layout-sider>
      <n-layout>
        <n-layout-header class="header pywebview-drag-region" bordered>
          <Head />
        </n-layout-header>
        <n-layout-content position="absolute" :content-style="contentStyleRef">
          <n-scrollbar class="message-box" ref="scrollbarRef">
            <div class="message-box-content" style="padding: 24px">
              <MessageVue
                v-for="msg in store.messageList"
                :text="msg.text"
                :type="msg.type"
                class="animate__animated animate__fadeIn"
              />
            </div>
          </n-scrollbar>
        </n-layout-content>
      </n-layout>
      <n-layout-footer
        bordered
        position="absolute"
        style="min-height: 20vh; left: 150px"
      >
        <div class="input-box">
          <div class="btn-group">
            <n-button
              :type="activeDeepL ? 'primary' : 'default'"
              @click="toggleDeepL"
              :disabled="!activeGPT"
              >DeepL 翻译</n-button
            >
            <n-button
              :type="activeGPT ? 'primary' : 'default'"
              @click="toggleGPT"
              :disabled="!activeDeepL"
              >ChatGPT 翻译</n-button
            >
            <n-select
              v-model:value="selectedFromLanguage"
              :options="fromLanguages"
              class="selector"
            />
            <p>到</p>
            <n-select
              v-model:value="selectedToLanguage"
              :options="filteredToLanguages"
              class="selector"
            />
          </div>
          <n-button
            type="info"
            class="send-btn"
            color="#FCAAA1"
            :disabled="inputValue == ''"
            @click="sendMessage"
          >
            <template #icon>
              <n-icon>
                <BrandTelegram />
              </n-icon>
            </template>
            发送
          </n-button>
          <n-input
            placeholder="请输入要翻译的内容，按 Ctrl+Enter 发送"
            type="textarea"
            class="input"
            v-model:value="inputValue"
            @input="setContentStyleRef"
            @keydown="handleKeyPress"
            :autosize="{
              minRows: 4,
              maxRows: 6,
            }"
          />
        </div>
      </n-layout-footer>
    </n-layout>
  </div>
</template>

<style scoped lang="scss">
.aside {
  max-width: 150px !important;
  width: 150px !important;
}

.header {
  position: absolute;
  top: 0;
  left: 0;
  height: 64px;
  z-index: 1;
  display: flex;
  align-items: center;
  padding-left: 2em;
}

.message-box {
  height: 60vh;
  max-height: 60vh;
}

.input-box {
  --input-height: 3vh;
  position: relative;
  padding: var(--input-height);
  .send-btn {
    position: absolute;
    right: calc(15px + var(--input-height));
    bottom: calc(15px + var(--input-height));
    z-index: 1;
    color: #fafeff;
  }
  .btn-group {
    margin-bottom: 2vh;
    display: flex;
    gap: 1em;
    .selector {
      max-width: 200px;
    }
    p {
      line-height: 5px;
      vertical-align: baseline;
    }
  }
}
</style>
