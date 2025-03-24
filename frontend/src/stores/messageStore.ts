import { defineStore } from 'pinia'

type Message = {
    text: string
    type: string
}

const defaultMsg = { text: "你好，我是你的翻译助手 —— CatGPT。\n你可以点击左下角的 (?) 图标查看使用说明", type: 'bot' }

export const useMessageStore = defineStore('message', {
    state: () => {
        return { messageList: [defaultMsg], defaultMsg }
    },
    actions: {
        cleanMessages() {
            this.messageList = []
        },
        addMessage(message: Message) {
            this.messageList.push(message)
        },
    }
})