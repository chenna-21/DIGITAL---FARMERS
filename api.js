import axios from 'axios';

const API_URL = 'http://localhost:8000';

export const sendMessage = async (query, language) => {
    try {
        const response = await axios.post(`${API_URL}/chat`, {
            query,
            language
        });
        return response.data;
    } catch (error) {
        console.error("API Error:", error);
        throw error;
    }
};

export const uploadDocument = async (content) => {
    try {
        const response = await axios.post(`${API_URL}/upload`, {
            content,
            metadata: { source: "user-upload" }
        });
        return response.data;
    } catch (error) {
        console.error("Upload Error:", error);
        throw error;
    }
};
