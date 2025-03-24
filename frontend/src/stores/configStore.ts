import { defineStore } from 'pinia'

export const useConfigStore = defineStore('config', {
  state: () => {
    return { darkMode: true }
  },
  // 也可以这样定义
  // state: () => ({ count: 0 })
  actions: {
    toggleDarkMode() {
      this.darkMode = !this.darkMode
    },
  }
})