<template>
    <div class="container" :class="type=='user' ? 'user' : ''">
        <div class="avatar">
            <n-avatar
            round
            :size="50"
            object-fit="contain"
            :src="Logo"
            v-if="type!='user'"
            />
            <div v-else class="user-avatar" :class="store.darkMode ? 'dark' : 'light' ">
                <img :src="User" alt="">
            </div>
        </div>
        <div class="content">
            <div class="message" :class="store.darkMode ? 'dark' : 'light' ">
                <p v-html="convertText(text)"></p>
            </div>
        </div>
    </div>
</template>

<script lang="tsx" setup>
import Logo from "../assets/128px_ai-translator-logo-ico.png";
import User from "../assets/grinning-face-with-big-eyes_1f603.png"
import { useConfigStore } from "../stores/configStore";

const store = useConfigStore();

defineProps({
    text: String,
    type: String
})

const convertText = (text: string | undefined) => {
    return text?.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/[\r\n]/g, "<br />")
}

</script>

<style lang="scss" scoped>
.user {
    .avatar {
        flex-direction: row-reverse;
        .light {
            background-color: #FFF;
            box-shadow: 0 0 0 1px rgb(0,0,0, .1);
            
        }
        .dark {
            background-color: #1E1E1E;
        }
    }
    .content {
        flex-direction: row-reverse;
        .dark {
            background-color: #1b262a;
        }
        .light {
            background-color: #e7f8ff;

        }
    }

}


.container {
    .avatar {
        display: flex;
        width: 100%;
        margin: 15px 0 10px 0;
        .user-avatar {
            display: flex;
            flex-direction: column;
            justify-content: center;
            align-items: center;
            width: 50px;
            height: 50px;
            border-radius: 50%;

            img {
                padding: 10px;
                width: 80%;
                height: 80%;
            }  
        }
    }
}
.content {
    max-width: 100%;
    display: flex;
}
.message {
    box-sizing: border-box;
    max-width: 70%;
    border-radius: 10px;
    background-color: rgba(0,0,0,.05);
    padding: 2px 1.2em;
    font-size: 14px;
    -webkit-user-select: text;
    -moz-user-select: text;
    user-select: text;
    word-break: break-word;
    border: 1px solid hsla(0,0%,100%,.192);;
    position: relative;
    transition: all .3s ease;
    p {
        line-height: 2em;
    }
}
</style>
