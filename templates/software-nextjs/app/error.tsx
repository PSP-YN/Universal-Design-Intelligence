"use client";
import { useEffect } from "react";
export default function Error({ error, reset }: { error: Error & { digest?: string }; reset: () => void }) {
  useEffect(() => { console.error("Application route error:", error); }, [error]);
  return <main className="udi-container contact-page" role="alert"><p className="eyebrow">UNEXPECTED ERROR</p><h1>That did not work.</h1><p>Your work should remain safe. Try again; if the issue persists, report it to the team.</p><button className="udi-button udi-button--primary" onClick={() => reset()}>Try again</button></main>;
}
