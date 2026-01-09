import { ref } from 'vue';

const notifications = ref<{id: string, message: string}[]>([]);

export const useNotification = () => {
    const notify = (message: string) => {
        const id = Date.now().toString();
        notifications.value.push({ id, message });
        setTimeout(() => {
            const index = notifications.value.findIndex(n => n.id === id);
            if (index > -1) {
                notifications.value.splice(index, 1);
            }
        }, 3000);
    };
    
    return {
        notifications,
        notify
    };
};

