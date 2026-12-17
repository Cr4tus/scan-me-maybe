'use server';

import { redirect, RedirectType } from "next/navigation";
import { z } from "zod";

export const submitURL = async formData => {
    const userSubmittedURL = formData.get('url');

    const validationResultOfUserInput = z.string().url().regex(/^https?:\/\//i).safeParse(userSubmittedURL);
    if (!validationResultOfUserInput.success) {
        throw new Error(`Submitted an invalid URL: ${userSubmittedURL}`);
    }

    const response = await fetch(`${process.env.API_URL}?url=${encodeURIComponent(validationResultOfUserInput.data)}`, {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        }
    });
    
    if (!response.ok) {
        throw new Error(`Failed to generate the QR code for URL: ${userSubmittedURL}`);
    }
    
    const data = await response.json();
    
    const query = new URLSearchParams({ qrl: data.qr_code_url, url: validationResultOfUserInput.data });
    redirect(`/?${query}`, RedirectType.push);
};