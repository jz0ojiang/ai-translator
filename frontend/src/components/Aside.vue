<template>
    <div class="content">
        <div class="logo">
        <img :src="Logo" alt="" />
        </div>
        <div class="btngroup">
            <div class="top">
              <n-button round @click="configStore.toggleDarkMode">
                  <template #icon>
                      <SunIcon v-if="configStore.darkMode" />
                      <MoonIcon v-else />
                  </template>
              </n-button>
              <n-button round @click="handleClearMsg">
                  <template #icon>
                      <TrashIcon />
                  </template>
              </n-button>
            </div>
            <div class="btm">
              <n-button round @click="handleHelp">
                  <template #icon>
                      <HelpIcon />
                  </template>
              </n-button>
            </div>
        </div>
    </div>
    <n-modal
      v-model:show="showModal"
      class="custom-card"
      style="max-width: 60vw"
      preset="card"
      title="使用说明"
      size="huge"
      :bordered="false"
    >
    <div style="margin-top: -20px;">
      <p>你可以在输入框上方选择开启或关闭【DeepL 翻译】与【GPT3.5 翻译】</p>
      <p>（默认【DeepL 翻译】与【GPT3.5 翻译】均为开启状态）</p>
      <p>选择需要原文语言与目标语言后</p>
      <p>在文本框内输入需要翻译的内容，点击发送或按下 Ctrl + 回车 进行发送</p>
      <p>若 GPT key 失效，可以通过启动参数 --key 指定 apikey</p>
      <p>AI 也会犯错，请认真辨别 AI 输出的内容</p>
    </div>
    </n-modal>
</template>

<script setup lang="ts">
import Logo from "../assets/512px_ai-translator-logo.png";
import { Trash as TrashIcon, Sun as SunIcon, Moon as MoonIcon, Help as HelpIcon } from "@vicons/tabler"
import { useConfigStore } from "../stores/configStore";
import { useMessageStore } from "../stores/messageStore";
import { ref } from "vue";

const configStore = useConfigStore();
const messageStore = useMessageStore();

const showModal = ref(false)

const handleClearMsg = () => {
  messageStore.cleanMessages()
  setTimeout(() => {
    messageStore.addMessage(messageStore.defaultMsg)
  }, 1);
}
const handleHelp = () => {
  showModal.value = true
}

// window.pywebview.api.getnative().then(r:Boolean)

</script>

<style scoped lang="scss">
.modal {
  width: 60%;
}
  .content {
    margin: 0 auto;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    .logo {
      width: 80%;
      img {
        width: 100%;
        height: 100%;
      }
    }
    .btngroup {
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      height: 75vh;
      .top {
        display: flex;
        flex-direction: column;
        gap: 20px;
      }
      .btm {
        display: flex;
        flex-direction: column-reverse;
        gap: 20px;
        margin-bottom: 10px;
      }
    }
  }
</style>