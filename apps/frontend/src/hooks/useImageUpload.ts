import { useState } from 'react';
import { MAX_IMAGE_SIZE_BYTES } from '@/lib/constants';
import { isValidImageFile } from '@/lib/validation';

export function useImageUpload() {
  const [file, setFile] = useState<File | null>(null);
  const [previewUrl, setPreviewUrl] = useState<string | null>(null);
  const [error, setError] = useState<string | null>(null);

  const handleFileSelect = (selectedFile: File) => {
    setError(null);
    
    if (!isValidImageFile(selectedFile)) {
      setError("Please select a valid image file (PNG, JPG, WEBP).");
      return;
    }

    if (selectedFile.size > MAX_IMAGE_SIZE_BYTES) {
      setError("Image size exceeds the 5MB limit.");
      return;
    }

    setFile(selectedFile);
    
    // Create preview
    const reader = new FileReader();
    reader.onload = (e) => {
      setPreviewUrl(e.target?.result as string);
    };
    reader.readAsDataURL(selectedFile);
  };

  const clearSelection = () => {
    setFile(null);
    setPreviewUrl(null);
    setError(null);
  };

  return {
    file,
    previewUrl,
    error,
    handleFileSelect,
    clearSelection
  };
}
