/**
 * CricVision API Service
 * Connects React frontend to FastAPI backend
 */

import axios from "axios";

const API_BASE = import.meta.env.VITE_API_URL || "http://localhost:8000";

const api = axios.create({
  baseURL: API_BASE,
  timeout: 60000, // Gemini calls can take up to 30s
});

/**
 * Upload a video/image and run the full analysis pipeline.
 * @param {File} file - Video (.mp4/.mov) or image (.jpg/.png) file
 * @returns {Promise<{deliveries: Array, stats: Object, report: string}>}
 */
export const analyzeVideo = async (file) => {
  const formData = new FormData();
  formData.append("file", file);
  const res = await api.post("/api/analyze", formData, {
    headers: { "Content-Type": "multipart/form-data" },
  });
  return res.data;
};

/**
 * Upload multiple clips for batch analysis.
 * @param {File[]} files - Array of video/image files
 * @returns {Promise<{deliveries: Array, stats: Object, report: string, total_analyzed: number}>}
 */
export const analyzeBatch = async (files) => {
  const formData = new FormData();
  files.forEach((file) => formData.append("files", file));
  const res = await api.post("/api/analyze/batch", formData, {
    headers: { "Content-Type": "multipart/form-data" },
  });
  return res.data;
};

/**
 * Get pre-cached demo results (no API key needed).
 * @returns {Promise<{deliveries: Array, stats: Object, report: string}>}
 */
export const getDemoData = async () => {
  const res = await api.get("/api/demo");
  return res.data;
};

/**
 * Quick single-image analysis.
 * @param {File} file - Image file (.jpg/.png)
 * @returns {Promise<Object>} Single delivery analysis
 */
export const analyzeImage = async (file) => {
  const formData = new FormData();
  formData.append("file", file);
  const res = await api.post("/api/analyze/image", formData, {
    headers: { "Content-Type": "multipart/form-data" },
  });
  return res.data;
};

/**
 * Health check — verify backend is running and Gemini key is configured.
 * @returns {Promise<{status: string, gemini_configured: boolean, demo_available: boolean}>}
 */
export const healthCheck = async () => {
  const res = await api.get("/api/health");
  return res.data;
};

export default api;
