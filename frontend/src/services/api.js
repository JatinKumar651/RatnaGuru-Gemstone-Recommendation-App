import axios from 'axios';

const api = axios.create({
  baseURL: 'http://localhost:8000/api', // Adjust if backend is hosted elsewhere
  headers: {
    'Content-Type': 'application/json',
  },
});

export const submitBirthData = async (data) => {
  const response = await api.post('/birth-data', data);
  return response.data;
};

export const getGemstones = async (data) => {
  const response = await api.post('/gemstones', data);
  return response.data;
};

export const getFullReport = async (data) => {
  const response = await api.post('/report', data);
  return response.data;
};

export const sendChatMessage = async (chatData) => {
  const response = await api.post('/chat', chatData);
  return response.data;
};

export default api;
