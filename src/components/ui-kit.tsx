"use client";

import Image from "next/image";
import { AnimatePresence, motion } from "framer-motion";
import { X } from "lucide-react";
import { useEffect, useRef, type ButtonHTMLAttributes, type HTMLAttributes, type ReactNode } from "react";
import { cn } from "@/lib/utils";

export function ClayCard({ className, ...props }: HTMLAttributes<HTMLDivElement>) {
  return <div className={cn("clay-card", className)} {...props} />;
}

type ClayButtonProps = ButtonHTMLAttributes<HTMLButtonElement> & {
  variant?: "primary" | "soft" | "outline" | "danger";
  icon?: ReactNode;
  iconAfter?: ReactNode;
};

export function ClayButton({ variant = "primary", icon, iconAfter, className, children, ...props }: ClayButtonProps) {
  return (
    <button className={cn("clay-button", `clay-button-${variant}`, className)} {...props}>
      {icon && <span className="button-icon">{icon}</span>}
      <span>{children}</span>
      {iconAfter && <span className="button-icon button-icon-after">{iconAfter}</span>}
    </button>
  );
}

export function ClayIconButton({ className, children, ...props }: ButtonHTMLAttributes<HTMLButtonElement>) {
  return <button className={cn("clay-icon-button", className)} {...props}>{children}</button>;
}

type BadgeTone = "lavender" | "mint" | "peach" | "pink" | "blue" | "neutral";

export function ClayBadge({ tone = "lavender", className, children }: { tone?: BadgeTone; className?: string; children: ReactNode }) {
  return <span className={cn("clay-badge", `badge-${tone}`, className)}>{children}</span>;
}

export function VocabularyImage({ src, alt, className, priority = false }: { src: string; alt: string; className?: string; priority?: boolean }) {
  return (
    <div className={cn("vocab-image-frame", className)}>
      <Image src={src} alt={alt} width={220} height={220} priority={priority} sizes="(max-width: 640px) 42vw, 220px" className="vocab-image" />
    </div>
  );
}

export function ClaySearchBar({ className, ...props }: React.InputHTMLAttributes<HTMLInputElement>) {
  return (
    <label className={cn("clay-search-field", className)}>
      <span className="search-field-icon" aria-hidden="true">⌕</span>
      <input type="search" {...props} />
    </label>
  );
}

export function ClayModal({ open, onClose, label, children, className }: { open: boolean; onClose: () => void; label: string; children: ReactNode; className?: string }) {
  const closeButton = useRef<HTMLButtonElement>(null);
  useEffect(() => {
    if (!open) return;
    const before = document.activeElement as HTMLElement | null;
    const handleKey = (event: KeyboardEvent) => {
      if (event.key === "Escape") {
        onClose();
        return;
      }
      if (event.key !== "Tab") return;
      const dialog = document.querySelector<HTMLElement>("[role='dialog']");
      const focusable = dialog?.querySelectorAll<HTMLElement>("button:not(:disabled), a[href], input:not(:disabled), select:not(:disabled), [tabindex]:not([tabindex='-1'])");
      if (!focusable?.length) return;
      const first = focusable[0];
      const last = focusable[focusable.length - 1];
      if (event.shiftKey && document.activeElement === first) {
        event.preventDefault();
        last.focus();
      } else if (!event.shiftKey && document.activeElement === last) {
        event.preventDefault();
        first.focus();
      }
    };
    document.addEventListener("keydown", handleKey);
    document.body.classList.add("modal-open");
    closeButton.current?.focus();
    return () => {
      document.removeEventListener("keydown", handleKey);
      document.body.classList.remove("modal-open");
      before?.focus?.();
    };
  }, [open, onClose]);

  return (
    <AnimatePresence>
      {open && (
        <motion.div className="modal-backdrop" role="presentation" initial={{ opacity: 0 }} animate={{ opacity: 1 }} exit={{ opacity: 0 }} onMouseDown={(event) => event.target === event.currentTarget && onClose()}>
          <motion.section
            role="dialog"
            aria-modal="true"
            aria-label={label}
            className={cn("clay-modal", className)}
            initial={{ opacity: 0, y: 16, scale: 0.97 }}
            animate={{ opacity: 1, y: 0, scale: 1 }}
            exit={{ opacity: 0, y: 12, scale: 0.98 }}
            transition={{ type: "spring", stiffness: 310, damping: 28 }}
          >
            <button ref={closeButton} type="button" className="clay-icon-button modal-close" onClick={onClose} aria-label="Close dialog"><X size={18} /></button>
            {children}
          </motion.section>
        </motion.div>
      )}
    </AnimatePresence>
  );
}
